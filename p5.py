#- Name: Computing GC Content
#- URL: https://rosalind.info/problems/gc/

## Also input is in a weird ahh format
## Just sum the C and G counts divide by the length done

def percentage(seq):
    return 100 * sum([k == 'C' or k == 'G' for k in seq]) / len(seq)

if __name__ == '__main__':

    filename = input('FASTA file: ')

    with open(filename) as f:
        inps = f.read().split('>')[1:]

        for x in inps:
            dbid, seq = x.split('\n', maxsplit=1)

            dbid = dbid.strip()
            seq = seq.replace('\n', '')

            print(dbid)
            print(percentage(seq))



