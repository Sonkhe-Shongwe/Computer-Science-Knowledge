"""Y2-10 Formal Logic and Theory of Computation; RC2."""
import sys,re,itertools,ast
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-10 / LOGIC & THEORY","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def box(s,x,y,w,h,label,ac="blue",size=18):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.08,y+.04,w-.16,h-.08,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def side(s,notes):
    for i,(a,b) in enumerate(notes):
        y=2.30+i*1.22
        txt(s,7.30,y,5.37,.25,a.upper(),13,"amber" if i==2 else "blue",True)
        txt(s,7.30,y+.33,5.37,.83,b,18)
def table(title,subtitle,headers,rows,principle,step=.80,size=17):
    s=page("Technical comparison",title,subtitle)
    for x,w,h in zip((M,3.65,8.30),(2.85,4.50,4.37),headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip((M,3.65,8.30),(2.85,4.50,4.37),row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<2 else "teal",j==0)
    cue(s,principle)
def code(s,body,label,size=16):
    rect(s,M,2.25,6.24,3.70,"ink",None,1)
    txt(s,M+.23,2.44,5.78,.28,label,13,"93C5FD",True)
    txt(s,M+.23,2.90,5.78,2.85,body,size,"white",font=F["code"])
s=page("Concept anatomy","Predicate logic describes relationships","First-order logic quantifies over objects in a specified domain.")
box(s,M,2.44,6.20,.75,"∀x (Student(x) → Reads(x))","blue",21)
txt(s,M,3.37,6.20,.65,"Every student reads.",20,"ink")
box(s,M,4.25,6.20,.75,"∃x (Student(x) ∧ Reads(x))","teal",21)
txt(s,M,5.19,6.20,.48,"Some student reads.",20,"ink")
side(s,[("Predicate","A property or relation whose interpretation determines truth."),("Quantifiers","∀ means every object; ∃ means at least one object."),("Scope","Bound variables are governed by their quantifiers.")])
cue(s,"Use implication for restricted universals and conjunction for restricted existentials.")
table("Reason about models and entailment","Truth is relative to an interpretation; entailment holds across all models.",
["CONCEPT","EXPRESSION","READING"],[
("Negation","¬∀x P(x) ≡ ∃x ¬P(x)","Some object fails P"),
("Quantifier order","∀x ∃y R(x,y)","A witness may depend on x"),
("Satisfiable","True in at least one model","Has a possible interpretation"),
("Entailment","Γ ⊨ φ","Every model of Γ satisfies φ")],
"A countermodel disproves entailment; one confirming model does not prove it.")
table("Languages and regular expressions","A formal language is a set of finite strings over an alphabet.",
["NOTATION","MEANING","EXAMPLE"],[
("Σ = {0,1}","Alphabet of permitted symbols","010 is a string over Σ"),
("ε / Σ*","Empty string / all finite strings","ε belongs to Σ*"),
("Union / concat.","Choice / sequence","0|1, then 01"),
("Kleene star","Zero or more repetitions","(01)* includes ε and 0101")],
"Formal regular expressions describe regular languages; engine extensions may go beyond them.")
s=page("Concept anatomy","DFA: one state for each input step","A deterministic finite automaton accepts if its final state is accepting.")
txt(s,M,2.35,6.20,.35,"LANGUAGE: EVEN NUMBER OF 1s",15,"blue",True)
# Transition table avoids ambiguous self-loop arrows.
for i,(a,b,c) in enumerate([("STATE","READ 0","READ 1"),("E / start, accept","E","O"),("O / reject","O","E")]):
    y=2.88+i*.75
    for j,(v,w) in enumerate(zip((a,b,c),(2.82,1.55,1.55))):
        x=(M,3.59,5.26)[j]
        box(s,x,y,w,.60,v,"teal" if i==1 else "blue",16 if j==0 else 17)
txt(s,M,5.40,6.20,.40,"Trace 101: E → O → O → E (accept)",17,"teal",True)
side(s,[("State","Summarises relevant history, here parity."),("Transition","Exactly one next state for each state and symbol."),("Acceptance","The entire input is consumed before checking the final state.")])
cue(s,"A DFA has finite memory, regardless of the length of its input.")
table("DFA, NFA and regular languages","Different finite-state representations recognise the same class of languages.",
["MODEL","MECHANISM","TRADE-OFF"],[
("DFA","Exactly one successor per symbol","Direct deterministic execution"),
("NFA","Zero or more successors per symbol","Often more compact to specify"),
("ε-NFA","May move without consuming input","Convenient construction"),
("Conversion","Track a set of possible NFA states","DFA may grow exponentially")],
"An NFA accepts if at least one complete path ends in an accepting state.")
s=page("Concept anatomy","Context-free grammars generate structure","A production replaces a nonterminal with a sequence of symbols.")
box(s,M,2.50,6.20,.74,"S → aSb | ε","blue",25)
for i,label in enumerate(["S","aSb","aaSbb","aabb"]):
    x=M+i*1.56
    box(s,x,3.76,1.36,.65,label,"teal" if i==3 else "blue",19)
    if i<3:line(s,x+1.36,4.085,x+1.56,4.085,"muted",True)
txt(s,M,5.31,6.20,.42,"Language: aⁿbⁿ for n ≥ 0",19,"teal",True)
side(s,[("Nonterminal","S denotes a syntactic category."),("Terminal","a and b are actual alphabet symbols."),("Derivation","Repeatedly apply productions until only terminals remain.")])
cue(s,"Grammars describe valid structure; parsing determines how input fits that structure.")
table("Memory determines language power","More expressive machines can represent dependencies beyond finite state.",
["LANGUAGE CLASS","RECOGNISER","EXAMPLE"],[
("Regular","Finite automaton","Even number of 1s"),
("Context-free","Nondeterministic pushdown automaton","aⁿbⁿ for n ≥ 0"),
("Decidable","Always-halting Turing machine","aⁿbⁿcⁿ for n ≥ 0"),
("Recognisable","Turing machine; may loop on no","Halting problem yes instances")],
"A pushdown automaton adds a stack; a Turing machine has unbounded tape.")
s=page("Architecture map","Turing machines model computation","A finite control reads and writes symbols on an unbounded tape.")
txt(s,M,2.40,6.20,.33,"FINITE CONTROL / STATE q",15,"blue",True)
box(s,3.22,2.89,2.00,.64,"q","teal",22)
line(s,4.22,3.53,4.22,4.06,"muted",True)
for i,v in enumerate(["□","0","1","1","□","□"]):
    box(s,M+i*1.03,4.06,.96,.68,v,"teal" if i==3 else "blue",21)
txt(s,M,5.35,6.20,.40,"Read symbol, write symbol, move head.",17,"muted")
side(s,[("Configuration","Current state, tape contents and head position."),("Transition","Selects the write, head move and next state."),("Termination","A machine may accept, reject or run forever.")])
cue(s,"Unbounded tape is a mathematical abstraction, not infinite physical RAM.")
table("Decidability and the halting problem","Computability asks whether an algorithm exists, before asking how fast it runs.",
["CONCEPT","MEANING","EXAMPLE"],[
("Decider","Halts with yes or no on every input","DFA membership"),
("Recogniser","Halts and accepts all yes inputs","May loop on no inputs"),
("Undecidable","No decider exists for all inputs","General halting problem"),
("Reduction","Translate one problem into another","Transfer impossibility results")],
"Undecidability is not merely a large runtime or an engineering inconvenience.")
table("P, NP and NP-completeness","Complexity classes here concern decision problems and polynomial input-size bounds.",
["CLASS","DEFINITION","EXAMPLE"],[
("P","Decidable in polynomial time","Graph reachability"),
("NP","Polynomial-size yes certificates; polynomial verification","Boolean satisfiability (SAT)"),
("NP-hard","Every NP problem reduces to it","May be outside NP"),
("NP-complete","Both in NP and NP-hard","SAT")],
"P is contained in NP; whether P equals NP remains unresolved.")
table("Syntax and semantics","A well-formed program is not necessarily meaningful or correct.",
["LEVEL","QUESTION","EXAMPLE"],[
("Lexical","Are the tokens valid?","Identifier, number, operator"),
("Syntactic","Does the token sequence fit grammar?","2 + 3 * 4"),
("Static semantics","Does it satisfy contextual rules?","Type and declaration checks"),
("Dynamic semantics","What happens during execution?","Result 14; possible runtime errors")],
"Parsing establishes structure; semantics describes meaning and behaviour.")
s=page("Process and lifecycle","From source to execution","A language implementation may combine compilation and interpretation.")
for i,(a,b) in enumerate([("Lex","Tokens"),("Parse","Syntax tree"),("Analyse","Types / names"),("Generate","IR / code"),("Execute","Runtime")]):
    x=M+i*2.43
    box(s,x,2.72,2.18,.73,a,"teal" if i==4 else "blue",18)
    txt(s,x,3.70,2.18,.65,b,17,"ink",False,"center")
    if i<4:line(s,x+2.18,3.085,x+2.43,3.085,"muted",True)
txt(s,M,5.25,11.90,.38,"Optimisation may transform intermediate code before or during execution.",18,"muted")
cue(s,"A compiler translates; an interpreter executes a representation of a program.")
s=page("Code and implementation","Lexical analysis creates tokens","A scanner recognises lexical units before grammatical analysis.")
code(s,'Source:  2 + 3 * 4\n\nNUMBER(2)\nPLUS\nNUMBER(3)\nSTAR\nNUMBER(4)',"ILLUSTRATIVE TOKEN STREAM",18)
side(s,[("Lexeme","The source characters matched by a token."),("Token","A category, often with a value and source position."),("Boundary","Reject unknown characters rather than silently dropping them.")])
cue(s,"Regular languages are useful for many token classes, but not all syntax.")
s=page("Architecture map","Parsing exposes precedence","A syntax tree represents structure rather than the source's character order.")
for a,b in [((3.65,2.75),(1.65,3.75)),((3.65,2.75),(5.40,3.75)),((5.40,3.75),(4.36,5.02)),((5.40,3.75),(6.44,5.02))]:
    line(s,*a,*b,"muted")
for x,y,v in [(3.65,2.75,"+"),(1.65,3.75,"2"),(5.40,3.75,"*"),(4.36,5.02,"3"),(6.44,5.02,"4")]:
    box(s,x-.42,y-.28,.84,.56,v,"teal" if v in ("+","*") else "blue",22)
side(s,[("Precedence","Multiplication binds more tightly than addition."),("AST","The abstract syntax tree omits unnecessary punctuation."),("Evaluation","Multiply 3 and 4, then add 2; result 14.")])
cue(s,"Associativity and precedence must be encoded in grammar or parser rules.")
s=page("Code and implementation","Bytecode and runtime execution","A virtual machine can execute a portable intermediate instruction set.")
code(s,'PUSH 2\nPUSH 3\nPUSH 4\nMUL\nADD\n\nFinal stack: [14]',"ILLUSTRATIVE STACK BYTECODE",19)
side(s,[("Bytecode","Instructions for an abstract machine."),("Runtime","Provides execution services such as memory and error handling."),("Execution","Interpret bytecode or compile parts to native code (JIT).")])
cue(s,"Compilation and interpretation can coexist in one language implementation.")

def dfa(word):
    state=0
    for ch in word:
        if ch not in "01":raise ValueError("outside alphabet")
        if ch=="1":state=1-state
    return state==0
def cfg_member(word):
    n=len(word)//2
    return len(word)%2==0 and word=="a"*n+"b"*n
def tokenize(source):
    out=[];i=0
    while i<len(source):
        if source[i].isspace():i+=1;continue
        m=re.match(r"[0-9]+|[+*]",source[i:])
        if not m:raise ValueError("invalid token")
        out.append(m.group());i+=len(m.group())
    return out
def compile_expr(node):
    if isinstance(node,ast.Constant) and type(node.value) is int:
        return [("PUSH",node.value)]
    if isinstance(node,ast.BinOp) and type(node.op) in (ast.Add,ast.Mult):
        return compile_expr(node.left)+compile_expr(node.right)+[("ADD" if isinstance(node.op,ast.Add) else "MUL",None)]
    raise ValueError("unsupported expression")
def execute(program):
    stack=[]
    for op,arg in program:
        if op=="PUSH":stack.append(arg)
        else:
            b=stack.pop();a=stack.pop()
            if op not in ("ADD","MUL"):raise ValueError("invalid opcode")
            stack.append(a+b if op=="ADD" else a*b)
    assert len(stack)==1
    return stack[0]
def self_test():
    domain=[1,2,3];p=lambda x:x%2==0
    assert (not all(p(x) for x in domain))==any(not p(x) for x in domain)
    for n in range(8):
        for bits in itertools.product("01",repeat=n):
            w="".join(bits)
            assert dfa(w)==(w.count("1")%2==0)
            assert bool(re.fullmatch(r"(0*10*1)*0*",w))==dfa(w)
    assert dfa("101") and not dfa("1")
    assert cfg_member("") and cfg_member("aabb") and not cfg_member("abab")
    for source,value in [("2 + 3 * 4",14),("1+2+3",6),("9*0",0)]:
        tokens=tokenize(source)
        assert "".join(tokens)==source.replace(" ","")
        assert execute(compile_expr(ast.parse(source,mode="eval").body))==value
    try:tokenize("2 @ 3")
    except ValueError:pass
    else:raise AssertionError("invalid character accepted")
    assert compile_expr(ast.parse("2 + 3 * 4",mode="eval").body)==[("PUSH",2),("PUSH",3),("PUSH",4),("MUL",None),("ADD",None)]
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Formal-Logic-and-Theory-of-Computation.pptx"))
    print("Finite-domain quantifier, exhaustive short DFA/regex, grammar examples, tokenisation, AST compilation and stack execution assertions passed;",len(D.p.slides),"slides")
