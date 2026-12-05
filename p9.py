#- Name: Finding a Motif in DNA
#- URL: https://rosalind.info/problems/subs/

## Just use the find function to find every time the motif happened lol

def find_motif(seq, sub):
    locations = []
    indx = -1
    while indx < len(seq):
        indx = seq.find(sub, indx + 1)
        if indx < 0:
            break
        locations.append(indx + 1)
    return locations


if __name__ == '__main__':
    seq = input()
    sub = input()
    loc = find_motif(seq, sub)
    print(*loc)
