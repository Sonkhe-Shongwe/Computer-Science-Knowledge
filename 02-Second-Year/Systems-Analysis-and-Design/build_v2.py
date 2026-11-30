"""Y2-06 Systems Analysis and Design; original RC2 reference."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
from pptx.enum.shapes import MSO_SHAPE
from pptx.util import Inches
from pptx.dml.color import RGBColor
D=Deck("Y2-06 / SYSTEMS ANALYSIS","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def block(s,x,y,w,label,body,ac="blue"):
    txt(s,x,y,w,.25,label.upper(),13,ac,True)
    txt(s,x,y+.33,w,.83,body,18)
def side(s,notes):
    for i,(a,b) in enumerate(notes):block(s,7.30,2.30+i*1.22,5.37,a,b,"amber" if i==2 else "blue")
def box(s,x,y,w,h,label,ac="blue",size=18):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.08,y+.04,w-.16,h-.08,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def table(title,subtitle,headers,rows,principle,xs=(.65,3.65,8.30),ws=(2.85,4.50,4.37),step=.80,size=17):
    s=page("Technical comparison",title,subtitle)
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
    cue(s,principle)
def flat(sh):
    sh.shadow.inherit=False
    return sh
def oval(s,x,y,w,h,label):
    sh=flat(s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x), Inches(y), Inches(w), Inches(h)))
    sh.fill.solid();sh.fill.fore_color.rgb=RGBColor.from_string("E6ECFA")
    sh.line.color.rgb=RGBColor.from_string("1D4ED8")
    t=txt(s,x+.10,y+.06,w-.20,h-.12,label,17,"blue",True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def actor(s,x,y,label):
    sh=flat(s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x-.15), Inches(y), Inches(.30), Inches(.30)))
    sh.fill.background();sh.line.color.rgb=RGBColor.from_string("172033")
    line(s,x,y+.30,x,y+.85,"ink");line(s,x-.28,y+.48,x+.28,y+.48,"ink")
    line(s,x,y+.85,x-.26,y+1.15,"ink");line(s,x,y+.85,x+.26,y+1.15,"ink")
    txt(s,x-.60,y+1.22,1.20,.32,label,16,"ink",True,"center")
def classbox(s,x,y,w,title,attrs,ops):
    rect(s,x,y,w,1.57,"white","blue")
    rect(s,x,y,w,.43,"blueTint","blue")
    txt(s,x+.10,y+.07,w-.20,.28,title,18,"blue",True)
    txt(s,x+.12,y+.52,w-.24,.44,attrs,15)
    line(s,x,y+1.05,x+w,y+1.05,"muted")
    txt(s,x+.12,y+1.13,w-.24,.31,ops,15)
s=page("Process and lifecycle","From business need to design","Analysis establishes what is needed; design proposes how to meet it.")
for i,(a,b) in enumerate([("Need","Avoid double bookings"),("Analysis","Define reservation rules"),("Design","Model slots and workflow"),("Validation","Test outcomes with users")]):
    x=M+i*3.04
    box(s,x,2.68,2.72,.76,a,"teal" if i==3 else "blue",20)
    txt(s,x,3.68,2.72,.78,b,18,"ink",False,"center")
    if i<3:line(s,x+2.72,3.06,x+3.04,3.06,"muted",True)
txt(s,M,5.28,11.9,.43,"Running example: a campus room booking system.",19,"muted",True)
cue(s,"Iterate between discovery, modelling and stakeholder validation.")
table("Elicit requirements from evidence","Use multiple techniques to discover needs, exceptions and conflicting expectations.",
["TECHNIQUE","BEST FOR","LIMITATION"],[
("Interview","Goals, rules and exceptions","Recall and interviewer bias"),
("Observation","Actual work and workarounds","Behaviour may change"),
("Workshop","Resolve conflicting viewpoints","Dominant participants"),
("Document review","Existing rules and forms","Documents may be outdated")],
"Confirm findings with affected stakeholders; do not treat assumptions as facts.")
table("Distinguish requirements","Specify the outcome, constraints and measurable quality expectations.",
["TYPE","ROOM BOOKING EXAMPLE","VERIFY WITH"],[
("Functional","R1: Reserve an available slot","Scenario test"),
("Business rule","R2: At most one booking per slot","Conflict test"),
("Quality","R3: 95% of requests within 2 s","Defined load test"),
("Accessibility","R4: Keyboard-only booking flow","Keyboard task test")],
"Make quality requirements measurable, with conditions and success thresholds.",size=17)
s=page("Architecture map","Use cases define system scope","An actor is an external role; a use case captures a goal of value.")
rect(s,2.20,2.37,4.67,3.49,"white","muted")
txt(s,2.36,2.49,4.35,.29,"ROOM BOOKING SYSTEM",13,"muted",True)
actor(s,1.20,3.42,"Student")
for y,label in [(2.97,"Find available slot"),(4.05,"Reserve slot")]:oval(s,3.02,y,3.13,.76,label)
line(s,1.48,3.90,3.02,3.35,"muted");line(s,1.48,3.90,3.02,4.43,"muted")
side(s,[("Boundary","Defines the system under study."),("Association","Connects the external role to its goals."),("Scope","Internal steps belong in use case descriptions.")])
cue(s,"Use cases describe user goals, not screens or database tables.")
table("Specify a use case","UC1: Reserve slot. Primary actor: Student. Trigger: select a slot.",
["PART","EXAMPLE","OUTCOME"],[
("Precondition","Student authenticated","Booking permitted"),
("Main flow","Choose slot; submit; confirm","Reservation recorded"),
("Alternative","Slot already occupied","No duplicate; show conflict"),
("Postcondition","Success: one reservation exists","Failure: no new reservation")],
"Document the normal path, exceptions and the resulting system state.",size=17)
s=page("Concept anatomy","User stories and acceptance criteria","A story expresses a need; criteria define observable conditions of satisfaction.")
rect(s,M,2.36,6.21,1.55,"blueTint","blue",1)
txt(s,M+.20,2.56,5.78,.29,"STORY / US1",13,"blue",True)
txt(s,M+.20,2.94,5.78,.75,"As a student, I want to reserve a room so I can plan my study session.",19,"ink")
rect(s,M,4.24,6.21,1.46,"tealTint","teal",1)
txt(s,M+.20,4.42,5.78,.26,"AC1 / SUCCESS",13,"teal",True)
txt(s,M+.20,4.78,5.78,.74,"Given an available slot, when I reserve it, then one booking is recorded.",18)
side(s,[("Value","Keep the reason for the request visible."),("AC2 / Conflict","Given an occupied slot, reject a new booking."),("Acceptance","Agree criteria before implementation; verify them later.")])
cue(s,"A story is not a complete specification; clarify rules and edge cases.")
s=page("Process and lifecycle","Activity model: the booking process","An activity diagram shows control flow, decisions and alternate paths.")
# Simplified UML activity model with initial and final nodes.
sh=flat(s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(3.50), Inches(2.42), Inches(.25), Inches(.25)))
sh.fill.solid();sh.fill.fore_color.rgb=RGBColor.from_string("172033");sh.line.fill.background()
line(s,3.625,2.67,3.625,3.02,"muted",True)
box(s,2.45,3.02,2.35,.55,"Try to reserve","blue",17)
line(s,3.625,3.57,3.625,3.79,"muted",True)
sh=flat(s.shapes.add_shape(MSO_SHAPE.DIAMOND, Inches(2.50), Inches(3.79), Inches(2.25), Inches(.92)))
sh.fill.solid();sh.fill.fore_color.rgb=RGBColor.from_string("E6ECFA");sh.line.color.rgb=RGBColor.from_string("1D4ED8")
txt(s,2.78,4.06,1.69,.29,"Reserved?",16,"blue",True,"center")
line(s,2.50,4.25,1.54,4.25,"muted");line(s,1.54,4.25,1.54,4.80,"muted",True)
line(s,4.75,4.25,5.70,4.25,"muted");line(s,5.70,4.25,5.70,4.80,"muted",True)
txt(s,1.58,3.91,.70,.26,"[Yes]",14,"teal",True);txt(s,4.87,3.91,.70,.26,"[No]",14,"amber",True)
box(s,.65,4.80,1.79,.54,"Confirm","teal",17);box(s,4.79,4.80,1.82,.54,"Reject","amber",17)
for x in (1.54,5.70):
    line(s,x,5.34,x,5.61,"muted",True)
    sh=flat(s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x-.15), Inches(5.61), Inches(.30), Inches(.30)))
    sh.fill.background();sh.line.color.rgb=RGBColor.from_string("172033")
    sh=flat(s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(x-.10), Inches(5.66), Inches(.20), Inches(.20)))
    sh.fill.solid();sh.fill.fore_color.rgb=RGBColor.from_string("172033");sh.line.fill.background()
side(s,[("Action","A unit of behaviour in the process."),("Decision","Guard conditions select the next path."),("Concurrency","The reservation attempt checks and creates atomically.")])
cue(s,"Model alternate outcomes; a diagram alone does not enforce a rule.")
s=page("Architecture map","UML class model: static structure","A class describes attributes, operations and relationships among objects.")
classbox(s,.78,2.36,2.80,"Student","studentId","")
classbox(s,4.55,2.36,2.42,"Booking","bookingId","cancel()")
classbox(s,4.55,4.40,2.42,"Slot","slotId","isAvailable()")
line(s,3.58,3.08,4.55,3.08,"muted")
txt(s,3.65,2.72,.26,.26,"1",14,"blue",True);txt(s,4.03,3.25,.48,.27,"0..*",14,"blue",True)
line(s,5.77,3.93,5.77,4.40,"muted")
txt(s,5.92,3.99,.50,.25,"0..1",13,"blue",True);txt(s,5.43,4.10,.25,.25,"1",13,"blue",True)
side(s,[("Student","One student may hold many active bookings."),("Slot","Each active booking refers to one slot."),("Multiplicity","Each slot has at most one active booking.")])
cue(s,"This model represents active bookings only; history is a separate concern.")
s=page("Architecture map","Sequence model: interaction order","A sequence diagram shows messages between participants over time.")
for x,label in [(1.37,"Student UI"),(3.64,"Booking service"),(5.91,"Store")]:
    box(s,x-.76,2.39,1.52,.60,label,"blue",15)
    line(s,x,2.99,x,5.88,"muted",False,True)
for y,a,b,label in [(3.48,1.37,3.64,"reserve(slot)"),(4.17,3.64,5.91,"tryReserve()"),(4.86,5.91,3.64,"result"),(5.55,3.64,1.37,"confirmation / conflict")]:
    line(s,a,y,b,y,"muted",True, b<a)
    txt(s,min(a,b)+.06,y-.30,abs(b-a)-.12,.27,label,13,"ink",False,"center")
side(s,[("Lifelines","Represent participating roles or objects."),("Messages","Read top to bottom; calls and replies differ."),("Atomic store","tryReserve checks and creates as one operation.")])
cue(s,"Sequence diagrams make responsibility and interaction order explicit.")
table("Trace requirements to evidence","Traceability connects needs, design decisions and verification.",
["REQUIREMENT","DESIGN / CRITERION","VERIFICATION"],[
("R1: reserve","UC1 / AC1 success","T1: available slot"),
("R2: no duplicates","Atomic reservation / AC2","T2: occupied slot"),
("R3: response time","Measured service target","T3: defined load"),
("R4: keyboard flow","Keyboard-accessible prototype","T4: keyboard task")],
"Keep unresolved requirements visible; a trace link is not a test result.")
s=page("Concept anatomy","Prototype before implementation","A prototype makes assumptions about user interaction visible and testable.")
rect(s,M,2.31,6.25,3.63,"white","muted",1)
txt(s,M+.25,2.53,5.75,.38,"Reserve a room",23,"ink",True)
txt(s,M+.25,3.13,5.70,.30,"Slot",16,"ink",True)
rect(s,M+.25,3.52,5.70,.55,"white","muted",1)
txt(s,M+.40,3.63,5.36,.29,"Room A / 10:00 to 11:00",17,"ink")
box(s,M+.25,4.35,2.66,.64,"Reserve slot","blue",18)
txt(s,M+.25,5.26,5.70,.33,"Status: available",16,"teal",True)
side(s,[("Low fidelity","Test labels, layout and flow cheaply."),("High fidelity","Test realistic interaction and feedback."),("Limit","A prototype is not evidence of production reliability.")])
cue(s,"Make the next user action and system feedback clear.")
table("Evaluate usability and accessibility","Define users, tasks, context and observable measures before testing.",
["METHOD","MEASURE / CHECK","EXAMPLE"],[
("Task testing","Completion, errors, time","Reserve a room unaided"),
("Heuristic review","Consistency, feedback, recovery","Explain a booking conflict"),
("Accessibility","Keyboard, focus, contrast, labels","Complete without a mouse"),
("Iteration","Prioritise observed barriers","Fix; repeat the task")],
"Accessibility needs manual evaluation as well as automated checks.",size=17)
table("Validate needs and solutions","Separate requirement validity from the quality of the implemented solution.",
["CHECK","QUESTION","EVIDENCE"],[
("Requirement","Is this the right outcome?","Stakeholder review"),
("Consistency","Do models agree on the rules?","Trace and scenario walk"),
("Feasibility","Can constraints be achieved?","Prototype or technical spike"),
("Acceptance","Does the solution satisfy criteria?","Observed test results")],
"Record assumptions, decisions and evidence rather than treating diagrams as proof.")
# Small model-level checks; not a real concurrency or usability evaluation.
requirements={"R1","R2","R3","R4"}
trace={"R1":("UC1","AC1","T1"),"R2":("atomic reservation","AC2","T2"),
       "R3":("service target","95% within 2 s","T3"),"R4":("keyboard prototype","keyboard flow","T4")}
def reserve(active,slot,student):
    if slot in active:return False
    active[slot]=student
    return True
def self_test():
    assert set(trace)==requirements
    assert len({v[2] for v in trace.values()})==len(requirements)
    active={}
    assert reserve(active,"A10","S1")
    assert not reserve(active,"A10","S2") and active=={"A10":"S1"}
    assert reserve(active,"A11","S2")
    assert len(active)==2
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Systems-Analysis-and-Design-v2.pptx"))
    print("Trace completeness and sequential reservation scenario checks passed;",len(D.p.slides),"slides; no live load or usability test")
