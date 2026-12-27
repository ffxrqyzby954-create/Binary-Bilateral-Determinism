"""Finite identities in A binary bilaterally deterministic rho-mixing process."""
from itertools import product
from fractions import Fraction as Q
from collections import defaultdict

def words():
    def word(b,y):
        return '1110'+str(b)+'0'+str(y)+'0'+'0'*b
    letters=list(product(range(2),repeat=2))
    for triple in product(letters,repeat=3):
        a,b,c=[word(*s) for s in triple]
        t=a+b+c
        assert [i for i in range(len(t)) if t.startswith('111',i)]==[0,len(a),len(a)+len(b)]
        assert all(len(word(*s))==8+s[0] for s in triple)
    states=[(b,u) for b in (0,1) for u in range(8+b)]
    assert len(states)==17
    incoming=defaultdict(Q)
    for b,u in states:
        if u<7+b:
            incoming[b,u+1]+=Q(1,17)
        else:
            for c in (0,1):
                incoming[c,0]+=Q(1,34)
    assert all(incoming[s]==Q(1,17) for s in states)
    for residue in range(10):
        assert any(8*i+9*j==80-residue for i,j in product(range(11),repeat=2))
    print("64 triples, 17 stationary offsets and 10 renewal waits passed")

def rows():
    def length(l):
        return l*(l+1)*2**(l+1)
    for l in range(1,61):
        for k in range(l+1,61):
            assert length(k)-length(l)>=k+1
        if l>=5:
            m=l+1
            lo=(length(l)+2)//3
            hi=length(l)//2
            first=lo+(m//2-lo)%m
            assert 7*(1+(hi-first)//m)>=length(l)//m
    num=0
    for future in product((0,1),repeat=12):
        if not any(future[:3]):
            continue
        checks=[]
        for i in range(4,14):
            last=max(j for j in range(1,i) if future[j-1])
            l=i-last-1
            if l==0 or l>2 or i>length(l):
                continue
            row={j for j in range(i-length(l),i,l+1) if j<=0}
            checks.append(row)
        pivots=[min(r) for r in checks]
        if len(pivots)!=len(set(pivots)):
            continue
        span=[set()]
        for row in checks:
            span+=[s^row for s in span]
        assert all(s and min(s) in pivots for s in span[1:])
        num+=len(span)-1
    print(num,"nonempty parity sums passed")

def conditional_projection():
    # Check E[Walsh | parities] by averaging over each fiber.
    tests=0
    for a,b in product(range(16),repeat=2):
        span={0,a,b,a^b}
        cells=defaultdict(list)
        for v in range(16):
            cells[((a&v).bit_count()%2,(b&v).bit_count()%2)].append(v)
        for c in range(1,16):
            for cell in cells.values():
                signs=[(-1)**((c&v).bit_count()) for v in cell]
                if c in span:
                    assert len(set(signs))==1
                else:
                    assert sum(signs)==0
                tests+=1
    print(tests,"Walsh projection tests passed")

if __name__=='__main__':
    words()
    rows()
    conditional_projection()
