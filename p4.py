#- Name: Rabbits and Recurrence Relations
#- URL: https://rosalind.info/problems/fib/

## for the case where k = 1
## newborn      1 0 1 1 2 3 5
## reproductive 0 1 1 2 3 5 8
## for the case where k > 1
## newborn      1 0 k k   k(k+1) k(2k+1)        k(k(k+1)+2k+1) ...
## reproductive 0 1 1 k+1 2k+1   k(k + 1)+2k+1  ...

def count_rabbits_rec(n, k):
    if n == 1:
        return 1
    if n == 2:
        return 1
    a = count_rabbi(n - 1, k)
    b = count_rabbi(n - 2, k)
    return b * k + a

def count_rabbits(n, k):
    rep = 0
    non = 1
    for i in range(n):
        j = non
        non = rep * k
        rep += j
    return rep

if __name__ == '__main__':
    n, k = (int(k) for k in input().split())
    w = count_rabbits(n, k)
    print(w)
