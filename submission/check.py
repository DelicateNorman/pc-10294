"""Finite noncommuting tests of the resolvent argument using exact fractions."""
from fractions import Fraction as F
from math import isqrt


def require(p):
    if not p:
        raise ArithmeticError("failed exact control")


def tr(a):
    return [list(x) for x in zip(*a)]


def mat(a,b):
    return [[sum(x*y for x,y in zip(u,v)) for v in tr(b)] for u in a]


def scale(c,a):
    return [[c*x for x in u] for u in a]


def add(a,b):
    return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]


def diff(a,b):
    return add(a,scale(-1,b))


def diag(d):
    return [[F(x if i==j else 0) for j in range(len(d))] for i,x in enumerate(d)]


def inv(a):
    n=len(a)
    b=[x+y for x,y in zip(a,diag([1]*n))]
    for i in range(n):
        require(b[i][i]!=0)
        b[i]=[F(x)/b[i][i] for x in b[i]]
        for j in range(n):
            if i==j:
                continue
            b[j]=[x-b[j][i]*y for x,y in zip(b[j],b[i])]
    return [row[n:] for row in b]


def positive(a):
    if a != tr(a):
        return False
    while a:
        t=a[0][0]
        if t<=0:
            return False
        a=[[a[i][j]-a[i][0]*a[0][j]/t for j in range(1,len(a))]
           for i in range(1,len(a))]
    return True


def frob2(a):
    return sum(x*x for row in a for x in row)


def check():
    count=0
    noncommuting=0
    wrong_order=0
    wrong_gain=0
    for n in range(2,9):
        for j in range(1,7):
            A=diag([(1+j*i)**2 for i in range(n)])
            B=diag([1+i for i in range(n)])
            X=[[F((i-k)*(1+(i+k+j)%5),j) for i in range(n)] for k in range(n)]
            Q=add(B,X)
            R=inv(Q)
            require(inv(diff(B,X))==tr(R))
            S=scale(F(1,2),add(R,tr(R)))
            require(S==mat(R,mat(B,tr(R)))==mat(tr(R),mat(B,R)))
            require(positive(S))
            Ai=inv(A)
            cost2=max(frob2(mat(A,R)),frob2(mat(A,tr(R))))
            C=isqrt(cost2.numerator//cost2.denominator)+1
            require(positive(diff(scale(C*C,mat(Ai,Ai)),mat(S,S))))
            require(positive(diff(scale(C,Ai),S)))
            dual=scale(C,mat(tr(Q),mat(inv(B),Q)))
            require(positive(diff(dual,A)))
            noncommuting += mat(A,S)!=mat(S,A)
            wrong_order += S!=mat(R,mat(B,R))
            wrong_gain += not positive(diff(dual,mat(A,A)))
            count+=1
    require(noncommuting>0 and wrong_order>0 and wrong_gain>0)
    print("Exact resolvent examples:",count)
    print("Detected false commutation, missing adjoint, excessive gain:",
          noncommuting,wrong_order,wrong_gain)


if __name__=="__main__":
    check()
