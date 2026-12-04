import sys

path = sys.argv[1] if len(sys.argv) > 1 else "inputs/day04_input.tsv"
with open(path) as f:
    barcodes = f.read().split()


def shortest(barcode):
    for length in range(1, len(barcode) + 1):
        for offset in range(length):
            colors = set(barcode[offset::length])
            colors.discard("?")
            if len(colors) > 1:
                break
        else:
            return length


print(sum(shortest(barcode) for barcode in barcodes))


print(shortest("".join(barcodes)))
