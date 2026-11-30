"""Y1-01: editable programming reference using approved RC2 design."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *

D=Deck("Y1-01 / PROGRAMMING","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle):
    return D.page(layout,title,subtitle)
def cue(s,body,kind="Interview"):
    banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.24,label.upper(),13,accent,True)
    txt(s,x,y+.32,w,.91,body,size)
def code(s,x,y,w,h,body,language="PYTHON 3",size=18):
    rect(s,x,y,w,h,"ink",None,1)
    txt(s,x+.24,y+.20,w-.48,.25,language,13,"93C5FD",True)
    txt(s,x+.24,y+.65,w-.48,h-.83,body,size,"white",font=F["code"])
def box(s,x,y,w,h,title,accent="blue"):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.08,y+.06,w-.16,h-.12,title,18,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def example(title,subtitle,body,notes,insight,language="PYTHON 3"):
    s=page("Code and implementation",title,subtitle)
    code(s,M,2.24,6.55,3.68,body,language)
    for i,(a,b) in enumerate(notes):
        block(s,7.65,2.25+i*1.24,5.02,a,b,"amber" if i==2 else "blue",18)
    cue(s,insight)
    return s

s=page("Technical comparison","Values, variables and types","A type determines the operations and values a language permits.")
xs=[M,3.38,6.42,9.49]
for x,a,b,c in zip(xs,["INTEGER","FLOAT","BOOLEAN","STRING"],["42","3.14","True","\"SA\""],["Counts and IDs","Approximate fractions","Conditions and flags","Text and labels"]):
    txt(s,x,2.23,2.7,.28,a,14,"blue",True)
    txt(s,x,2.70,2.7,.58,b,33,"ink",True,font=F["code"])
    txt(s,x,3.43,2.7,.75,c,18)
line(s,M,4.36,W-M,4.36)
block(s,M,4.65,5.70,"Variable","A named binding or storage location, depending on the language.")
block(s,6.85,4.65,5.80,"Collections","Lists hold sequences; maps associate keys with values.","teal")
cue(s,"Use integer counts and decimal/fixed-point money when exactness matters.","Principle")

comparison(D,"Static vs dynamic typing","Type-checking time is distinct from compilation or interpretation.",
["PROPERTY","STATIC (C++)","DYNAMIC (PYTHON)"],
[("Type checks","Many checks before execution","Many checks during execution"),
 ("Declaration","int count = 3;","count = 3"),
 ("Reassignment","count = \"three\"; is invalid","count = \"three\" is allowed"),
 ("Trade-off","Earlier feedback; explicit types","Flexible; test runtime paths")],
"Python objects have types; dynamic typing does not mean untyped.")

s=page("Concept anatomy","Assignment, aliasing and mutation","Assignment is not necessarily an independent copy.")
for x,label,body in [(M,"C++ VALUE COPY","int a = 3;\nint b = a;\nb = 9;"),(6.90,"PYTHON SHARED OBJECT","a = [3]\nb = a\nb.append(9)")]:
    code(s,x,2.17,5.75,1.78,body,label,17)
box(s,.95,4.28,1.35,.58,"a: 3","blue");box(s,3.85,4.28,1.35,.58,"b: 9","teal")
txt(s,1.0,5.12,4.5,.45,"Independent integer values",18,"muted")
box(s,7.10,4.17,1.03,.55,"a","ink");box(s,7.10,4.98,1.03,.55,"b","ink");box(s,10.18,4.55,2.15,.72,"[3, 9]","teal")
line(s,8.13,4.44,10.18,4.76,"muted",True);line(s,8.13,5.25,10.18,5.06,"muted",True)
cue(s,"Python list mutation is shared; b = a.copy() creates a shallow copy.")

example("Expressions and operators","An expression evaluates to a value; a statement performs an action.",
"qty = 3\nprice = 20\nsubtotal = qty * price\nvalid = qty > 0 and price >= 0\n# subtotal: 60; valid: True",
[("Arithmetic","+, -, *, / calculate values."),("Comparison and logic","== tests equality; and/or/not combine conditions."),("Watch for","Operator precedence and short-circuit evaluation.")],
"Assignment (=) and equality (==) are different operations.")

s=page("Process and lifecycle","Selection: make a decision","Control flow determines which statements execute.")
code(s,M,2.22,5.10,3.68,"if total >= 500:\n    fee = 0\nelse:\n    fee = 50\n# total = 600 -> fee = 0")
box(s,7.55,2.28,3.95,.65,"total >= 500?","ink")
line(s,9.525,2.93,9.525,3.34,"muted");line(s,7.55,3.34,11.50,3.34,"muted")
line(s,7.55,3.34,7.55,3.89,"muted",True);line(s,11.50,3.34,11.50,3.89,"muted",True)
txt(s,6.57,3.47,.90,.24,"True",15,"teal",True,"center");txt(s,11.58,3.47,.86,.24,"False",15,"amber",True,"center")
box(s,6.50,3.89,2.10,.75,"fee = 0","teal");box(s,10.43,3.89,2.10,.75,"fee = 50","amber")
line(s,7.55,4.64,7.55,5.03,"muted");line(s,11.48,4.64,11.48,5.03,"muted");line(s,7.55,5.03,11.48,5.03,"muted");line(s,9.52,5.03,9.52,5.32,"muted",True)
box(s,8.27,5.32,2.50,.55,"Continue","blue")
cue(s,"Test both branches, including the boundary value 500.")

s=page("Technical comparison","Iteration: repeat work","Use a for loop for traversal and a while loop for condition-driven repetition.")
code(s,M,2.22,5.76,2.45,"total = 0\nfor x in [2, 4, 6]:\n    total += x\n# total: 12","FOR / COLLECTION")
code(s,6.92,2.22,5.76,2.45,"n = 3\nwhile n > 0:\n    n -= 1\n# n: 0","WHILE / CONDITION")
block(s,M,4.95,5.75,"For loop","Visit each element; break exits and continue skips the current iteration.")
block(s,6.92,4.95,5.76,"While loop","Recheck the condition each time. Update state so the loop can terminate.","amber")
cue(s,"Check off-by-one boundaries, empty input and termination.")

example("Functions and parameters","Encapsulate a task behind a reusable input/output contract.",
"def net(price, discount):\n    return price * (1-discount)\n\nresult = net(100, 0.2)\n# result: 80.0",
[("Parameters","Names in the definition; arguments are supplied at the call."),("Return","Pass the result to the caller; printing is not returning."),("Side effects","A function may also change state or perform I/O.")],
"Prefer small functions with explicit inputs, outputs and responsibilities.")

s=page("Concept anatomy","Scope, lifetime and parameters","Scope controls where a name is visible; lifetime controls how long an object exists.")
code(s,M,2.21,5.75,3.55,"rate = 0.2\n\ndef price_after_tax(price):\n    tax = price * rate\n    return price + tax\n\n# tax is local")
block(s,6.94,2.25,5.73,"Lexical scope","Python resolves names through local, enclosing, global and built-in scopes.")
block(s,6.94,3.51,5.73,"Object lifetime","A local name can disappear while a referenced object remains alive.")
block(s,6.94,4.77,5.73,"Parameter passing","Python binds parameters to objects. C++ T& aliases the caller's object.","amber")
cue(s,"Changing a local binding is not the same as mutating a shared object.")

s=page("Process and lifecycle","Recursion: solve a smaller problem","Each call reduces the problem until it reaches a base case.")
code(s,M,2.22,5.36,3.55,"def fact(n):\n    if n <= 1:\n        return 1\n    return n * fact(n-1)\n\n# fact(3) = 6")
for i,(a,b) in enumerate([("fact(3)","3 * fact(2)"),("fact(2)","2 * fact(1)"),("fact(1)","return 1")]):
    y=2.30+i*1.08
    box(s,6.62,y,2.04,.68,a,"blue" if i<2 else "teal")
    txt(s,9.12,y+.17,3.36,.32,b,18,"ink",font=F["code"])
    if i<2:line(s,7.64,y+.68,7.64,y+1.08,"muted",True)
txt(s,6.62,5.66,5.6,.35,"Return values unwind: 1, 2, 6.",18,"teal",True)
cue(s,"A base case and progress towards it are essential. Deep recursion uses stack space.")

example("Input, validation and output","External data must be checked before business logic uses it.",
"raw = \"12\"  # e.g. user input\nqty = int(raw)\nif qty < 0:\n    raise ValueError(\"negative qty\")\nprint(qty * 20)",
[("Input","Read from a user, file, API or database."),("Validation","Parse and check type, range and business rules."),("Output","Return, display or persist a result; handle I/O errors.")],
"Parsing can fail. Validate at system boundaries, not only in the UI.")

s=page("Decision reference","Errors, exceptions and debugging","Classify the failure, reproduce it, isolate its cause, then verify the fix.")
xs=[M,4.12,8.27]; widths=[3.18,3.85,4.41]
for x,w,t in zip(xs,widths,["FAILURE","EXAMPLE","RESPONSE"]):
    txt(s,x,2.22,w,.26,t,14,"blue",True)
for i,row in enumerate([("Syntax / type","Missing colon; invalid types","Fix syntax or type contract"),("Runtime exception","int(\"abc\") raises ValueError","Handle expected failures"),("Logic defect","Incorrect discount formula","Trace values; test expected result")]):
    y=2.77+i*.88
    line(s,M,y-.13,W-M,y-.13)
    for j,t in enumerate(row):
        txt(s,xs[j],y,widths[j]-.18,.68,t,18,"ink",j==0)
block(s,M,5.52,12,"Debugging workflow","Reproduce with a small case; inspect traceback, logs or debugger; add a regression test.","teal",18)
# use a clear separate footer; keep debugging line above it
# Adjust debugging block to avoid banner region.
for sh in list(s.shapes)[-2:]:
    sh.top-=I(.35)
cue(s,"Catch specific exceptions; do not hide unexpected errors.")

s=page("Technical comparison","Programming paradigms","A paradigm is a way of organising code and reasoning about behaviour.")
rows=[("Procedural","Functions and ordered steps","Batch processing"),("Object-oriented","Objects combine state and behaviour","Domain models"),("Functional","Compose functions; favour immutability","Data transformations"),("Event-driven","Handlers respond to events","User interfaces")]
for i,(a,b,c) in enumerate(rows):
    y=2.23+i*.89
    txt(s,M,y,3.18,.36,a,21,"blue",True)
    txt(s,4.10,y,4.78,.61,b,19)
    txt(s,9.19,y,3.49,.61,c,19,"teal")
    if i<3:line(s,M,y+.73,W-M,y+.73)
cue(s,"Most real systems mix paradigms. Choose by problem, not ideology.","Principle")

def self_test():
    a=[3];b=a;b.append(9);assert a==[3,9] and a is b
    qty,price=3,20;assert qty*price==60 and (qty>0 and price>=0)
    fee=lambda total:0 if total>=500 else 50
    assert fee(499)==50 and fee(500)==0 and fee(600)==0
    total=0
    for x in [2,4,6]:total+=x
    assert total==12
    n=3
    while n>0:n-=1
    assert n==0
    def net(price,discount):return price*(1-discount)
    assert net(100,.2)==80
    rate=.2
    def price_after_tax(price):return price+price*rate
    assert price_after_tax(100)==120
    def fact(n):return 1 if n<=1 else n*fact(n-1)
    assert fact(0)==1 and fact(3)==6
    assert int("12")*20==240
    try:int("abc")
    except ValueError:pass
    else:raise AssertionError("expected ValueError")

if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Programming-Fundamentals.pptx"))
    print("Python example checks passed;",len(D.p.slides),"slides")
