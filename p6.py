#- Name: Counting Point Mutations
#- URL: https://rosalind.info/problems/hamm/

## Aparently just need to compare when the dudes are different?
## we issue an <b>assert</b> here just to ensure the string lengths are equal.

def hamming_dist(a, b):
    assert len(a) == len(b)
    return sum(x != y for x, y in  zip(a, b))

if __name__ == '__main__':
    seq1 = input()
    seq2 = input()
    dist = hamming_dist(seq1, seq2)
    print(dist)
