"""Y2-01: OOP quick reference, approved RC2."""
import sys, tempfile, subprocess, shutil
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-01 / OOP","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body,kind="Interview"):banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.86,body,size)
def box(s,x,y,w,h,label,accent="blue",size=19):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.09,y+.05,w-.18,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def code(s,x,y,w,h,body,lang="C++17",size=17):
    rect(s,x,y,w,h,"ink",None,1)
    txt(s,x+.23,y+.18,w-.46,.27,lang,13,"93C5FD",True)
    txt(s,x+.23,y+.60,w-.46,h-.76,body,size,"white",font=F["code"])
def example(title,sub,body,notes,insight,size=17):
    s=page("Code and implementation",title,sub)
    code(s,M,2.23,6.48,3.75,body,size=size)
    for i,(a,b) in enumerate(notes):block(s,7.65,2.30+i*1.20,5.02,a,b,"amber" if i==2 else "blue",18)
    cue(s,insight)
    return s

s=page("Concept anatomy","Classes and objects","A class defines a type; an object is an instance with its own state.")
box(s,M,2.32,4.45,2.02,"Vehicle\nid : string\nrent() / returnVehicle()","ink",22)
line(s,5.10,3.33,6.36,3.33,"muted");line(s,6.36,2.85,6.36,4.70,"muted")
for y,a,b in [(2.35,"vehicleA","ID: V01"),(4.20,"vehicleB","ID: V02")]:
    line(s,6.36,y+.50,7.13,y+.50,"muted",True)
    node(s,7.13,y,5.54,1.02,a,b,"blue")
txt(s,M,4.76,5.4,.74,"The type defines shared behaviour; instances hold separate state.",19)
cue(s,"A class is a type, not a collection of all its instances.")

example("Encapsulation protects invariants","Control state changes through operations that enforce business rules.",
"class Account {\n    int cents = 0;\npublic:\n    void deposit(int n) {\n        if (n > 0) cents += n;\n    }\n    int balance() const {\n        return cents;\n    }\n};",
[("Private state","Callers cannot assign the balance directly."),("Public operations","Deposit accepts only positive amounts."),("Design caveat","Production code must also guard against integer overflow.")],
"Encapsulation is more than getters and setters: preserve valid state.",16)

s=page("Concept anatomy","Abstraction and interfaces","Expose what a caller needs while hiding irrelevant implementation details.")
box(s,M,3.14,3.10,.88,"Checkout","ink")
box(s,4.93,3.14,3.28,.88,"Payment interface","blue",20)
line(s,3.75,3.58,4.93,3.58,"muted",True)
line(s,8.21,3.58,9.16,3.58,"muted");line(s,9.16,2.80,9.16,4.67,"muted")
for y,t in [(2.39,"Card payment"),(4.26,"Bank transfer")]:
    line(s,9.16,y+.41,9.73,y+.41,"muted",True);box(s,9.73,y,2.94,.82,t,"teal",18)
txt(s,M,5.37,12,.43,"The checkout calls a common pay operation without knowing provider details.",19,"muted")
cue(s,"Abstraction selects essential behaviour; encapsulation controls access to implementation.")

s=page("Concept anatomy","Inheritance: specialise a type","A derived class can extend or override behaviour of a base class.")
box(s,3.29,2.24,3.70,.82,"Vehicle (base)","ink")
line(s,5.14,3.06,5.14,3.48,"muted");line(s,2.35,3.48,7.93,3.48,"muted")
for x,t in [(M,"Car"),(6.23,"Motorcycle")]:
    line(s,x+1.70,3.48,x+1.70,3.89,"muted",True)
    box(s,x,3.89,3.40,.80,t,"blue")
txt(s,M,5.18,9.1,.46,"Conceptual hierarchy: each derived type is a kind of Vehicle.",18,"muted")
block(s,10.0,2.28,2.67,"Use","Shared contract and meaningful specialisation.",size=18)
block(s,10.0,4.05,2.67,"Risk","Tight coupling to base implementation.","amber",18)
cue(s,"Use inheritance only when the derived type can honour the base contract.")

example("Runtime polymorphism","A virtual call selects the implementation using the object's dynamic type.",
"struct Vehicle {\n    virtual int wheels() const = 0;\n    virtual ~Vehicle() = default;\n};\nstruct Car : Vehicle {\n    int wheels() const override {\n        return 4;\n    }\n};",
[("Abstract base","Pure virtual functions define required operations."),("Override","A derived implementation fulfils the contract."),("Dispatch","A Vehicle reference to a Car calls Car::wheels().")],
"Virtual dispatch differs from selecting an overload at compile time.",16)

s=page("Technical comparison","Overloading vs overriding","Both reuse a name, but selection and contracts differ.")
for i,(a,b,c) in enumerate([
("Overloading","Same name; different parameter lists.","Selected by overload resolution."),
("Overriding","Derived implementation of a virtual base operation.","Dispatch through the base interface."),
("Generic code","Type parameter describes a family of functions.","Instantiated for supported types in C++.")]):
    y=2.38+i*1.12
    txt(s,M,y,2.96,.38,a,21,"blue",True)
    txt(s,3.85,y,4.80,.68,b,18)
    txt(s,8.92,y,3.75,.68,c,18,"teal")
    if i<2:line(s,M,y+.84,W-M,y+.84)
cue(s,"Return type alone cannot distinguish ordinary C++ function overloads.")

s=page("Concept anatomy","Composition: build with objects","Composition assembles behaviour by delegating responsibilities to collaborators.")
box(s,M,2.65,4.10,1.04,"Order service","ink",22)
line(s,4.75,3.17,6.45,3.17,"muted",True)
box(s,6.45,2.65,5.20,1.04,"Payment processor","blue",22)
txt(s,M,4.07,5.55,.42,"Has a collaborator; delegates payment.",19,"muted")
block(s,M,4.88,5.60,"Composition","Vary the collaborator without inheriting its implementation.",size=18)
block(s,6.89,4.88,5.78,"Ownership","A stored value is owned; references may be non-owning.","teal",18)
cue(s,"Prefer composition when behaviour should vary independently of the containing type.")

example("Generic programming with templates","Templates express reusable operations over compatible types.",
"template<class T>\nT larger(T a, T b) {\n    return a < b ? b : a;\n}\n\n// larger(3, 7) -> 7\n// larger(2.5, 1.0) -> 2.5",
[("Type parameter","T is determined from arguments here."),("Requirement","The type must support the operations used by the template."),("Trade-off","More reuse; compilation and diagnostic complexity.")],
"Templates provide compile-time polymorphism; they do not require inheritance.")

example("Exceptions and resource lifetime","Exceptions propagate failures; RAII ties resource cleanup to object lifetime.",
'#include <stdexcept>\nint seats(int n) {\n    if (n < 0)\n        throw std::invalid_argument(\n            "negative seats");\n    return n;\n}\n// catch by const reference',
[("Throw","Report a failure that the current function cannot handle."),("Catch","Handle expected exceptions at a suitable boundary."),("RAII","Destructors release owned resources during stack unwinding.")],
"Catch specific exceptions; do not swallow failures or leak owned resources.",16)

s=page("Decision reference","Object relationships and ownership","Distinguish relationships by meaning, lifetime and substitutability.")
for i,(a,b,c) in enumerate([
("Association","Objects know or use one another.","Customer refers to an order."),
("Composition","A whole owns its constituent parts.","Order owns its line items."),
("Inheritance","A subtype honours the base contract.","Car is a Vehicle."),
("Interface","Caller depends on required behaviour.","Checkout uses a payment API.")]):
    y=2.30+i*.90
    txt(s,M,y,2.75,.40,a,21,"blue",True)
    txt(s,3.65,y,4.78,.64,b,18)
    txt(s,8.70,y,3.97,.64,c,18,"teal")
    if i<3:line(s,M,y+.74,W-M,y+.74)
cue(s,"The diagrams in this reference are conceptual, not formal UML notation.","Principle")

s=page("Decision reference","Choose the right OOP technique","Good object design keeps contracts clear and change local.")
for i,(a,b,c) in enumerate([
("Protect valid state","Encapsulation","Expose operations, not raw state."),
("Hide irrelevant details","Abstraction","Keep the interface small."),
("Swap behaviour at runtime","Polymorphism / composition","Depend on a shared contract."),
("Reuse across types","Templates","Specify required operations.")]):
    y=2.30+i*.91
    txt(s,M,y,3.45,.64,a,19,"blue",True)
    txt(s,4.30,y,3.42,.64,b,18)
    txt(s,8.04,y,4.63,.64,c,18,"teal")
    if i<3:line(s,M,y+.76,W-M,y+.76)
cue(s,"Prefer clear responsibilities over deep hierarchies; test behaviour at the contract boundary.")

def self_test():
    program=r'''
#include <cassert>
#include <stdexcept>
class Account {
    int cents = 0;
public:
    void deposit(int n) { if (n > 0) cents += n; }
    int balance() const { return cents; }
};
struct Vehicle {
    virtual int wheels() const = 0;
    virtual ~Vehicle() = default;
};
struct Car : Vehicle { int wheels() const override { return 4; } };
template<class T> T larger(T a, T b) { return a < b ? b : a; }
int seats(int n) {
    if(n < 0) throw std::invalid_argument("negative seats");
    return n;
}
int main() {
    Account a; a.deposit(20); a.deposit(-5); assert(a.balance()==20);
    Car c; Vehicle& v=c; assert(v.wheels()==4);
    assert(larger(3,7)==7 && larger(2.5,1.0)==2.5);
    assert(seats(0)==0);
    bool caught=false;
    try { seats(-1); } catch(const std::invalid_argument&) { caught=true; }
    assert(caught);
}
'''
    compiler=shutil.which("g++")
    if not compiler:raise RuntimeError("C++ compiler required for representative example tests")
    with tempfile.TemporaryDirectory() as tmp:
        p=Path(tmp);src=p/"example.cpp";src.write_text(program)
        subprocess.run([compiler,"-std=c++17","-Wall","-Wextra","-Werror",str(src),"-o",str(p/"example")],check=True)
        subprocess.run([str(p/"example")],check=True)
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Object-Oriented-Programming.pptx"))
    print("C++17 representative encapsulation, virtual dispatch, templates and exception tests passed;",len(D.p.slides),"slides")
