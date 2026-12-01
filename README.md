# Advent of Code 2026 – HaploTeam
R, Python, Bash or Rust, ... just have some fun!

> [!CAUTION]
> **Your code MUST read the input path from its first argument... if you hardcode it, it will fail!**
>
> Develop your solution, then swap your input path for this before submitting:
>
> R `commandArgs(trailingOnly = TRUE)[1]` – Python `sys.argv[1]` – Bash `$1` – Rust `std::env::args().nth(1).unwrap()`

## Naming

`solutions/dayNN/INITIALS.ext`, for example `solutions/day01/GB.R` (`.R`, `.py`, `.sh`, `.rs`)

## Rules

- inputs have to be kept private but the code has to be runnable by anyone with the repo... so I'll have a consistent naming scheme for the inputs; keep it...
- print only the answers: part 1, then part 2, one per line!
- need a package? add it to `bench/r-packages.txt` or `bench/python-packages.txt`!

## Inputs

Inputs are private! Test with your own, saved as `inputs/dayNN_input.tsv`. I'll time everyone on my same input!

## Submit

Fork this repo and open a PR... Good practice for everyone :)

## Test

```bash
Rscript solutions/day01/GB.R  inputs/day01_input.tsv
python3 solutions/day01/GB.py inputs/day01_input.tsv
bash solutions/day01/GB.sh inputs/day01_input.tsv
rustc -O solutions/day01/GB.rs -o sol && ./sol inputs/day01_input.tsv
```