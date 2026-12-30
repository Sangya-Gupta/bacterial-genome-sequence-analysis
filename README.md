# Bacterial Genome Sequence Analysis Using Python

## 1. Project Overview

This project focuses on the basic computational analysis of bacterial genome sequences using Python. It uses DNA sequences stored in FASTA format to calculate sequence length, GC content, and nucleotide composition.

The project demonstrates how Python can be applied to biological sequence analysis and introduces fundamental concepts of bioinformatics.

## 2. Project Objectives

The main objectives of this project are:

- To understand the FASTA file format.
- To read and process DNA sequences using Python.
- To calculate the length of DNA sequences.
- To determine the GC content of bacterial genomes.
- To calculate the percentage and frequency of individual nucleotides.
- To generate a structured sequence analysis report.

## 3. Technologies and Tools Used

| Tool / Technology | Purpose |
|---|---|
| Python | Sequence analysis and calculations |
| Visual Studio Code | Writing and executing Python code |
| FASTA Format | Storing biological sequences |
| NCBI Database | Source of nucleotide sequence data |
| Windows PowerShell | Running project commands |

## 4. Dataset Information

The project uses five bacterial genome sequence records obtained from the NCBI Nucleotide database.

The organisms included are:

1. *Salmonella enterica* serovar Typhimurium str. LT2
2. *Salmonella enterica* serovar Typhimurium str. LT2
3. *Salmonella enterica* serovar Typhi str. CT18
4. *Yersinia pestis* KIM10+
5. *Yersinia pseudotuberculosis* IP32953

**Input file:** `bacterial_sequences.fasta`

**File format:** FASTA

## 5. Methodology

The project follows these steps:

1. Download bacterial nucleotide sequences from the NCBI database.
2. Save the sequences in FASTA format.
3. Load the FASTA file using a Python program.
4. Extract sequence identifiers and nucleotide sequences.
5. Calculate the total sequence length.
6. Count the occurrence of A, T, G and C nucleotides.
7. Calculate the GC content.
8. Calculate the percentage composition of each nucleotide.
9. Generate a text-based analysis report.

## 6. Parameters Analyzed

### A. Sequence Length

Sequence length represents the total number of nucleotide bases present in a DNA sequence.

### B. GC Content

GC content is the percentage of guanine (G) and cytosine (C) nucleotides in a DNA sequence.

**Formula:**

GC Content (%) = [(G + C) / (A + T + G + C)] × 100

### C. Nucleotide Composition

Nucleotide composition determines the frequency and percentage of each nucleotide:

- Adenine (A)
- Thymine (T)
- Guanine (G)
- Cytosine (C)

## 7. Results and Observations

The Python program successfully analyzed five FASTA sequence records.

| Sequence ID | Length (bp) | GC Content (%) |
|---|---:|---:|
| NC_003197.2 | 4,857,450 | 52.22 |
| AE006468.2 | 4,857,450 | 52.22 |
| AL513382.1 | 4,809,037 | 52.09 |
| AE009952.1 | 4,600,755 | 47.64 |
| BX936398.1 | 4,744,671 | 47.61 |

### Key Observations

- Five bacterial sequence records were processed successfully.
- The highest GC content observed was 52.22%.
- The lowest GC content observed was 47.61%.
- The program calculated nucleotide composition for each sequence.
- No ambiguous nucleotide (N) or other non-ATGC characters were reported in these records.

## 8. How to Run the Project

### Step 1: Install Python

Install Python on your computer.

### Step 2: Open the Project Folder

Open the project directory in Visual Studio Code.

### Step 3: Check Project Files

Make sure the following files are available:

- `fasta_states.py`
- `bacterial_sequences.fasta`

### Step 4: Run the Python Program

Open the terminal in VS Code and execute:

```bash
python fasta_states.py bacterial_sequences.fasta
```

### Step 5: View the Output

The program displays the analysis results in the terminal and saves the report as:

```text
fasta_report.txt
```

## 9. Project Structure

```text
bacterial-genome-sequence-analysis/
│
├── bacterial_sequences.fasta
├── fasta_states.py
├── fasta_report.txt
└── README.md
```

## 10. Applications of the Project

- Basic bacterial genome analysis.
- DNA nucleotide composition analysis.
- Understanding GC content variation.
- Introduction to computational biology.
- Learning Python applications in bioinformatics.
- Basic biological sequence data processing.

## 11. Limitations

- The project performs basic nucleotide-level analysis only.
- It does not perform gene prediction or functional annotation.
- It does not perform sequence alignment.
- It does not identify mutations or genetic variations.
- The current analysis is limited to the provided FASTA records.

## 12. Future Scope

The project can be extended by adding:

- FASTA sequence validation.
- Graphical representation of nucleotide composition.
- GC content visualization.
- Sequence comparison.
- DNA transcription and translation.
- Basic sequence alignment.
- Automated analysis of multiple FASTA files.

## 13. Conclusion

This project demonstrates the use of Python for basic bacterial genome sequence analysis. It successfully processes FASTA-formatted DNA sequences and calculates sequence length, GC content, and nucleotide composition.

Through this project, fundamental skills in Python programming, biological data handling, and computational sequence analysis are developed.

## 14. References

1. NCBI Nucleotide Database: https://www.ncbi.nlm.nih.gov/nuccore/
2. Python Official Documentation: https://docs.python.org/3/
3. NCBI FASTA Format: https://www.ncbi.nlm.nih.gov/

---

**Project Category:** Bioinformatics

**Project Level:** Beginner

**Programming Language:** Python

**Project Title:** Bacterial Genome Sequence Analysis Using Python