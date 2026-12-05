#- Name: Translating RNA into Protein
#- URL: https://rosalind.info/problems/prot/

## Find the <a href=https://rosalind.info/glossary/rna-codon-table/>Codon Table</a> here

#? How is it that the RNA codon table is not a one-to-one mapping?
#? That would mean there is no way to go back to the orignal string at all?
#? Also there are 'Stop' entries which effectively go to a ''

codons = {
        'UUU': 'F',      'CUU': 'L',      'AUU': 'I',      'GUU': 'V',
        'UUC': 'F',      'CUC': 'L',      'AUC': 'I',      'GUC': 'V',
        'UUA': 'L',      'CUA': 'L',      'AUA': 'I',      'GUA': 'V',
        'UUG': 'L',      'CUG': 'L',      'AUG': 'M',      'GUG': 'V',
        'UCU': 'S',      'CCU': 'P',      'ACU': 'T',      'GCU': 'A',
        'UCC': 'S',      'CCC': 'P',      'ACC': 'T',      'GCC': 'A',
        'UCA': 'S',      'CCA': 'P',      'ACA': 'T',      'GCA': 'A',
        'UCG': 'S',      'CCG': 'P',      'ACG': 'T',      'GCG': 'A',
        'UAU': 'Y',      'CAU': 'H',      'AAU': 'N',      'GAU': 'D',
        'UAC': 'Y',      'CAC': 'H',      'AAC': 'N',      'GAC': 'D',
        'UAA': '',       'CAA': 'Q',      'AAA': 'K',      'GAA': 'E',
        'UAG': '',       'CAG': 'Q',      'AAG': 'K',      'GAG': 'E',
        'UGU': 'C',      'CGU': 'R',      'AGU': 'S',      'GGU': 'G',
        'UGC': 'C',      'CGC': 'R',      'AGC': 'S',      'GGC': 'G',
        'UGA': '',       'CGA': 'R',      'AGA': 'R',      'GGA': 'G',
        'UGG': 'W',      'CGG': 'R',      'AGG': 'R',      'GGG': 'G' 
        }

def protein_stringify(seq):
    protein = ''
    for k in range(0, len(seq), 3):
        protein += codons[seq[k:k+3]]
    return protein

if __name__ == '__main__':
    seq = input()
    protein = protein_stringify(seq)
    print(protein)

