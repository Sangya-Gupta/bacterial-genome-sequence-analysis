
from collections import Counter
import sys

def read_fasta(filename):
    sequences = []
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    sequences.append((header, "".join(sequence)))

                header = line[1:]
                sequence = []
            else:
                sequence.append(line.upper())

    if header is not None:
        sequences.append((header, "".join(sequence)))

    return sequences


def analyze_sequence(header, seq):
    counts = Counter(seq)

    length = len(seq)
    a = counts["A"]
    t = counts["T"]
    g = counts["G"]
    c = counts["C"]
    n = counts["N"]

    canonical = a + t + g + c

    gc = ((g + c) / canonical * 100) if canonical else 0

    report = []
    report.append(f"Sequence: {header}")
    report.append(f"Length: {length}")
    report.append(f"GC Content: {gc:.2f}%")
    report.append("Composition:")

    for base in ["A", "T", "G", "C", "N"]:
        percentage = counts[base] / length * 100 if length else 0
        report.append(
            f"{base}: {counts[base]} ({percentage:.2f}%)"
        )

    other = length - a - t - g - c - n
    report.append(f"Other: {other}")

    return "\n".join(report)


if len(sys.argv) != 2:
    print("Usage: python fasta_stats.py input.fasta")
    sys.exit(1)

filename = sys.argv[1]
sequences = read_fasta(filename)

if not sequences:
    print("No FASTA sequences found!")
    sys.exit(1)

results = []

for header, seq in sequences:
    results.append(analyze_sequence(header, seq))

output = "\n\n".join(results)

print(output)

with open("fasta_report.txt", "w") as file:
    file.write(output)

print("\nReport saved as fasta_report.txt")
