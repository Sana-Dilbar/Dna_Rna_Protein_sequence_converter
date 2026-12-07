# DNA, RNA, and Protein Sequence Converter

A beginner-friendly Python command-line project that converts DNA, RNA, and protein sequences using the standard genetic code.

## Features

- RNA to DNA
- RNA to Protein
- DNA to RNA
- DNA to Protein
- Protein to DNA (back-translation)
- Protein to RNA (back-translation)
- Input validation for DNA, RNA, and protein sequences
- Handles stop codons during translation
- Ignores incomplete codons at the end of an RNA sequence and displays a warning

## Menu options

| Option | Conversion |
|---|---|
| 1 | RNA to DNA |
| 2 | RNA to Protein |
| 3 | DNA to RNA |
| 4 | DNA to Protein |
| 5 | Protein to DNA |
| 6 | Protein to RNA |
| 7 | Exit |

## Requirements

- Python 3.8 or later
- No external Python libraries are required

## How to run

1. Download or clone this repository.
2. Open a terminal in the project folder.
3. Run:

```bash
python sequence_converter.py
```

On some systems, use `python3` instead of `python`.

## Example

```text
===== DNA / RNA / PROTEIN CONVERTER =====
1. RNA to DNA
2. RNA to Protein
3. DNA to RNA
4. DNA to Protein
5. Protein to DNA
6. Protein to RNA
7. Exit

Enter your choice (1-7): 2
Enter your sequence: AUGUUUUAA

Converted Protein sequence: MF
```

The RNA sequence `AUG UUU UAA` translates to methionine (M) and phenylalanine (F), then stops at the stop codon.

## Important biological note

Translation reads RNA in groups of three nucleotides called codons, starting at the first nucleotide entered. A stop codon ends translation and is not included in the protein output. If the sequence length is not divisible by three, the incomplete bases at the end are ignored.

Protein-to-DNA and protein-to-RNA conversions are called **back-translation**. They cannot recover the original DNA or RNA sequence because most amino acids can be encoded by more than one codon. This program chooses one representative codon for each amino acid, so the result is one possible sequence, not necessarily the original sequence.

## Project structure

```text
sequence_converter/
├── sequence_converter.py
└── README.md
```

## Author

Your Name

## License

This project is available under the MIT License. Add a `LICENSE` file if you want to distribute it under that license.
