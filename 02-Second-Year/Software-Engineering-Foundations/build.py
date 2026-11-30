"""Y2-07 Software Engineering Foundations; RC2 reference."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-07 / SOFTWARE ENGINEERING","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def box(s,x,y,w,h,label,ac="blue",size=18):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.10,y+.05,w-.20,h-.10,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def side(s,notes):
    for i,(a,b) in enumerate(notes):
        y=2.30+i*1.22
        txt(s,7.30,y,5.37,.25,a.upper(),13,"amber" if i==2 else "blue",True)
        txt(s,7.30,y+.33,5.37,.84,b,18)
def table(title,subtitle,headers,rows,principle,xs=(.65,3.65,8.30),ws=(2.85,4.50,4.37),step=.80,size=17):
    s=page("Technical comparison",title,subtitle)
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
    cue(s,principle)
s=page("Process and lifecycle","The software development lifecycle","Engineering turns a need into a maintained system through feedback and evidence.")
steps=[("Discover","Needs and risks"),("Design","Model solution"),("Build","Implement"),("Verify","Test outcomes"),("Operate","Release and learn")]
for i,(a,b) in enumerate(steps):
    x=M+i*2.43
    box(s,x,2.66,2.18,.74,a,"teal" if i==4 else "blue",18)
    txt(s,x,3.62,2.18,.66,b,17,"ink",False,"center")
    if i<4:line(s,x+2.18,3.03,x+2.43,3.03,"muted",True)
line(s,11.46,4.53,11.46,5.05,"muted");line(s,11.46,5.05,1.74,5.05,"muted");line(s,1.74,5.05,1.74,4.53,"muted",True)
txt(s,4.20,5.26,4.85,.32,"Feedback and maintenance",17,"teal",True,"center")
cue(s,"Lifecycle activities recur; they need not form a single linear sequence.")
table("Choose a delivery approach","Select a lifecycle model according to uncertainty, risk and delivery needs.",
["APPROACH","HOW WORK PROGRESSES","USE WHEN"],[
("Sequential","Stages with planned handovers","Stable scope or formal gates"),
("Iterative","Refine a solution over cycles","Design or needs are uncertain"),
("Incremental","Deliver usable slices of capability","Early value is possible"),
("Risk-driven","Investigate major risks early","Uncertainty or impact is high")],
"Iterative and incremental are compatible; Agile does not forbid planning.")
table("Agile values guide decisions","Agile emphasises collaboration, working outcomes and adaptation.",
["PREFERENCE","PRACTICAL BEHAVIOUR","NOT A LICENSE TO"],[
("People","Talk across roles and resolve issues","Abandon useful tools"),
("Working software","Demonstrate useful increments","Skip necessary documentation"),
("Collaboration","Review outcomes with customers","Ignore contractual constraints"),
("Adaptation","Adjust plans using feedback","Work without goals")],
"Prefer feedback and working outcomes while retaining necessary discipline.")
table("Scrum team accountabilities","A self-managing Scrum Team works towards a shared Product Goal.",
["ACCOUNTABILITY","PRIMARY FOCUS","EXAMPLE"],[
("Product Owner","Value and Product Backlog management","Order work by product value"),
("Scrum Master","Scrum effectiveness and establishment","Coach; help remove impediments"),
("Developers","Plan and create a usable Increment","Adapt work; meet quality criteria")],
"Scrum is a framework within Agile, not a synonym for Agile.",step=1.00)
s=page("Process and lifecycle","Scrum events and feedback","A Sprint lasts one month or less and contains inspection and adaptation events.")
rect(s,M,2.25,12.03,3.60,"white","blue")
txt(s,M+.22,2.43,11.58,.30,"SPRINT / FIXED LENGTH",14,"blue",True)
for i,(a,b) in enumerate([("Planning","Goal and plan"),("Daily Scrum","Adapt daily plan"),("Review","Inspect outcome"),("Retrospective","Improve practice")]):
    x=M+.24+i*2.95
    box(s,x,3.12,2.65,.72,a,"teal" if i==2 else "blue",17)
    txt(s,x,4.10,2.65,.67,b,17,"ink",False,"center")
    if i<3:line(s,x+2.65,3.48,x+2.95,3.48,"muted",True)
txt(s,M+.24,5.22,11.55,.34,"Daily Scrum repeats during the Sprint; release is not tied to the review.",16,"muted")
cue(s,"The Sprint Review inspects product outcomes; the retrospective improves teamwork.")
table("Scrum artefacts and commitments","Each artefact has a commitment that supports transparency and focus.",
["ARTEFACT","PURPOSE","COMMITMENT"],[
("Product Backlog","Evolving ordered work for the product","Product Goal"),
("Sprint Backlog","Selected work and plan for the Sprint","Sprint Goal"),
("Increment","Usable addition to the product","Definition of Done")],
"An Increment must meet the Definition of Done; a review is not a release gate.",step=1.00)
s=page("Architecture map","Modularity, cohesion and coupling","Group related responsibilities and keep dependencies explicit and limited.")
for y,label in [(2.66,"Booking service"),(4.37,"Notification service")]:
    box(s,M,y,2.70,.70,label,"blue",17)
box(s,4.35,2.66,2.55,.70,"Booking store","teal",17)
box(s,4.35,4.37,2.55,.70,"Message gateway","teal",17)
line(s,3.35,3.01,4.35,3.01,"muted",True)
line(s,3.35,4.72,4.35,4.72,"muted",True)
line(s,2.00,3.36,2.00,4.37,"muted",True)
txt(s,2.15,3.66,2.03,.31,"Booking event",15,"muted")
side(s,[("Modularity","Separate a system into units with clear boundaries."),("Cohesion","Keep responsibilities that change together in one unit."),("Coupling","Reduce unnecessary knowledge of other units.")])
cue(s,"Aim for focused modules with explicit contracts; zero coupling is unrealistic.")
table("SOLID: responsibilities and extension","Design around reasons for change and stable variation points.",
["PRINCIPLE","MEANING","EXAMPLE"],[
("S / Single responsibility","One coherent reason to change","Separate booking rules and mail"),
("O / Open-closed","Extend selected behaviour without modifying stable code","Add a notifier via a contract"),
("L / Liskov substitution","Subtypes preserve expected behaviour","All notifiers honour the contract")],
"Use substitutable behaviour, not inheritance alone, as the test.",step=1.00)
table("SOLID: interfaces and dependencies","Keep contracts focused and protect policies from implementation details.",
["PRINCIPLE","MEANING","EXAMPLE"],[
("I / Interface segregation","Clients need not depend on unused operations","Separate sending from reporting"),
("D / Dependency inversion","High-level policy and details depend on abstractions","Booking service uses notifier contract")],
"Dependency injection is one way to implement dependency inversion.",step=1.18)
s=page("Code and implementation","Inject a replaceable dependency","A service depends on the notifier contract rather than a particular delivery mechanism.")
rect(s,M,2.25,6.24,3.70,"ink",None,1)
txt(s,M+.23,2.44,5.78,.28,"PYTHON 3 / DUCK-TYPED CONTRACT",13,"93C5FD",True)
txt(s,M+.23,2.90,5.78,2.85,'class BookingService:\n    def __init__(self, notifier):\n        self.notifier = notifier\n\n    def confirm(self, booking_id):\n        self.notifier.send(booking_id)',16,"white",font=F["code"])
side(s,[("Contract","Notifier supplies send(id) with agreed behaviour."),("Injection","Pass an implementation from outside the service."),("Testability","Use a recording fake without real message delivery.")])
cue(s,"Introduce a boundary when it makes change or verification simpler.")
table("DRY, KISS and YAGNI","Use these heuristics to control accidental complexity, not as absolute laws.",
["HEURISTIC","MEANING","APPLICATION"],[
("DRY","Avoid duplicated knowledge or rules","One authoritative booking rule"),
("KISS","Prefer the simplest adequate design","Use direct code before a framework"),
("YAGNI","Avoid speculative features","Do not build unused integrations")],
"Do not abstract coincidentally similar code before its shared purpose is clear.",step=1.00)
table("Manage technical debt","A design compromise may speed delivery now but increase future change costs.",
["SIGNAL","RESPONSE","TRADE-OFF"],[
("Repeated defects","Add regression tests; fix root cause","Less repeated rework"),
("Tangled changes","Refactor behind stable contracts","Reduce future change risk"),
("Deliberate shortcut","Record reason, impact and review date","Balance urgency and cost"),
("Unused complexity","Remove dead or speculative features","Reduce maintenance burden")],
"Prioritise debt by impact and likelihood; not every imperfection needs immediate repair.")
def self_test():
    class RecordingNotifier:
        def __init__(self):self.sent=[]
        def send(self,booking_id):self.sent.append(booking_id)
    class BookingService:
        def __init__(self,notifier):self.notifier=notifier
        def confirm(self,booking_id):self.notifier.send(booking_id)
    first=RecordingNotifier();second=RecordingNotifier()
    BookingService(first).confirm("B1")
    BookingService(second).confirm("B2")
    assert first.sent==["B1"] and second.sent==["B2"]
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Software-Engineering-Foundations.pptx"))
    print("Dependency injection and recording notifier assertions passed;",len(D.p.slides),"slides")
