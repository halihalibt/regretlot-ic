from pathlib import Path
import itertools as it

exec(Path('contract.py').read_text().split('class RegretLot')[0].replace('from genlayer import *', ''))
count = 0
for lots in it.combinations(range(7), 3):
    for lo, hi in it.combinations_with_replacement(range(9), 2):
        for a,b in [(1,1), (4,1), (1,3)]:
            r = optimize([[lo,hi]], lots, a,b)
            costs = {d:[abs(q-d)*(a if q<d else b) for q in lots] for d in range(lo, hi+1)}
            gaps = [max(c[i]-min(c) for c in costs.values()) for i in range(3)]
            assert r['optimal'] == [q for q,g in zip(lots,gaps) if g == min(gaps)]
            for i,(q,g,(d,x)) in enumerate(r['frontier']):
                assert gaps[i] == g == costs[d][i]-costs[d][lots.index(x)]
            count += 1
assert optimize([[1,2],[],[3,5]], [1,5], 1,1)['incompatible'] == [2,0]
assert optimize([[],[1,3]], [1,5], 1,1)['state'] == 'REVIEW'
for invalid in [[[True,1]], [[3,1]], [[-1,2]], [[1]]]:
    try:
        parse({'bounds':invalid},1)
    except ValueError:
        continue
    raise AssertionError(invalid)
print(count, 'decisions verified')
