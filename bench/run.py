#!/usr/bin/env python3
import argparse
import hashlib
import io
import json
import os
import re
import shutil
import signal
import statistics
import subprocess
import tempfile
import time
import tokenize
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LANGUAGES = {".R": "R", ".py": "Python", ".sh": "Bash", ".rs": "Rust"}
INTERPRETERS = {"R": "Rscript", "Python": "python3", "Bash": "bash"}
RUNS = 10
TIMEOUT = 60  # seconds per run

COMMENTS = {
    "R": r"""[rR](["'])(-*)(?:\(.*?\)|\[.*?\]|\{.*?\})\2\1|"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'|`[^`]*`|(?P<comment>#[^\n]*)""",
    "Bash": r"""\\.|\$'(?:\\.|[^'\\])*'|'[^']*'|"(?:\\.|[^"\\])*"|(?P<comment>(?:(?<=[\s;|&()])|\A)#[^\n]*)""",
    "Rust": r"""r(#*)".*?"\1|"(?:\\.|[^"\\])*"|'(?:\\.[^'\n]*|[^'\\\n])'|(?P<comment>//[^\n]*|/\*.*?\*/)""",
}


def clean(text):
    # R's print() starts a line with "[1] "
    return [re.sub(r"^\[1\] +", "", line.strip()) for line in text.splitlines() if line.strip()]


def strip_comments(source, language):
    if language != "Python":
        return re.sub(COMMENTS[language],
                      lambda m: "" if m.group("comment") else m.group(0),
                      source, flags=re.DOTALL)
    lines = io.StringIO(source).readlines()
    try:
        for token in tokenize.generate_tokens(io.StringIO(source).readline):
            if token.type == tokenize.COMMENT:
                row, column = token.start
                end = "\n" if lines[row - 1].endswith("\n") else ""
                lines[row - 1] = lines[row - 1][:column] + end
    except (tokenize.TokenError, SyntaxError):
        return source
    return "".join(lines)


def code_size(source, language):
    """Lines and characters, not counting comments, blank lines or trailing spaces"""
    code = [line.rstrip() for line in strip_comments(source, language).splitlines() if line.strip()]
    return len(code), len("\n".join(code))


def load_inputs(folder):
    """Read every day that has both an input and an answer file into memory"""
    days = {}
    for data in sorted(folder.glob("day[0-9][0-9]_input.tsv")):
        day = data.name.split("_")[0]
        answer = folder / f"{day}_answer.tsv"
        if answer.is_file() and clean(answer.read_text()):
            days[day] = (data.read_bytes(), clean(answer.read_text()))
    return days


def fingerprint(day, data, answer):
    """Changes when anything that can change a day's results does"""
    files = sorted([*ROOT.glob("bench/*"), *ROOT.glob(f"solutions/{day}/*")])
    content = [(f.name, f.read_bytes()) for f in files if f.is_file() and not f.is_symlink()]
    return hashlib.sha256(repr((content, data, answer)).encode()).hexdigest()


def load_previous(url):
    try:
        with urllib.request.urlopen(url, timeout=30) as response:
            return json.load(response)
    except Exception:  # nothing to reuse: time everything
        return {}


def run_once(command, work):
    """Return (status, seconds, stdout) for one run"""
    env = {k: v for k, v in os.environ.items()
           if not k.startswith(("GITHUB_", "ACTIONS_", "RUNNER_"))}
    with tempfile.TemporaryFile() as out:
        start = time.perf_counter()
        process = subprocess.Popen(command, cwd=work, env=env, stdin=subprocess.DEVNULL,
                                   stdout=out, stderr=subprocess.DEVNULL,
                                   start_new_session=True)
        try:
            code = process.wait(timeout=TIMEOUT)
            seconds = time.perf_counter() - start
        except subprocess.TimeoutExpired:
            code, seconds = None, None
        # Stop anything the solution left running.
        try:
            os.killpg(process.pid, signal.SIGKILL)
        except (ProcessLookupError, PermissionError):
            pass
        process.wait()
        if code is None:
            return "timeout", None, ""
        out.seek(0)
        text = out.read(100_000).decode(errors="replace")
    return ("ok" if code == 0 else "error"), seconds, text


def benchmark(solution, language, data, answer, work):
    handle, name = tempfile.mkstemp(suffix=".tsv", dir=work)
    os.close(handle)
    input_file = Path(name)
    input_file.write_bytes(data)
    if language == "Rust":
        binary = work / "solution"
        binary.unlink(missing_ok=True)
        try:
            built = subprocess.run(["rustc", "-O", "--edition", "2021", "-o", str(binary), str(solution)],
                                   capture_output=True, timeout=300)
        except (OSError, subprocess.TimeoutExpired):
            return "error", None
        if built.returncode != 0:
            return "error", None
        command = [str(binary), str(input_file)]
    else:
        command = [INTERPRETERS[language], str(solution), str(input_file)]

    times = []
    partial = False
    for attempt in range(RUNS + 1):  # the first run is a warm-up
        input_file.write_bytes(data)
        status, seconds, text = run_once(command, work)
        if status != "ok":
            return status, None
        lines = clean(text)
        if lines[:len(answer)] != answer:  # answer may hold part 1 only
            # Only the first answers, all correct: timed, but ranked apart
            if not lines or lines != answer[:len(lines)]:
                return "wrong", None
            partial = True
        if attempt:
            times.append(seconds)
    return "partial" if partial else "ok", round(statistics.median(times) * 1000, 3)


def startup_ms(language):
    """Time of an empty program"""
    with tempfile.TemporaryDirectory() as folder:
        work = Path(folder)
        suffix = next(s for s, name in LANGUAGES.items() if name == language)
        source = work / f"empty{suffix}"
        source.write_text("fn main() {}\n" if language == "Rust" else "")
        status, ms = benchmark(source, language, b"", [], work)
    return ms if status == "ok" else None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, default=ROOT / "inputs")
    parser.add_argument("--delete-inputs", action="store_true",
                        help="remove the inputs folder before running any solution (CI)")
    parser.add_argument("--previous", help="URL of the last results.json, to reuse unchanged days")
    args = parser.parse_args()

    source_page = ROOT / "site" / "index.html"  # optional; read before any solution runs
    page = source_page.read_bytes() if source_page.is_file() else None
    days = load_inputs(args.inputs)
    if args.delete_inputs:
        shutil.rmtree(args.inputs)
    keys = {day: fingerprint(day, *files) for day, files in days.items()}
    previous = load_previous(args.previous) if args.previous else {}
    reused = {day for day, key in keys.items() if previous.get("fingerprints", {}).get(day) == key}

    results = [r for r in previous.get("results", []) if r["day"] in reused]
    print("reused:", *sorted(reused), flush=True)
    startup = {}  # language -> milliseconds, measured once
    for solution in sorted(ROOT.glob("solutions/day*/*")):
        day = solution.parent.name
        language = LANGUAGES.get(solution.suffix)
        if (day in reused or not language or not re.fullmatch(r"day\d\d", day)
                or not (name := re.fullmatch(r"([A-Za-z]+)[_-]?([A-Za-z0-9_-]*)", solution.stem))
                or solution.is_symlink() or not solution.is_file()):
            continue
        source = solution.read_text(errors="replace")
        if day in days:
            with tempfile.TemporaryDirectory() as work:
                status, ms = benchmark(solution, language, *days[day], Path(work))
        else:
            status, ms = "no input", None
        net = None
        if ms is not None:
            if language not in startup:
                startup[language] = startup_ms(language)
            if startup[language] is not None:
                net = round(max(ms - startup[language], 0), 3)
        lines, chars = code_size(source, language)
        results.append({"day": day, "person": name[1], "version": name[2], "language": language,
                        "status": status, "ms": ms, "net_ms": net,
                        "lines": lines, "chars": chars, "source": source})
        timing = f" {ms} ms ({net} ms without startup)" if ms is not None else ""
        print(f"{day} {solution.name}: {status}{timing}", flush=True)

    report = {"updated": datetime.now(timezone.utc).isoformat(timespec="seconds"),
              "runs": RUNS, "startup_ms": startup, "fingerprints": keys, "results": results}
    output = ROOT / "_site"
    shutil.rmtree(output, ignore_errors=True)
    output.mkdir()
    if page is not None:
        (output / "index.html").write_bytes(page)
    (output / "results.json").write_text(json.dumps(report, indent=1) + "\n")


if __name__ == "__main__":
    main()
