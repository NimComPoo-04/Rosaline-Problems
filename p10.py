#- Name: Consensus and Profile
#- URL: https://rosalind.info/problems/cons/

## We will do the same shit that we used to do in the biginning of our life.

import numpy as np

def consensus_string(dna):
    limit = min([len(x) for x in dna])

    seq = np.array([ list(x[:limit]) for x in dna ]).T
    enm = np.array(['A', 'C', 'G', 'T'])

    foo = []
    for x in seq:
        foo.append( [ sum(x == 'A'), sum(x == 'C'), sum(x == 'G'), sum(x == 'T') ] )

    bar = np.array(foo)
    return bar.T, ''.join(enm[ bar.argmax(axis=1) ]) 


if __name__ == '__main__':
    filename = input('File Name: ')
    flab = []
    with open(filename) as f:
        foos = f.read().split('>')[1:]
        for x in foos:
            dbid, seq = x.split('\n', maxsplit=1)
            flab.append(seq.strip())

    mat, cseq = consensus_string(flab)

    print(cseq)
    print('A: ', *mat[0])
    print('C: ', *mat[1])
    print('G: ', *mat[2])
    print('T: ', *mat[3])
