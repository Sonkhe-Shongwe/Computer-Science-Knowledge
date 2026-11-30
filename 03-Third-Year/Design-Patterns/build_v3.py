import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2] / 'Design-System' / 'Generator'))
from framework_rc2 import *
from pptx.enum.shapes import MSO_SHAPE_TYPE
# Use the approved RC2 framework without modifying the benchmark.
# Compact diagrams are conceptual, not formal UML. Each edge represents a named relationship.
D=Deck('Y3-01 / DESIGN PATTERNS','CS KNOWLEDGE / YEAR 03')
# name, definition, application, limitation, diagram nodes and connections (positions in normalized coordinates)
P={}
def pat(name,definition,use,risk,nodes,edges): P[name]=(definition,use,risk,nodes,edges)
# nodes are (label,x,y,w,h,accent); edge endpoints are normalized coordinates; optional labels
pat('Factory Method','Subclasses choose the product by overriding a factory method.','Extend payment or document creation workflows.','Extra subclasses and indirection.', [('Creator',.02,.08,.34,.28,'ink'),('Concrete creator',.02,.64,.34,.28,'blue'),('Product interface',.63,.08,.35,.28,'blue'),('Concrete product',.63,.64,.35,.28,'teal')],[(.19,.64,.19,.36,'extends'),(.36,.78,.63,.78,'creates'),(.805,.64,.805,.36,'implements'),(.36,.22,.63,.22,'returns')])
pat('Abstract Factory','A factory interface creates compatible families of related products.','Switch themes while keeping UI components compatible.','New product types affect every factory.', [('UI factory',.02,.36,.30,.30,'ink'),('Button',.65,.05,.33,.28,'teal'),('Menu',.65,.67,.33,.28,'teal')],[(.32,.51,.65,.19,'creates'),(.32,.51,.65,.81,'creates')])
pat('Builder','Constructs a complex object step by step, separating construction from its representation.','Assemble configurable requests, reports or objects.','Extra construction logic for simple objects.', [('Client',.02,.34,.25,.32,'ink'),('Builder',.37,.34,.26,.32,'blue'),('Product',.73,.34,.25,.32,'teal')],[(.27,.50,.37,.50,''),(.63,.50,.73,.50,'')])
pat('Prototype','Creates a new object by copying an existing instance.','Clone preconfigured objects or templates.','Choose deep versus shallow copy carefully.', [('Prototype',.04,.34,.39,.32,'blue'),('Clone',.58,.34,.38,.32,'teal')],[(.43,.50,.58,.50,'copy')])
pat('Singleton','Ensures one instance within a scope and provides access to it.','A scoped coordinator when one instance is required.','Global state, concurrency and testability risks.', [('Client A',.02,.05,.32,.28,'ink'),('Client B',.02,.67,.32,.28,'ink'),('One instance',.56,.34,.42,.36,'teal')],[(.34,.19,.56,.52,''),(.34,.81,.56,.52,'')])
pat('Adapter','Converts an incompatible interface into the interface the client expects.','Integrate legacy or external APIs.','Translation may hide semantic mismatches.', [('Client',.02,.34,.24,.32,'ink'),('Adapter',.37,.34,.26,.32,'blue'),('Legacy',.73,.34,.25,.32,'teal')],[(.26,.50,.37,.50,''),(.63,.50,.73,.50,'')])
pat('Facade','Provides a simplified interface to a complex subsystem.','Expose a single checkout or reporting operation.','Risk of an oversized coordinator.', [('Facade',.02,.36,.31,.30,'ink'),('Stock',.65,.01,.33,.25,'teal'),('Billing',.65,.38,.33,.25,'teal'),('Delivery',.65,.74,.33,.25,'teal')],[(.33,.51,.65,.135,''),(.33,.51,.65,.505,''),(.33,.51,.65,.865,'')])
pat('Proxy','Substitutes for another object and controls access through the same interface.','Lazy loading or controlled access.','Adds latency and can hide failures.', [('Client',.02,.34,.24,.32,'ink'),('Proxy',.37,.34,.26,.32,'blue'),('Target',.73,.34,.25,.32,'teal')],[(.26,.50,.37,.50,''),(.63,.50,.73,.50,'')])
pat('Decorator','Wraps an object using the same interface to add behaviour dynamically.','Add logging, compression or formatting in layers.','Wrapper order matters; debugging may get harder.', [('Client',.03,.34,.22,.32,'ink'),('Decorator',.35,.34,.30,.32,'blue'),('Core object',.75,.34,.23,.32,'teal')],[(.25,.50,.35,.50,''),(.65,.50,.75,.50,'wraps')])
pat('Composite','Leaves and composites share a component interface; composites contain children.','File trees, UI containers or nested menus.','Uniform operations may not fit every leaf.', [('Composite',.02,.34,.35,.32,'blue'),('Child component',.60,.34,.38,.32,'teal')],[(.37,.50,.60,.50,'contains')])
pat('Bridge','Separates an abstraction from its implementation so both can evolve independently.','Cross-platform rendering or device-control layers.','May overcomplicate small systems.', [('Abstraction',.02,.07,.36,.28,'ink'),('Implementor',.63,.07,.35,.28,'blue'),('Refined type',.02,.65,.36,.28,'teal'),('Concrete impl.',.63,.65,.35,.28,'teal')],[(.38,.21,.63,.21,'uses'),(.20,.65,.20,.35,'extends'),(.80,.65,.80,.35,'implements')])
pat('Flyweight','Shares intrinsic state; callers supply context-specific extrinsic state.','Reuse glyphs, map markers or rendering assets.','Managing external state adds complexity.', [('Object A',.02,.05,.30,.26,'ink'),('Object B',.02,.68,.30,.26,'ink'),('Shared state',.60,.36,.38,.30,'teal')],[(.32,.18,.60,.51,'shares'),(.32,.81,.60,.51,'shares')])
pat('Strategy','Encapsulates interchangeable algorithms behind a common interface.','Switch pricing, payment or routing algorithms.','Selection logic and additional abstractions remain.', [('Checkout',.02,.36,.28,.30,'ink'),('Strategy',.40,.36,.26,.30,'blue'),('Card',.75,.05,.23,.28,'teal'),('EFT',.75,.67,.23,.28,'teal')],[(.30,.51,.40,.51,''),(.865,.33,.66,.45,''),(.865,.67,.66,.58,'')])
pat('State','Delegates behaviour to state objects; transitions change the behaviour of the context.','Order, rental or workflow lifecycles.','Many states and transitions can proliferate classes.', [('Order',.02,.34,.25,.32,'ink'),('Pending',.40,.05,.28,.28,'blue'),('Paid',.72,.67,.26,.28,'teal')],[(.27,.50,.40,.19,'delegates'),(.68,.19,.85,.67,'transition')])
pat('Template Method','Defines an algorithm skeleton in a base class; subclasses override selected steps.','Standardise import or report-generation workflows.','Subclasses depend on the algorithm skeleton.', [('Read',.02,.08,.25,.30,'blue'),('Transform*',.37,.08,.28,.30,'blue'),('Save',.75,.08,.23,.30,'blue'),('Subclass',.37,.67,.28,.30,'teal')],[(.27,.23,.37,.23,''),(.65,.23,.75,.23,''),(.51,.67,.51,.38,'')])
pat('Iterator','Traverses a collection without exposing its internal representation.','Loop over lists, tree nodes or paginated records.','Mutation may invalidate traversal.', [('Client',.02,.34,.26,.32,'ink'),('Iterator',.37,.34,.27,.32,'blue'),('Collection',.73,.34,.25,.32,'teal')],[(.28,.50,.37,.50,''),(.64,.50,.73,.50,'next')])
pat('Observer','Defines a one-to-many dependency so subscribers receive change notifications.','Refresh views when model data changes.','Manage subscriptions and update ordering.', [('Subject',.02,.36,.30,.30,'ink'),('Subscriber A',.63,.05,.35,.28,'teal'),('Subscriber B',.63,.67,.35,.28,'teal')],[(.32,.51,.63,.19,'notifies'),(.32,.51,.63,.81,'notifies')])
pat('Mediator','Centralises interaction rules instead of direct peer-to-peer coordination.','Coordinate UI widgets or workflow participants.','Coordinator complexity may grow.', [('Mediator',.36,.25,.28,.29,'blue'),('A',.02,.04,.23,.27,'teal'),('B',.75,.04,.23,.27,'teal'),('C',.36,.76,.28,.24,'teal')],[(.25,.175,.36,.39,''),(.75,.175,.64,.39,''),(.50,.76,.50,.54,'')])
pat('Chain of Responsibility','Passes requests along handlers that may handle or forward them.','Validation, authorisation or support escalation.','Requests can go unhandled; ordering matters.', [('Handler A',.02,.34,.26,.32,'ink'),('Handler B',.37,.34,.27,.32,'blue'),('Handler C',.73,.34,.25,.32,'teal')],[(.28,.50,.37,.50,''),(.64,.50,.73,.50,'')])
pat('Command','Encapsulates a request object to decouple invoker and receiver.','Queue actions, implement undo or audit operations.','More objects; undo requires explicit state handling.', [('Invoker',.02,.34,.26,.32,'ink'),('Command',.37,.34,.27,.32,'blue'),('Receiver',.73,.34,.25,.32,'teal')],[(.28,.50,.37,.50,''),(.64,.50,.73,.50,'executes')])
pat('Memento','Captures an object’s state so it can be restored without exposing its internals.','Undo edits or checkpoint application state.','Snapshots may consume significant memory.', [('Originator',.02,.36,.40,.32,'ink'),('Snapshot',.58,.36,.40,.32,'teal')],[(.42,.46,.58,.46,''),(.58,.62,.42,.62,'')])
pat('Visitor','Adds operations to an object structure via element-specific visit methods.','Run different analyses across a stable syntax tree.','Adding element types requires updating visitors.', [('Visitor',.02,.36,.32,.30,'ink'),('Element A',.63,.05,.35,.28,'teal'),('Element B',.63,.67,.35,.28,'teal')],[(.34,.51,.63,.19,''),(.34,.51,.63,.81,'')])
pat('Interpreter','Models grammar rules as expressions evaluated in a context.','Evaluate small rule or filter languages.','Complex grammars need more capable parsers.', [('Expression',.31,.02,.38,.28,'blue'),('Literal',.02,.66,.36,.28,'teal'),('Rule',.62,.66,.36,.28,'teal')],[(.20,.66,.42,.30,''),(.80,.66,.58,.30,'')])

def box(s,x,y,w,h,label,accent,fs):
    fill={'ink':'ink','blue':'blueTint','teal':'tealTint','amber':'amberTint'}[accent]
    flat(rect(s,x,y,w,h,fill,accent if accent!='ink' else None,1))
    b=txt(s,x+.04,y+.025,w-.08,h-.05,label,fs,'white' if accent=='ink' else accent,True,'center'); b.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE

def diagram(s,x,y,w,h,nodes,edges,fs):
    # Lines first, nodes on top. Label only where space is available; avoid overlapping nodes.
    for a,b,c,d,l in edges:
        line(s,x+a*w,y+b*h,x+c*w,y+d*h,'muted',True)
        if l and abs(d-b)<.04 and abs(c-a)>.22:
            lx=x+(a+c)/2*w-.48; ly=y+b*h-.26
            flat(rect(s,lx,ly,.96,.21,'paper'));txt(s,lx,ly,.96,.22,l,11,'muted',False,'center')
    for name,a,b,c,d,ac in nodes:box(s,x+a*w,y+b*h,c*w,d*h,name,ac,fs)

def group(category,title,sub,names,insight):
    s=D.page(category,title,sub)
    n=len(names)
    if n==1:
        definition,use,risk,nodes,edges=P[names[0]]
        note(s,M,2.24,4.55,'Definition',definition,'blue',19)
        note(s,M,3.62,4.55,'Use / value',use,'teal',19)
        note(s,M,4.90,4.55,'Trade-off',risk,'amber',19)
        line(s,5.48,2.20,5.48,5.98,'line')
        diagram(s,5.83,2.70,6.78,2.65,nodes,edges,17)
        banner(s,'Interview',insight)
        return s
    if n!=2: raise ValueError('RC2 pattern detail slides allow one or two concepts')
    gap=.45; w=(W-2*M-gap)/2
    for i,name in enumerate(names):
        x=M+i*(w+gap); definition,use,risk,nodes,edges=P[name]
        if i:line(s,x-gap/2,2.15,x-gap/2,6.25,'line')
        txt(s,x,2.10,w,.39,name,24,'blue',True)
        txt(s,x,2.55,w,.83,definition,18)
        diagram(s,x+.03,3.47,w-.06,1.19,nodes,edges,15)
        txt(s,x,4.83,w,.22,'USE / VALUE',12,'teal',True)
        txt(s,x,5.10,w,.54,use,18)
        txt(s,x,5.78,w,.22,'TRADE-OFF',12,'amber',True)
        txt(s,x,6.03,w,.48,risk,17)
    flat(rect(s,M,6.67,W-2*M,.30,'tealTint'))
    txt(s,M+.10,6.705,1.25,.19,'INTERVIEW',11,'teal',True)
    txt(s,M+1.42,6.69,W-2*M-1.52,.25,insight,14,'ink')
    return s
s=D.page('Overview','Design patterns','Reusable design approaches to recurring problems, not ready-made code.')
cat=[('01','CREATIONAL','Object creation','Factory Method · Abstract Factory\nBuilder · Prototype · Singleton','blue'),('02','STRUCTURAL','Object composition','Adapter · Facade · Proxy\nDecorator · Composite · Bridge\nFlyweight','teal'),('03','BEHAVIOURAL','Object collaboration','Strategy · State · Template Method\nIterator · Observer · Mediator\nChain of Responsibility · Command\nMemento · Visitor · Interpreter','blue')]
for i,(num,heading,purpose,names,ac) in enumerate(cat):
    x=M+i*4.12
    txt(s,x,2.19,3.87,.62,num,44,ac,True)
    txt(s,x,2.92,3.87,.35,heading,16,ac,True)
    txt(s,x,3.36,3.87,.47,purpose,24,'ink',True)
    line(s,x,3.93,x+3.80,3.93,'line')
    txt(s,x,4.13,3.87,1.52,names,17,'ink')
    if i<2:line(s,x+3.91,2.19,x+3.91,5.80,'line')
banner(s,'Principle','Choose the simplest design that solves the actual problem. Patterns cost abstraction.','teal')
group('Creational / 01','Factory Method','Let subclasses choose the product created by an operation.',['Factory Method'],'Factory Method varies a product through an overridable creation method.')
group('Creational / 02','Abstract Factory','Create compatible product families without naming concrete classes.',['Abstract Factory'],'Abstract Factory varies a family; Factory Method varies a creation operation.')
group('Creational / 03','Construction and copies','Control how objects are built or cloned.',['Builder','Prototype'],'Builder assembles a product; Prototype copies an existing object.')
group('Creational / 04','Singleton','Control access to one instance within an intended scope.',['Singleton'],'Prefer explicit dependencies; one instance does not require a global access point.')
group('Structural / 01','Adapt or control access','Similar wrapping structures, different responsibilities.',['Adapter','Proxy'],'Adapter translates an interface; Proxy controls access.')
group('Structural / 02','Facade','Simplify access to a complex subsystem.',['Facade'],'Facade simplifies access; Adapter translates an interface.')
group('Structural / 03','Wrap behaviour or build a tree','Compose objects without hard-coding all combinations.',['Decorator','Composite'],'Decorator adds responsibilities; Composite treats part and whole uniformly.')
group('Structural / 04','Separate or share implementation','Decouple independent dimensions of change, or avoid duplicated state.',['Bridge','Flyweight'],'Bridge separates two hierarchies; Flyweight shares intrinsic state.')
group('Behavioural / 01','Interchangeable behaviour','Choose an algorithm explicitly or delegate behaviour to the current state.',['Strategy','State'],'Strategy varies an algorithm; State varies behaviour as the context changes.')
group('Behavioural / 02','Algorithm and traversal control','Reuse a workflow skeleton or traverse data without exposing its representation.',['Template Method','Iterator'],'Template Method uses inheritance; Strategy uses composition. * = overridable step.')
group('Behavioural / 03','Coordinate collaboration','Notify interested dependants or route interactions through a coordinator.',['Observer','Mediator'],'Observer broadcasts changes; Mediator coordinates interaction rules.')
group('Behavioural / 04','Chain of Responsibility','Forward a request along a sequence of handlers.',['Chain of Responsibility'],'A handler decides whether to process or forward; the chain can end unhandled.')
group('Behavioural / 05','Command','Represent a request as an object.',['Command'],'A command separates invocation from execution; undo needs explicit state.')
group('Behavioural / 06','State and operations','Preserve snapshots or extend operations.',['Memento','Visitor'],'Memento restores state; Visitor adds operations.')
group('Behavioural / 07','Interpreter','Evaluate expressions using a represented grammar.',['Interpreter'],'Use a parser or dedicated language tooling when the grammar grows.')
def practical(title,subtitle,body,notes,insight):
    s=D.page("Code and implementation",title,subtitle)
    rect(s,M,2.25,6.24,3.70,"ink",None,1)
    txt(s,M+.23,2.44,5.78,.28,"PYTHON / EXECUTABLE EXAMPLE",13,"93C5FD",True)
    txt(s,M+.23,2.85,5.78,2.95,body,16,"white",font=F["code"])
    for i,(label,value) in enumerate(notes):
        note(s,7.30,2.30+i*1.22,5.37,label,value,"amber" if i==2 else "blue",18)
    banner(s,"Interview",insight)

strategy_code = """def checkout(total, price):
    return price(total)
def standard(total):
    return total
def discount(total):
    return total * 9 // 10
checkout(100, discount)  # 90"""
practical("Strategy in code","Pass a pricing algorithm through a shared callable contract.",strategy_code,
[("Context","Checkout invokes a pricing function without selecting its implementation."),
 ("Variation","Standard and discount pricing use the same callable interface."),
 ("Trade-off","Avoid a strategy abstraction if the variation is unlikely.")],
"Strategy selects an algorithm; State changes behaviour with lifecycle state.")

adapter_code = """class Legacy:
    def pay_cents(self, cents):
        return cents
class Adapter:
    def __init__(self, legacy):
        self.legacy = legacy
    def pay(self, rands):
        return self.legacy.pay_cents(
            rands * 100)"""
practical("Adapter in code","Translate the interface expected by the client to an incompatible service.",adapter_code,
[("Target","The client expects pay(rands) using whole rand amounts."),
 ("Adaptee","Legacy exposes pay_cents(cents); the adapter translates units."),
 ("Trade-off","Validate units and semantics, not just method names.")],
"Adapter changes the interface; Decorator adds behaviour; Proxy controls access.")

def self_test():
    namespace={}
    exec(strategy_code,namespace)
    assert namespace["checkout"](100,namespace["standard"])==100
    assert namespace["checkout"](100,namespace["discount"])==90
    assert namespace["checkout"](0,namespace["discount"])==0
    exec(adapter_code,namespace)
    adapter=namespace["Adapter"](namespace["Legacy"]())
    assert adapter.pay(12)==1200 and adapter.pay(0)==0
    # The adapter must delegate with the correct units.
    class Recorder:
        def __init__(self):self.calls=[]
        def pay_cents(self,cents):self.calls.append(cents);return "ok"
    recorder=Recorder()
    assert namespace["Adapter"](recorder).pay(7)=="ok" and recorder.calls==[700]
    assert len(P)==23
    print("23 pattern definitions; displayed Strategy and Adapter examples executed; assertions passed.")

s=D.page("Decision reference","Choose patterns by intent","Start with the design pressure, then evaluate the cost of indirection.")
rows=[("Creation varies","Factory Method /\nAbstract Factory","One product or a compatible family?"),
      ("Interface or access","Adapter / Facade / Proxy","Translate, simplify or control?"),
      ("Behaviour varies","Strategy / State","Algorithm or lifecycle state?"),
      ("Objects collaborate","Observer / Mediator","Notify or coordinate?")]
for xx,ww,label in zip((M,3.65,8.30),(2.85,4.50,4.37),("DESIGN PRESSURE","CANDIDATE PATTERN","CRITICAL QUESTION")):
    txt(s,xx,2.24,ww-.12,.32,label,15,"blue",True)
for i,row in enumerate(rows):
    y=2.82+i*.83
    line(s,M,y-.15,W-M,y-.15)
    for j,(xx,ww,value) in enumerate(zip((M,3.65,8.30),(2.85,4.50,4.37),row)):
        txt(s,xx,y,ww-.12,.67,value,17,"ink" if j<2 else "teal",j==0)
banner(s,"Principle","Prefer composition and explicit dependencies when they solve the problem simply.")
# Ensure all shapes, including connectors, use explicit no-shadow effects.
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
self_test()
assert len(D.p.slides)==19
out=Path(sys.argv[1] if len(sys.argv)>1 else str(Path(__file__).resolve().with_name('Design-Patterns-v3.pptx'))); D.save(out)
print(out,len(D.p.slides),len(P),sum(len(s.shapes) for s in D.p.slides))
