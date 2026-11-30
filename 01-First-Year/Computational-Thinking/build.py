"""Y1-02: computational thinking quick reference, RC2 visual system."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *

D=Deck("Y1-02 / COMPUTATIONAL THINKING","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle): return D.page(layout,title,subtitle)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.83,body,size)
def box(s,x,y,w,h,label,accent="blue",size=18,diamond=False):
    fill={"ink":"ink","blue":"blueTint","teal":"tealTint","amber":"amberTint"}[accent]
    if diamond:
        a=s.shapes.add_shape(MSO_SHAPE.DIAMOND,I(x),I(y),I(w),I(h))
        a.fill.solid();a.fill.fore_color.rgb=rgb(fill);a.line.color.rgb=rgb(accent);flat(a)
    else:rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.10,y+.05,w-.20,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def code(s,x,y,w,h,body,lang="PSEUDOCODE",size=18):
    rect(s,x,y,w,h,"ink",None,1)
    txt(s,x+.22,y+.20,w-.44,.28,lang,13,"93C5FD",True)
    txt(s,x+.22,y+.65,w-.44,h-.83,body,size,"white",font=F["code"])
def cue(s,text,kind="Principle"):banner(s,kind,text)
def rows(s,data,ys=(2.27,3.54,4.81)):
    for y,(a,b) in zip(ys,data):block(s,M,y,5.0,a,b)

s=page("Concept anatomy","Computational thinking","Turn a real-world problem into a precise, testable solution.")
for i,(a,b,c) in enumerate([
    ("Decomposition","Break the problem into smaller tasks.","Split checkout into pricing, stock and payment."),
    ("Pattern recognition","Find recurring structures and rules.","Use the same validation rule for every order."),
    ("Abstraction","Retain relevant details; hide the rest.","Represent a customer by the fields needed."),
    ("Algorithm design","Specify finite steps to achieve a result.","Define how a delivery fee is calculated.")
]):
    x=M+(i%2)*6.24;y=2.22+(i//2)*1.86
    txt(s,x,y,5.75,.36,a,23,"blue",True)
    txt(s,x,y+.46,5.75,.66,b,19)
    txt(s,x,y+1.13,5.75,.58,c,17,"teal")
cue(s,"Understand the problem before choosing a language or data structure.")

s=page("Architecture map","Decompose before implementing","Separate responsibilities into manageable units with clear inputs and outputs.")
box(s,4.65,2.22,4.03,.70,"Process an order","ink")
line(s,6.665,2.92,6.665,3.28,"muted")
line(s,2.50,3.28,10.83,3.28,"muted")
for i,(a,b) in enumerate([("Validate","Check required fields"),("Price","Calculate total"),("Fulfil","Reserve available stock")]):
    x=M+i*4.16;cx=x+1.85
    line(s,cx,3.28,cx,3.67,"muted",True)
    box(s,x,3.67,3.70,.68,a,"blue")
    txt(s,x,4.58,3.70,.55,b,18,"ink",False,"center")
txt(s,M,5.61,12,.36,"Each responsibility can be implemented and tested independently.",19,"teal",True,"center")
cue(s,"Decomposition is about responsibilities, not simply splitting files.")

s=page("Concept anatomy","Patterns and abstraction","Reuse common reasoning while hiding details that do not affect the decision.")
box(s,M,2.30,3.35,.75,"Retail order","blue")
box(s,M,3.35,3.35,.75,"Online order","blue")
box(s,M,4.40,3.35,.75,"Wholesale order","blue")
box(s,5.42,3.33,3.15,.83,"Order contract","ink")
for y in (2.675,3.725,4.775):line(s,4.0,y,5.42,3.745,"muted",True)
box(s,10.03,3.33,2.65,.83,"Validate","teal")
line(s,8.57,3.745,10.03,3.745,"muted",True)
txt(s,5.42,4.48,3.15,.68,"ID, items, quantities",18,"muted",False,"center")
txt(s,9.75,4.48,2.93,.75,"Shared business rules",18,"muted",False,"center")
cue(s,"Abstract the shared contract, but preserve differences that change behaviour.")

s=page("Process and lifecycle","An algorithm is a specification","Define inputs, outputs and the steps required to transform one into the other.")
for i,(a,b) in enumerate([("Input","Order total"),("Process","Apply fee rule"),("Output","Delivery fee")]):
    x=M+i*4.17
    node(s,x,2.52,3.69,1.37,a,b,"teal" if i==2 else "blue")
    if i<2:line(s,x+3.69,3.205,x+4.17,3.205,"muted",True)
block(s,M,4.58,5.70,"Precondition","Total is a non-negative amount in cents.")
block(s,6.88,4.58,5.80,"Postcondition","Fee is 0 or 5,000 cents according to the rule.","teal")
cue(s,"Correctness is judged against the stated contract, not just sample outputs.")

s=page("Code and implementation","Pseudocode and flowcharts","Express the same decision in two language-independent forms.")
code(s,M,2.24,5.12,3.64,"READ total\nIF total >= 50000 THEN\n    fee = 0\nELSE\n    fee = 5000\nEND IF\nRETURN fee",size=17)
box(s,8.04,2.18,2.98,1.28,"total >=\n50000?","blue",17,True)
line(s,8.04,2.82,7.25,2.82,"muted");line(s,7.25,2.82,7.25,3.90,"muted",True)
line(s,11.02,2.82,11.59,2.82,"muted");line(s,11.59,2.82,11.59,3.90,"muted",True)
txt(s,6.48,3.22,.70,.27,"True",15,"teal",True)
txt(s,11.74,3.22,.85,.27,"False",15,"amber",True)
box(s,6.30,3.90,1.90,.68,"fee = 0","teal",17)
box(s,10.54,3.90,2.10,.68,"fee = 5000","amber",17)
line(s,7.25,4.58,7.25,5.00,"muted");line(s,11.59,4.58,11.59,5.00,"muted");line(s,7.25,5.00,11.59,5.00,"muted");line(s,9.42,5.00,9.42,5.32,"muted",True)
box(s,8.22,5.32,2.40,.53,"Return fee","ink",17)
cue(s,"A decision diamond represents a condition; label its alternative paths.")

s=page("Decision reference","Trace a solution by hand","A trace table tracks intermediate state and makes hidden mistakes visible.")
code(s,M,2.24,4.30,3.66,"total = 0\nFOR x IN [2,4,6]\n    total = total + x\nEND FOR\nRETURN total",size=16)
xs=[5.40,7.85,10.30];ws=[2.20,2.20,2.35]
for x,w,a in zip(xs,ws,["ITERATION","x","total"]):txt(s,x,2.35,w,.30,a,15,"blue",True)
for i,row in enumerate([("Start","N/A","0"),("1","2","2"),("2","4","6"),("3","6","12")]):
    y=2.97+i*.65
    line(s,5.40,y-.15,12.67,y-.15)
    for x,w,a in zip(xs,ws,row):txt(s,x,y,w,.36,a,20,"ink",False)
cue(s,"Trace initialisation, every state change, and the final result.","Interview")

s=page("Concept anatomy","Loop invariants and termination","An invariant holds at defined loop boundaries; a variant helps prove termination.")
code(s,M,2.24,5.45,3.60,"total = 0\nFOR i = 0 TO n-1\n    total += A[i]\nEND FOR\nRETURN total",size=17)
for i,(a,b) in enumerate([
    ("Initialisation","Before the loop, the empty prefix has sum 0."),
    ("Maintenance","Before iteration i, total equals the sum of A[0:i]."),
    ("Termination","After n iterations, the prefix is the full list.")
]):
    block(s,6.63,2.27+i*1.18,6.00,a,b,"teal" if i==2 else "blue",18)
cue(s,"A correct invariant plus a termination argument supports a correctness proof.")

s=page("Decision reference","Test normal and boundary cases","Choose cases from the contract rather than relying on random happy paths.")
xs=[M,3.95,7.95];ws=[3.10,3.70,4.72]
for x,w,a in zip(xs,ws,["CASE","TOTAL (CENTS)","EXPECTED FEE"]):txt(s,x,2.22,w,.27,a,15,"blue",True)
for i,row in enumerate([("Normal","60000","0"),("Just below","49999","5000"),("At threshold","50000","0"),("Zero total","0","5000"),("Invalid","-1","Reject before rule")]):
    y=2.76+i*.59
    line(s,M,y-.12,W-M,y-.12)
    for j,(x,w,a) in enumerate(zip(xs,ws,row)):txt(s,x,y,w,.38,a,19,"ink" if j<2 else "teal",j==0)
cue(s,"Boundary tests expose off-by-one errors; invalid input tests check the precondition.")

s=page("Decision reference","Evaluate and improve","Correctness comes first; efficiency and maintainability guide refinement.")
for i,(a,b,c) in enumerate([
    ("Correctness","Does it meet the contract?","Trace, test, reason."),
    ("Efficiency","How does cost grow with input?","Compare time and space."),
    ("Maintainability","Can it be understood and changed?","Name, separate, document.")
]):
    y=2.34+i*1.13
    txt(s,M,y,3.0,.40,a,22,"blue",True)
    txt(s,3.90,y,5.0,.70,b,19)
    txt(s,9.12,y,3.55,.70,c,18,"teal")
    if i<2:line(s,M,y+.84,W-M,y+.84)
cue(s,"Do not optimise a wrong solution. Establish correctness first.","Interview")

def self_test():
    def delivery(total):
        if total<0: raise ValueError("invalid total")
        return 0 if total>=50000 else 5000
    assert [delivery(x) for x in (60000,49999,50000,0)]==[0,5000,0,5000]
    try:delivery(-1)
    except ValueError:pass
    else:raise AssertionError("precondition")
    for A in ([],[2,4,6],[-1,5]):
        total=0
        for i,x in enumerate(A):
            assert total==sum(A[:i])
            total+=x
        assert total==sum(A)
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Computational-Thinking.pptx"))
    print("Boundary and invariant example checks passed;",len(D.p.slides),"slides")
