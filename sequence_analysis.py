
import argparse
import csv
from collections import Counter

def read_fasta(filename):
    records = []
    header = None
    sequence = []

    with open(filename, "r") as file:
        for line in file:
            line = line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if header is not None:
                    records.append((header, "".join(sequence)))

                header = line[1:]
                sequence = []
            else:
                if header is None:
                    raise ValueError("Invalid FASTA file")

                sequence.append(line.upper())

    if header is not None:
        records.append((header, "".join(sequence)))

    if not records:
        raise ValueError("No sequences found")

    return records


def analyze_sequence(header, sequence):
    counts = Counter(sequence)
    length = len(sequence)

    valid = sum(counts[b] for b in "ATGCU")
    gc = counts["G"] + counts["C"]

    gc_percent = gc / valid * 100 if valid else 0

    return {
        "Sequence": header,
        "Length": length,
        "GC_Percentage": round(gc_percent, 2),
        "A": counts["A"],
        "T": counts["T"],
        "G": counts["G"],
        "C": counts["C"],
        "U": counts["U"],
        "Ambiguous": length - valid
    }


def main():
    parser = argparse.ArgumentParser(
        description="FASTA sequence analysis"
    )

    parser.add_argument("input", help="Input FASTA file")
    parser.add_argument(
        "-o", "--output",
        default="results.csv"
    )

    args = parser.parse_args()

    records = read_fasta(args.input)

    results = [
        analyze_sequence(header, sequence)
        for header, sequence in records
    ]

    for result in results:
        print("\n", result)

    with open(args.output, "w", newline="") as file:
        writer = csv.DictWriter(
            file,
            fieldnames=results[0].keys()
        )
        writer.writeheader()
        writer.writerows(results)

    print("\nAnalysis completed successfully!")
    print("Results saved to", args.output)


if __name__ == "__main__":
    main()
