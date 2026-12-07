"""
DNA, RNA, and Protein Sequence Converter
Author: Your Name

Menu:
1. RNA -> DNA
2. RNA -> Protein
3. DNA -> RNA
4. DNA -> Protein
5. Protein -> DNA (back-translation; one representative codon)
6. Protein -> RNA (back-translation; one representative codon)
7. Exit
"""

# Standard genetic code: RNA codon -> one-letter amino-acid code
RNA_CODON_TABLE = {
    "UUU":"F", "UUC":"F", "UUA":"L", "UUG":"L",
    "UCU":"S", "UCC":"S", "UCA":"S", "UCG":"S",
    "UAU":"Y", "UAC":"Y", "UAA":"*", "UAG":"*",
    "UGU":"C", "UGC":"C", "UGA":"*", "UGG":"W",
    "CUU":"L", "CUC":"L", "CUA":"L", "CUG":"L",
    "CCU":"P", "CCC":"P", "CCA":"P", "CCG":"P",
    "CAU":"H", "CAC":"H", "CAA":"Q", "CAG":"Q",
    "CGU":"R", "CGC":"R", "CGA":"R", "CGG":"R",
    "AUU":"I", "AUC":"I", "AUA":"I", "AUG":"M",
    "ACU":"T", "ACC":"T", "ACA":"T", "ACG":"T",
    "AAU":"N", "AAC":"N", "AAA":"K", "AAG":"K",
    "AGU":"S", "AGC":"S", "AGA":"R", "AGG":"R",
    "GUU":"V", "GUC":"V", "GUA":"V", "GUG":"V",
    "GCU":"A", "GCC":"A", "GCA":"A", "GCG":"A",
    "GAU":"D", "GAC":"D", "GAA":"E", "GAG":"E",
    "GGU":"G", "GGC":"G", "GGA":"G", "GGG":"G"
}

# Select one representative RNA codon for each amino acid.
# This is only one possible back-translation.
AMINO_ACID_TO_RNA = {}
for codon, amino_acid in RNA_CODON_TABLE.items():
    if amino_acid != "*" and amino_acid not in AMINO_ACID_TO_RNA:
        AMINO_ACID_TO_RNA[amino_acid] = codon


def clean_sequence(sequence):
    """Remove spaces and make the sequence uppercase."""
    return "".join(sequence.split()).upper()


def validate_dna(sequence):
    if not sequence:
        raise ValueError("Sequence cannot be empty.")
    invalid = set(sequence) - set("ATCG")
    if invalid:
        raise ValueError(f"Invalid DNA character(s): {', '.join(sorted(invalid))}")


def validate_rna(sequence):
    if not sequence:
        raise ValueError("Sequence cannot be empty.")
    invalid = set(sequence) - set("AUCG")
    if invalid:
        raise ValueError(f"Invalid RNA character(s): {', '.join(sorted(invalid))}")


def validate_protein(sequence):
    # Standard 20 amino acids, plus * for a stop symbol.
    valid_amino_acids = set("ACDEFGHIKLMNPQRSTVWY*")
    if not sequence:
        raise ValueError("Sequence cannot be empty.")
    invalid = set(sequence) - valid_amino_acids
    if invalid:
        raise ValueError(
            f"Invalid protein character(s): {', '.join(sorted(invalid))}"
        )


def rna_to_dna(rna):
    validate_rna(rna)
    return rna.replace("U", "T")


def dna_to_rna(dna):
    validate_dna(dna)
    return dna.replace("T", "U")


def translate_rna(rna):
    """Translate complete RNA codons from the first nucleotide."""
    validate_rna(rna)
    if len(rna) % 3 != 0:
        print("Warning: leftover nucleotide(s) at the end were ignored.")
    protein = []
    for index in range(0, len(rna) - 2, 3):
        codon = rna[index:index + 3]
        amino_acid = RNA_CODON_TABLE[codon]
        if amino_acid == "*":
            break
        protein.append(amino_acid)
    return "".join(protein)


def protein_to_rna(protein):
    """Back-translate using one representative codon per amino acid."""
    validate_protein(protein)
    rna_codons = []
    for amino_acid in protein:
        if amino_acid == "*":
            rna_codons.append("UAA")
        else:
            rna_codons.append(AMINO_ACID_TO_RNA[amino_acid])
    return "".join(rna_codons)


def show_menu():
    print("\n===== DNA / RNA / PROTEIN CONVERTER =====")
    print("1. RNA to DNA")
    print("2. RNA to Protein")
    print("3. DNA to RNA")
    print("4. DNA to Protein")
    print("5. Protein to DNA")
    print("6. Protein to RNA")
    print("7. Exit")


def main():
    while True:
        show_menu()
        choice = input("Enter your choice (1-7): ").strip()

        if choice == "7":
            print("Thank you for using the Sequence Converter!")
            break

        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice. Please enter a number from 1 to 7.")
            continue

        sequence = clean_sequence(input("Enter your sequence: "))

        try:
            if choice == "1":
                result = rna_to_dna(sequence)
                label = "DNA"
            elif choice == "2":
                result = translate_rna(sequence)
                label = "Protein"
            elif choice == "3":
                result = dna_to_rna(sequence)
                label = "RNA"
            elif choice == "4":
                result = translate_rna(dna_to_rna(sequence))
                label = "Protein"
            elif choice == "5":
                result = rna_to_dna(protein_to_rna(sequence))
                label = "DNA (back-translated)"
            else:  # choice == "6"
                result = protein_to_rna(sequence)
                label = "RNA (back-translated)"

            print(f"\nConverted {label} sequence: {result}")
            if choice in {"5", "6"}:
                print(
                    "Note: Back-translation is not unique. "
                    "This is one possible codon sequence."
                )

        except ValueError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
