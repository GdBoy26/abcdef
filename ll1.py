from collections import defaultdict

P=[("E'",["E"]),("E",["E","+","T"]),("E",["T"]),
   ("T",["T","*","F"]),("T",["F"]),("F",["(","E",")"]),("F",["id"])]

NT={"E'","E","T","F"}
T=["id","+","*","(",")","$"]

FIRST=defaultdict(set)

for t in T: FIRST[t].add(t)

changed=True
while changed:
    changed=False
    for A,B in P:
        for x in B:
            before=len(FIRST[A])
            FIRST[A] |= FIRST[x]
            if before!=len(FIRST[A]): changed=True
            if "e" not in FIRST[x]: break

def first_str(beta):
    res=set()
    for x in beta:
        res |= (FIRST[x]-{"e"})
        if "e" not in FIRST[x]: return res
    res.add("e")
    return res

def closure(I):
    I=set(I)
    while True:
        new=set(I)
        for A,B,d,a in I:
            if d<len(B):
                X=B[d]
                if X in NT:
                    beta=B[d+1:]
                    for p in P:
                        if p[0]==X:
                            for la in first_str(beta+(a,)):
                                new.add((p[0],tuple(p[1]),0,la))
        if new==I: return I
        I=new

def goto(I,X):
    return closure({(A,B,d+1,a) for A,B,d,a in I if d<len(B) and B[d]==X})

C=[closure({("E'",("E",),0,"$")})]
while True:
    new=[]
    for I in C:
        for X in T+list(NT):
            g=goto(I,X)
            if g and g not in C and g not in new:
                new.append(g)
    if not new: break
    C+=new

A,G=defaultdict(dict),defaultdict(dict)

for i,I in enumerate(C):
    for A1,B,d,a in I:
        if d<len(B):
            X=B[d]; j=goto(I,X)
            if j in C:
                if X in T: A[i][X]="s"+str(C.index(j))
                else: G[i][X]=str(C.index(j))
        else:
            if A1=="E'" and a=="$":
                A[i]["$"]="acc"
            else:
                A[i][a]="r"+str(P.index((A1,list(B))))

print("\nStates:\n")
for i,I in enumerate(C):
    print(f"I{i}:")
    for A1,B,d,a in I:
        B=list(B); B.insert(d,"•")
        print(f" {A1} -> {' '.join(B)}, {a}")
    print()

print("\nTABLE:\n")
print("State",*T,"E","T","F")
for i in range(len(C)):
    print(i,
          *[A[i].get(t,"") for t in T],
          G[i].get("E",""),G[i].get("T",""),G[i].get("F",""))