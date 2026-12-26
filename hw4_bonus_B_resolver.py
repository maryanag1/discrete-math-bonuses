from itertools import product

# Одна запись книги задаётся группой дизъюнктов.
versions = {'s': [0,1], 'b': [0,1,2], 'i': [0,1,2],
            'p': [0,1,2], 't': [0,1]}
book = [
    [('!s1','b1','b2'), ('!s1','i1','i2')],
    [('!b1','i1'), ('!b1','p2')],
    [('!b2','i2'), ('!b2','p1')],
    [('!i2','!p2')],
    [('!t1','b2'), ('!t1','p2')]
]

def minimum(versions, book, required):
    clauses = [c for rule in book for c in rule]
    answers = []
    best = float('inf')
    for values in product(*versions.values()):
        installed = {f'{name}{v}' for name,v in
                     zip(versions, values) if v}
        if not required <= installed:
            continue
        def true(lit):
            if lit[0] == '!':
                return lit[1:] not in installed
            return lit in installed
        if not all(any(true(x) for x in c) for c in clauses):
            continue
        n = len(installed)
        if n < best:
            best, answers = n, []
        if n == best:
            answers.append(sorted(installed))
    return answers
def resolve(versions, book, required):
    solutions = minimum(versions, book, required)
    if solutions:
        return solutions
    core = list(range(len(book)))
    for i in core[:]:
        trial = [j for j in core if j != i]
        if not minimum(versions, [book[j] for j in trial], required):
            core = trial
    return [i+1 for i in core]

print(resolve(versions, book, {'s1'}))
print(resolve(versions, book, {'s1','t1'}))
print(resolve(versions, book + [[('!i1',)]], {'s1'}))
