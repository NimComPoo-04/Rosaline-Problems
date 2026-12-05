#- Name: Transcribing DNA into RNA
#- URL: https://rosalind.info/problems/rna/

## Dude just replace T with U in the sequence

def transcribe(seq : str):
    return seq.replace('T', 'U')

if __name__ == '__main__':
    val = input()
    print(transcribe(val))
