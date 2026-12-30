
# Bioinformatics Project 01: Sequence Handling

## Project Overview
This project performs basic DNA/RNA sequence analysis
using Python. It reads FASTA files and reports sequence
length, GC content and nucleotide composition.

## Dataset
- Organism: SARS-CoV-2
- Reference accession: NC_045512.2
- Source: NCBI Nucleotide Database
- Sequence length: 29,903 nucleotides (nt)

## Features
- Automated FASTA file parsing
- Sequence length calculation
- GC content calculation
- A, T, G, C and U nucleotide counts
- Ambiguous nucleotide identification
- CSV output generation

## Tools Used
- Python
- Google Colab
- NCBI Nucleotide Database
- CSV module
- Collections module

## How to Run

1. Download the repository.
2. Open the terminal in the project folder.
3. Run:

python sequence_analysis.py sequence.fasta --output results.csv

## Results
- Sequence length: 29,903 nucleotides (nt)
- GC content: 37.97%
- Adenine: 8,954
- Thymine: 9,594
- Guanine: 5,863
- Cytosine: 5,492
- Uracil: 0
- Ambiguous bases: 0

## Author
Simmi Indolia

## Conclusion
The Python script successfully processes a public
FASTA sequence and reports its basic nucleotide
composition and GC content.
