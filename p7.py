#- Name: Mendel's First Law
#- URL: https://rosalind.info/problems/iprb/

## What the hell is this??
## Ok but dude look, we select 2 dudes independently.
## Took help from sister to understand the thing about zenos and stuff biology department,
##
## Say,
## all dominant : A  mixed : B  all recesive : C
##
## random variable X, Y : AA AB AC BA BB BC CA CB CC
## probability: P(X) * P(Y | X) some sort of weird woodoo SRSWOR
##
## Also we know
## P(D | T) * P(T) = P(D ^ T)
##
## So now to calculate the chance of a cross yeilding a Dom Dom we do a cartisian products among the dudes and find how many are cookin,

def prob_of_dom_in_cross(a, b):
    cross = [x+y for x in a for y in b]
    doms = sum(['A' in a for a in cross])
    return doms / len(cross)

def prob_in_population(k, l, m):
    counts = {'AA': k, 'Aa': l, 'aa': m }
    zenos = counts.keys()

    def get_prob(x, y):
        N = k + l + m
        p1 = counts[x] / N

        N -= 1
        if x == y:
            p2 = (counts[y] - 1) / N
        else:
            p2 = counts[y] / N

        return p1 * p2


    combs_for_randomvar = [get_prob(x, y) * prob_of_dom_in_cross(x, y)
                           for x in zenos for y in zenos]
    
    return sum(combs_for_randomvar)


if __name__ == '__main__':
    k, l, m = [int(k) for k in input().split()]
    print(prob_in_population(k, l, m))
