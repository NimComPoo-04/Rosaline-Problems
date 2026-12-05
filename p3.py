#- Name: Complementing a Strand of DNA
#- URL: https://rosalind.info/problems/revc/

## Reverse the whole sequence and then swap the letters with their complements
## A and T are complements of each other
## C and G are complements of each other

comp = { 'A': 'T', 'T': 'A', 'G': 'C', 'C': 'G' }

def complementing(seq : str):
    return ''.join([comp[k] for k in seq[::-1]])

if __name__ == '__main__':
    val = input()
    print(complementing(val))
