#- Name: Counting DNA Nucleotides
#- URL: https://rosalind.info/problems/dna/

## Dude this is just counting what happens how many times

def count_nucleotides(seq : str):
    counts = {}

    for k in seq:
        if k in counts:
            counts[k] += 1
        else:
            counts[k] = 1

    return counts

if __name__ == '__main__':
    val = input()
    counts = count_nucleotides(val)
    print(*[counts[k] for k in 'ACGT'], sep=' ')
