"""Y1-03: discrete mathematics and logic quick reference."""
import sys
from pathlib import Path
from itertools import product, combinations
from math import comb, perm
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *

D=Deck("Y1-03 / DISCRETE MATH","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body,kind="Principle"):banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.89,body,size)
def box(s,x,y,w,h,label,accent="blue",size=19):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.09,y+.05,w-.18,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def table(s,headers,rows,xs,ws,top=2.25,step=.72,size=19):
    for x,w,h in zip(xs,ws,headers):txt(s,x,top,w-.10,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=top+.58+i*step
        line(s,xs[0],y-.13,W-M,y-.13)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):txt(s,x,y,w-.12,step-.15,str(v),size,"ink" if j<len(row)-1 else "teal",j==0)

s=page("Concept anatomy","Sets and membership","A set is an unordered collection of distinct elements.")
box(s,M,2.28,5.55,1.05,"A = {1, 2, 3}","blue",30)
box(s,6.89,2.28,5.78,1.05,"B = {2, 3, 4}","teal",30)
block(s,M,3.73,5.55,"Membership","2 belongs to A; 4 does not. |A| = 3.")
block(s,6.89,3.73,5.78,"Subset","{2, 3} is a subset of both A and B.")
block(s,M,5.03,5.55,"Empty set","Contains no elements; cardinality is zero.","amber",18)
block(s,6.89,5.03,5.78,"Application","Distinct IDs, permissions and unique records.","teal",18)
cue(s,"Order and duplicate values do not change a mathematical set.")

s=page("Technical comparison","Set operations","Combine or compare sets to express filters and membership rules.")
table(s,["OPERATION","MEANING","RESULT"],[
("Union","In A or B (or both)","{1, 2, 3, 4}"),
("Intersection","In both A and B","{2, 3}"),
("Difference A - B","In A but not B","{1}"),
("Complement of A","In U but not A","{4, 5}")],
[M,4.23,8.97],[3.40,4.50,3.70],step=.72)
txt(s,M,5.53,12,.33,"A = {1, 2, 3}     B = {2, 3, 4}     U = {1, 2, 3, 4, 5}",18,"muted")
cue(s,"Intersection models AND; union models inclusive OR; complement needs a universe.")

s=page("Concept anatomy","Relations and ordered pairs","A binary relation from A to B is a subset of the Cartesian product A x B.")
for y,t in [(2.40,"Alice"),(3.60,"Ben")]:box(s,M,y,2.30,.67,t,"blue")
for y,t in [(2.40,"SQL"),(3.60,"Python")]:box(s,5.02,y,2.30,.67,t,"teal")
for x1,y1,x2,y2 in [(2.95,2.735,5.02,2.735),(2.95,2.735,5.02,3.935),(2.95,3.935,5.02,3.935)]:line(s,x1,y1,x2,y2,"muted",True)
txt(s,M,4.64,6.7,.80,"R = {(Alice, SQL), (Alice, Python),\n(Ben, Python)}",18,"ink")
block(s,8.05,2.40,4.62,"Properties on one set","Reflexive: every x relates to itself.",size=18)
block(s,8.05,3.61,4.62,"Symmetric","If x relates to y, y relates to x.",size=18)
block(s,8.05,4.82,4.62,"Transitive","xRy and yRz imply xRz.",size=18)
cue(s,"Relations model many-to-many associations; equivalence relations have all three properties.")

s=page("Concept anatomy","Functions: one output per input","A function maps each element of its domain to exactly one element of its codomain.")
for i,t in enumerate(["a","b","c"]):box(s,M,2.35+i*.89,1.45,.60,t,"blue")
for i,t in enumerate(["1","2","3"]):box(s,4.80,2.35+i*.89,1.45,.60,t,"teal")
for i,j in [(0,0),(1,1),(2,1)]:line(s,2.10,2.65+i*.89,4.80,2.65+j*.89,"muted",True)
txt(s,M,5.22,5.85,.56,"Valid function; neither injective nor surjective.",18,"muted")
block(s,7.15,2.30,5.50,"Injective (one-to-one)","Distinct inputs have distinct outputs.")
block(s,7.15,3.55,5.50,"Surjective (onto)","Every codomain element is reached.")
block(s,7.15,4.80,5.50,"Bijective","Both properties; an inverse function exists.","teal")
cue(s,"A function need not be one-to-one. A bijection pairs two sets exactly.")

s=page("Technical comparison","Propositional logic","A proposition has a truth value; connectives combine propositions.")
table(s,["P","Q","NOT P","P AND Q","P OR Q","P IMPLIES Q"],[
("T","T","F","T","T","T"),("T","F","F","F","T","F"),
("F","T","T","F","T","T"),("F","F","T","F","F","T")],
[M,1.60,2.55,4.45,6.90,9.30],[.95,.95,1.90,2.45,2.40,3.37],step=.72,size=20)
txt(s,M,5.53,12,.34,"Implication is false only when P is true and Q is false.",19,"muted")
cue(s,"Use truth tables to verify conditions and business rules, not just examples.")

s=page("Decision reference","Logical equivalence","Equivalent formulas have the same truth value under every assignment.")
table(s,["RULE","EQUIVALENCE","PURPOSE"],[
("De Morgan 1","NOT (P AND Q) = (NOT P) OR (NOT Q)","Negate a conjunction"),
("De Morgan 2","NOT (P OR Q) = (NOT P) AND (NOT Q)","Negate a disjunction"),
("Implication","P implies Q = (NOT P) OR Q","Rewrite a conditional")],
[M,3.22,9.38],[2.48,6.04,3.29],step=.99,size=18)
txt(s,M,5.53,12,.34,"Here = denotes logical equivalence, not assignment.",18,"muted")
cue(s,"The converse Q implies P is not generally equivalent to P implies Q.")

s=page("Concept anatomy","Predicates and quantifiers","A predicate describes a property; a quantifier states how widely it holds.")
for i,(a,b,c) in enumerate([
("Universal: forall","All orders have a valid ID.","False if even one order lacks a valid ID."),
("Existential: exists","At least one order is overdue.","True if any overdue order exists.")]):
    x=M+i*6.22
    txt(s,x,2.36,5.75,.42,a,24,"blue",True)
    txt(s,x,3.00,5.75,.70,b,21)
    txt(s,x,4.00,5.75,.80,c,19,"teal")
line(s,M,5.10,W-M,5.10)
txt(s,M,5.39,12,.63,"NOT forall x P(x) = exists x NOT P(x)\nNOT exists x P(x) = forall x NOT P(x)",18,"ink",font=F["code"])
cue(s,"State the domain explicitly; changing the domain can change the truth value.")

s=page("Decision reference","Proof strategies","A proof establishes a claim for every case covered by its assumptions.")
for i,(a,b,c) in enumerate([
("Direct","Assume P; derive Q.","Even + even is even."),
("Contrapositive","Assume NOT Q; derive NOT P.","Prove: n² even implies n even."),
("Contradiction","Assume the claim is false; derive an impossibility.","There is no greatest integer."),
("Counterexample","Exhibit one case that falsifies a universal claim.","2 is prime but not odd.")]):
    y=2.24+i*.89
    txt(s,M,y,3.0,.40,a,21,"blue",True)
    txt(s,3.90,y,5.05,.66,b,18)
    txt(s,9.10,y,3.56,.66,c,18,"teal")
    if i<3:line(s,M,y+.76,W-M,y+.76)
cue(s,"A counterexample refutes a universal claim; many examples do not prove it.")

s=page("Process and lifecycle","Mathematical induction","Prove a statement for all integers n >= 1 using a base and an inductive step.")
txt(s,M,2.25,12,.65,"Claim: 1 + 2 + ... + n = n(n + 1) / 2",30,"ink",True)
for i,(a,b,c) in enumerate([
("01","Base: n = 1","1 = 1(2)/2"),
("02","Assume claim at k","Sum to k = k(k+1)/2"),
("03","Prove claim at k+1","Add k+1; simplify.")]):
    x=M+i*4.16
    txt(s,x,3.26,3.72,.42,a,26,"blue",True)
    txt(s,x,3.88,3.72,.40,b,21,"ink",True)
    txt(s,x,4.46,3.72,.66,c,18)
    if i<2:line(s,x+3.92,3.30,x+3.92,5.13)
txt(s,M,5.65,12,.36,"k(k+1)/2 + (k+1) = (k+1)(k+2)/2",22,"teal",True)
cue(s,"Induction proves the chain of cases; it does not assume the conclusion for every n.")

s=page("Technical comparison","Counting arrangements","Decide whether order matters and whether choices can repeat.")
table(s,["METHOD","RULE (DISTINCT ITEMS)","EXAMPLE"],[
("Product rule","Multiply choices per stage","3 shirts x 2 trousers = 6"),
("Permutation","n! / (n-r)!","Choose and order 2 of 4: 12"),
("Combination","n! / (r! (n-r)!)","Choose 2 of 4: 6")],
[M,3.66,8.12],[2.82,4.22,4.55],step=1.0,size=18)
txt(s,M,5.53,12,.38,"Without replacement; 0 <= r <= n. Product rule assumes fixed counts per stage.",18,"muted")
cue(s,"Use combinations for unordered groups; permutations for ordered selections.")

s=page("Concept anatomy","Graphs: model connections","A graph has vertices and edges; edges may be directed or weighted.")
pos={"A":(1.35,2.80),"B":(4.55,2.80),"C":(1.35,4.95),"D":(4.55,4.95)}
for a,b,w in [("A","B","2"),("A","C","4"),("B","D","1"),("C","D","3")]:
    x,y=pos[a];u,v=pos[b]
    line(s,x,y,u,v,"muted")
    lx=(x+u)/2;ly=(y+v)/2
    txt(s,lx+.13,ly-.30,.45,.28,w,17,"muted",True)
for a,(x,y) in pos.items():box(s,x-.35,y-.35,.70,.70,a,"blue")
txt(s,M,5.62,6.2,.36,"Undirected weighted graph",18,"muted")
block(s,6.65,2.35,6.0,"Path","A to B to D has total weight 3.")
block(s,6.65,3.57,6.0,"Degree","A has two incident edges.")
block(s,6.65,4.79,6.0,"Applications","Routes, dependencies, networks and relationships.","teal")
cue(s,"Graphs model connections; traversal and shortest paths are developed in Y2-03.")

def self_test():
    a,b,u={1,2,3},{2,3,4},{1,2,3,4,5}
    assert a|b=={1,2,3,4} and a&b=={2,3} and a-b=={1} and u-a=={4,5}
    for p,q in product((False,True),repeat=2):
        assert (not(p and q))==((not p) or (not q))
        assert (not(p or q))==((not p) and (not q))
    assert perm(4,2)==12 and comb(4,2)==6
    assert all(sum(range(1,n+1))==n*(n+1)//2 for n in range(1,20))
    assert 2+1==3 and 4+3==7
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Discrete-Mathematics-and-Logic-v2.pptx"))
    print("Representative set, logic, counting and induction checks passed;",len(D.p.slides),"slides")
