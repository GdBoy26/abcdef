from collections import defaultdict

# Grammar
P = [("E'",["E"]),("E",["E","+","T"]),("E",["T"]),
     ("T",["T","*","F"]),("T",["F"]),("F",["(","E",")"]),("F",["id"])]

NT = {"E'","E","T","F"}
T  = ["id","+","*","(",")","$"]

FIRST, FOLLOW = defaultdict(set), defaultdict(set)

# ===== FIRST + FOLLOW =====
for t in T: FIRST[t].add(t)

changed = True
while changed:
    changed = False
    for A,B in P:
        for x in B:
            before = len(FIRST[A])
            FIRST[A] |= FIRST[x]
            if before != len(FIRST[A]): changed = True
            if "e" not in FIRST[x]: break

FOLLOW["E'"].add("$")
changed = True
while changed:
    changed = False
    for A,B in P:
        trailer = FOLLOW[A].copy()
        for x in reversed(B):
            if x in NT:
                before = len(FOLLOW[x])
                FOLLOW[x] |= trailer
                if before != len(FOLLOW[x]): changed = True
                trailer = FIRST[x]
            else:
                trailer = FIRST[x]

# ===== CLOSURE + GOTO =====
def closure(I):
    I=set(I)
    while True:
        new=set(I)
        for A,B,d in I:
            if d<len(B) and B[d] in NT:
                for p in P:
                    if p[0]==B[d]:
                        new.add((p[0],tuple(p[1]),0))
        if new==I: return I
        I=new

def goto(I,X):
    return closure({(A,B,d+1) for A,B,d in I if d<len(B) and B[d]==X})

# ===== STATES =====
C=[closure({("E'",("E",),0)})]
while True:
    new=[]
    for I in C:
        for X in T+list(NT):
            g=goto(I,X)
            if g and g not in C and g not in new:
                new.append(g)
    if not new: break
    C+=new

# ===== TABLE =====
A,G = defaultdict(dict), defaultdict(dict)

for i,I in enumerate(C):
    for A1,B,d in I:
        if d<len(B):
            X=B[d]; j=goto(I,X)
            if j in C:
                if X in T: A[i][X]="s"+str(C.index(j))
                else: G[i][X]=str(C.index(j))
        else:
            if A1=="E'": A[i]["$"]="acc"
            else:
                for a in FOLLOW[A1]:
                    A[i][a]="r"+str(P.index((A1,list(B))))

# ===== PRINT =====
print("\nStates:\n")
for i,I in enumerate(C):
    print(f"I{i}:")
    for A1,B,d in I:
        B=list(B); B.insert(d,"•")
        print(" ",A1,"->"," ".join(B))
    print()

print("\nSLR TABLE:\n")
print("State",*T,"E","T","F")
for i in range(len(C)):
    print(i,
          *[A[i].get(t,"") for t in T],
          G[i].get("E",""),G[i].get("T",""),G[i].get("F",""))