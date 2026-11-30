"""Y1-05: Information Systems and Business, RC2 visual reference."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *

D=Deck("Y1-05 / IS & BUSINESS","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body,kind="Principle"):banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.86,body,size)
def box(s,x,y,w,h,label,accent="blue",size=19):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.09,y+.05,w-.18,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def table(s,headers,rows,xs,ws,step=.83,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.25,w-.14,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.88+i*step
        line(s,xs[0],y-.16,W-M,y-.16)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):txt(s,x,y,w-.16,step-.17,v,size,"ink" if j<len(row)-1 else "teal",j==0)
def sequence(s,items,y=2.62):
    n=len(items);gap=.40;w=(W-2*M-gap*(n-1))/n
    for i,(a,b) in enumerate(items):
        x=M+i*(w+gap)
        node(s,x,y,w,1.36,a,b,"teal" if i==n-1 else "blue")
        if i<n-1:line(s,x+w,y+.68,x+w+gap,y+.68,"muted",True)

s=page("Concept anatomy","What is an information system?","A socio-technical system combines people, processes, data and technology.")
for i,(a,b,c) in enumerate([
    ("People","Perform work and make decisions.","Order clerk, customer, manager"),
    ("Processes","Define how work is performed.","Validate, fulfil, invoice"),
    ("Data","Represent business events and facts.","Orders, products, stock levels"),
    ("Technology","Capture, process and share information.","Applications, databases, networks")
]):
    x=M+(i%2)*6.20;y=2.28+(i//2)*1.83
    txt(s,x,y,5.70,.39,a,23,"blue",True)
    txt(s,x,y+.48,5.70,.56,b,19)
    txt(s,x,y+1.08,5.70,.54,c,17,"teal")
cue(s,"Buying software alone does not improve a broken process or poor data.")

s=page("Process and lifecycle","From data to business decisions","Information becomes useful when it is organised and interpreted in context.")
sequence(s,[("Capture","Order records"),("Process","Check and group"),("Inform","Late-order rate"),("Act","Adjust capacity")])
block(s,M,4.53,5.70,"Data quality","Accurate, complete, timely data supports reliable decisions.")
block(s,6.89,4.53,5.78,"Feedback","Measure the outcome, then refine the process or decision.","teal")
cue(s,"A dashboard is useful only if its measures support a real decision.")

s=page("Process and lifecycle","Business processes and handoffs","A process transforms inputs into an outcome across roles and systems.")
sequence(s,[("Receive","Sales"),("Validate","Operations"),("Dispatch","Warehouse"),("Invoice","Finance")],2.50)
block(s,M,4.48,5.70,"As-is","Map the current process; find delays, errors and duplicate work.")
block(s,6.89,4.48,5.78,"To-be","Design a better flow, assign owners and measure the result.","teal")
cue(s,"Business process management is continuous: model, execute, measure and improve.")

s=page("Decision reference","Stakeholders and business rules","Translate stakeholder needs into clear, testable system behaviour.")
table(s,["STAKEHOLDER","NEED","EXAMPLE RULE"],[
("Customer","Reliable delivery promise","Confirm only available stock"),
("Warehouse","Accurate stock records","Reserve quantity on confirmation"),
("Finance","Correct invoices","Invoice only dispatched items"),
("Manager","Accountable operations","Escalate overdue orders")],
[M,3.75,8.20],[2.80,4.10,4.47],step=.81)
cue(s,"A business rule defines a constraint or decision; a requirement states needed capability.","Interview")

s=page("Technical comparison","Systems at different decision levels","Different systems support operational, tactical and strategic decisions.")
table(s,["SYSTEM","PURPOSE","EXAMPLE"],[
("TPS","Record routine transactions","Capture sales and payments"),
("MIS","Summarise operational results","Weekly fulfilment report"),
("DSS / BI","Explore evidence and alternatives","Forecast demand; compare scenarios"),
("Executive view","Monitor strategic outcomes","Profitability and service trends")],
[M,3.45,8.15],[2.65,4.45,4.52],step=.83)
cue(s,"These categories overlap in modern products; choose by decision and user need.")

s=page("Architecture map","Enterprise systems","Integrated enterprise applications connect activities across departments.")
box(s,4.60,3.39,4.10,.91,"ERP / shared records","ink",22)
for x,a,b,ac in [(M,"CRM","Customer interactions","blue"),(9.74,"SCM","Supply chain management","teal")]:
    box(s,x,3.39,2.93,.91,a,ac,23)
    txt(s,x,4.60,2.93,.58,b,17,"muted",False,"center")
line(s,3.58,3.76,4.60,3.76,"muted",True)
line(s,4.60,4.00,3.58,4.00,"muted",True)
line(s,8.70,3.76,9.74,3.76,"muted",True)
line(s,9.74,4.00,8.70,4.00,"muted",True)
txt(s,4.60,4.60,4.10,.62,"Finance, inventory, procurement",17,"muted",False,"center")
txt(s,M,2.38,12,.49,"Enterprise resource planning (ERP)   |   Customer relationship management (CRM)",18,"ink")
cue(s,"Integration reduces duplicate entry but depends on shared definitions and data quality.")

s=page("Process and lifecycle","Align IS strategy with business value","Start with an organisational objective, then select capabilities and measures.")
sequence(s,[("Objective","Faster delivery"),("Capability","Stock visibility"),("Initiative","Integrated data"),("Measure","On-time rate")],2.55)
block(s,M,4.52,5.70,"Business case","Compare expected benefits, total cost, risk and feasibility.")
block(s,6.89,4.52,5.78,"Governance","Assign decision rights, owners and outcome measures.","teal")
cue(s,"Technology is an enabler. The business outcome is the reason for the investment.")

s=page("Decision reference","Acquire or build a system?","Compare fit, lifecycle cost, delivery risk and control before choosing.")
table(s,["OPTION","BEST FIT","TRADE-OFF"],[
("Build","Distinctive business capability","More delivery and maintenance effort"),
("Buy / configure","Common, mature requirements","Vendor fit and upgrade constraints"),
("Subscribe (SaaS)","Standard service; faster adoption","Recurring cost and supplier reliance")],
[M,3.45,8.15],[2.65,4.45,4.52],step=1.0)
txt(s,M,5.61,12,.38,"Assess integration, security, data portability and exit costs in every option.",18,"muted")
cue(s,"Total cost of ownership includes implementation, operation, support and exit.","Interview")

s=page("Process and lifecycle","Organisational change","A new system succeeds when people adopt the redesigned way of working.")
sequence(s,[("Prepare","Engage owners"),("Pilot","Test real work"),("Roll out","Train and support"),("Improve","Review adoption")],2.54)
block(s,M,4.57,5.70,"Resistance","Understand workload, incentives and skills; involve affected users.")
block(s,6.89,4.57,5.78,"Success measures","Adoption, error rate, cycle time and user feedback.","teal")
cue(s,"A technically successful deployment can still fail if the business does not adopt it.")

s=page("Decision reference","Ethics, controls and value","Responsible information systems protect stakeholders while delivering measurable benefits.")
for i,(a,b,c) in enumerate([
("Privacy","Collect only necessary data.","Minimise access and retention."),
("Integrity","Keep records accurate and traceable.","Validation and audit trails."),
("Fairness","Consider who may be harmed.","Review outcomes and exceptions."),
("Accountability","Make ownership and decisions clear.","Assign controls and review KPIs.")
]):
    y=2.30+i*.90
    txt(s,M,y,2.62,.40,a,22,"blue",True)
    txt(s,3.52,y,4.68,.64,b,18)
    txt(s,8.46,y,4.20,.64,c,18,"teal")
    if i<3:line(s,M,y+.74,W-M,y+.74)
cue(s,"Measure benefits against a baseline; balance value, risk and stakeholder impact.")

if __name__=="__main__":
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Information-Systems-and-Business.pptx"))
    print("Qualitative business scenarios; no executable examples claimed;",len(D.p.slides),"slides")
