#- Name: Mortal Fibonacci Rabbits
#- URL: https://rosalind.info/problems/fibd/

## Each turn each rabbit gives birth to another guy
## After (m) months these folks die off
##
## Easiest solution is to simulate the dude, to find a list of numbers then use those numbers to find a reccurance relation
##
## Here is an example series m = 3: 1 1 2 2 3 4 5 7 9 12 16 21 ...
##
## Took way too much time, but here is what I figured out using the Sim
## <i>Fn = Fn-m + Fn-m+1 if n > m else Fn-1 + Fn-2</i>

import functools

class Rabbit:

    ''' The target is to simulate the actual process to find a pattern'''

    def __init__(self, months):
        self.months = months
        self.lifetime = months
        self.reproductive = False

    def step(self):
        self.lifetime -=1
        if self.reproductive:
            return [ Rabbit(self.months) ]
        else:
            self.reproductive = True
            return [ ]

    def isalive(self):
        if self.lifetime <= 0:
            return False
        else:
            return True


def simulate(rabbits):

    # simulate for the next generation
    newgen = sum([ r.step() for r in rabbits ], start=[])

    # prune all the dead guys
    rabbits = newgen + [x for x in rabbits if x.isalive()]

    return rabbits

def simulate_multi_step(n, m):
    population = [ Rabbit(m) ]
    for x in range(n - 1):
        print(len(population))
        population = simulate(population)
    return len(population)

def F(n, m):
    if n <= 0:
        return 0
    if n == 1:
        return 1
    if n <= m:
        return F(n - 1, m) + F(n - 2, m)
    return F(n - m, m) + F(n - m + 1, m)

if __name__ == '__main__':
    a, b = [int(x) for x in input().split()]
    print(F(a, b))
