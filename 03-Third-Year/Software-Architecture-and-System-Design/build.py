"""Y3-02: original quick-reference deck using approved RC2 components."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *

D=Deck('Y3-02 / ARCHITECTURE','CS KNOWLEDGE / YEAR 03')

def two(section,title,subtitle,left,right,insight):
    s=D.page(section,title,subtitle)
    w=5.65
    for i,(heading,items) in enumerate((left,right)):
        x=M+i*6.25
        txt(s,x,2.17,w,.42,heading,24,'blue' if i==0 else 'teal',True)
        for j,(label,body) in enumerate(items):
            y=2.83+j*1.04
            txt(s,x,y,w,.24,label.upper(),13,'blue' if j<2 else 'amber',True)
            txt(s,x,y+.32,w,.68,body,18)
    line(s,6.63,2.16,6.63,5.95)
    banner(s,'Decision',insight)
    return s

def block(s,x,y,w,h,title,detail='',accent='blue'):
    rect(s,x,y,w,h,{'ink':'ink','blue':'blueTint','teal':'tealTint','amber':'amberTint'}[accent],accent,1)
    txt(s,x+.12,y+.16,w-.24,.31,title,19,'white' if accent=='ink' else accent,True,'center')
    if detail: txt(s,x+.12,y+.55,w-.24,h-.60,detail,15,'white' if accent=='ink' else 'ink',False,'center')

def flow(section,title,subtitle,items,notes,insight):
    s=D.page(section,title,subtitle); n=len(items); gap=.44; w=(W-2*M-gap*(n-1))/n
    for i,(name,detail) in enumerate(items):
        x=M+i*(w+gap)
        block(s,x,2.58,w,1.35,name,detail,'ink' if i==0 else 'teal' if i==n-1 else 'blue')
        if i<n-1: line(s,x+w,3.255,x+w+gap,3.255,'muted',True)
    for i,(label,body) in enumerate(notes):
        note(s,M+i*6.20,4.58,5.70,label,body,'blue' if i==0 else 'amber',18)
    banner(s,'Interview',insight)
    return s

two('Foundations','Architecture is a set of decisions','Structure, responsibilities, interactions and constraints shape system qualities.',
    ('Functional requirements',[('What','Features and business rules.'),('Example','A customer can place an order.'),('Risk','A feature list alone says little about reliability.')]),
    ('Quality attributes',[('How well','Latency, availability, security and maintainability.'),('Example','95% of valid requests finish within 200 ms.'),('Trade-off','Optimising one quality can make another harder.')]),
    'State the workload, constraints and measurable success criteria first.')

flow('Boundaries','Define the system boundary','Use context and container views before diving into implementation.',
    [('Customer','External actor'),('Order system','Owned application'),('Payment API','External dependency')],
    [('Interfaces','Name owners, responsibilities and the data crossing each boundary.'),('Failure scope','External systems can fail; define timeouts and degraded behaviour.')],
    'A context diagram shows actors and systems; containers show deployable/runnable units.')

flow('Architecture styles','Layered architecture','Separate responsibilities; logical layers are not necessarily physical tiers.',
    [('Presentation','UI and input'),('Application','Use-case flow'),('Domain','Business rules'),('Data access','Persistence adapter')],
    [('Dependency rule','This example uses downward calls; keep business rules out of UI and SQL.'),('Trade-off','Layering aids change but can add boilerplate and latency.')],
    'A layer is a logical separation; a tier is a deployment separation.')

s=D.page('Architecture styles','Model, View, Controller','Separate domain state, presentation and input coordination.')
block(s,.85,2.42,3.00,1.22,'View','Renders state','teal')
block(s,5.15,2.42,3.00,1.22,'Controller','Handles input','blue')
block(s,9.45,2.42,3.00,1.22,'Model','State and rules','ink')
line(s,3.85,3.03,5.15,3.03,'muted',True);txt(s,3.90,2.73,1.20,.23,'input',13,'muted',False,'center')
line(s,8.15,3.03,9.45,3.03,'muted',True);txt(s,8.20,2.73,1.20,.23,'updates',13,'muted',False,'center')
line(s,10.95,3.64,10.95,4.18,'muted');line(s,10.95,4.18,2.35,4.18,'muted');line(s,2.35,4.18,2.35,3.64,'muted',True)
txt(s,5.00,4.32,3.33,.26,'state for rendering',15,'muted',False,'center')
note(s,M,4.92,5.70,'Value','Test domain logic separately from presentation.','teal',18)
note(s,6.85,4.92,5.70,'Caution','MVC interactions vary across frameworks.','amber',18)
banner(s,'Interview','MVC is a presentation pattern, not a deployment topology.')

s=D.page('Architecture styles','Modular monolith or microservices?','The distinction is deployment and ownership, not the number of source files.')
for x,title in [(M,'Modular monolith'),(6.90,'Microservices')]:txt(s,x,2.15,5.70,.42,title,24,'blue',True)
rect(s,M,2.76,5.65,1.55,'white','line',1)
txt(s,M+.15,2.88,5.35,.24,'ONE DEPLOYABLE',12,'muted',True,'center')
for i,t in enumerate(['Orders','Stock','Billing']):
    block(s,M+.15+i*1.82,3.21,1.62,.75,t,'','blue')
for i,t in enumerate(['Orders','Stock','Billing']):
    block(s,6.90+i*1.94,3.03,1.70,.90,t,'','teal')
    if i<2:line(s,8.60+i*1.94,3.48,8.84+i*1.94,3.48,'muted',True)
txt(s,6.90,4.11,5.58,.32,'Separate deployables and owned interfaces',15,'muted',False,'center')
note(s,M,4.75,5.65,'Trade-off','Simpler operations; deploy and scale the application together.','blue',18)
note(s,6.90,4.75,5.65,'Trade-off','Independent release and scaling; network and consistency costs.','amber',18)
banner(s,'Decision','Start modular; split when independent ownership or scaling justifies the cost.')

flow('Communication','Events and asynchronous work','An event describes a fact that has happened; consumers react independently.',
    [('Producer','Order placed'),('Broker','Topic or stream'),('Consumers','Stock and billing')],
    [('Decoupling','Producers need not call each consumer synchronously.'),('Delivery risks','Design for duplicates, ordering scope, delayed processing and replay.')],
    'Events differ from commands: an event reports a fact; a command requests action.')

two('Communication','Design useful API contracts','An API is a boundary with agreed inputs, outputs and failure semantics.',
    ('Contract',[('Shape','Resource identifiers, schema and validation.'),('HTTP example','GET /orders/42 returns an order or 404.'),('Compatibility','Add optional fields; version breaking changes.')]),
    ('Operational behaviour',[('Failure','Timeouts, bounded retries and clear errors.'),('Idempotency','Repeated intended effect stays the same.'),('Security','Authenticate and authorise each operation.')]),
    'A retry-safe API is designed; HTTP POST is not automatically idempotent.')

s=D.page('Scale','Scale up or scale out','Capacity grows only when the bottleneck can actually be relieved.')
txt(s,M,2.19,5.65,.41,'Vertical scaling',24,'blue',True)
txt(s,6.90,2.19,5.65,.41,'Horizontal scaling',24,'teal',True)
block(s,1.15,3.00,1.90,1.12,'Server','2 CPU','blue')
line(s,3.05,3.56,3.60,3.56,'muted',True)
block(s,3.60,2.80,2.35,1.52,'Server','8 CPU','ink')
block(s,7.00,2.85,2.05,1.15,'Balancer','Route traffic','ink')
for i in range(3):
    yy=2.62+i*.72
    line(s,9.05,3.425,10.08,yy+.30,'muted',True)
    block(s,10.08,yy,2.20,.60,'Instance '+str(i+1),'','teal')
note(s,M,4.72,5.65,'Limit','Hardware ceiling; larger failure domain.','amber',18)
note(s,6.90,4.72,5.65,'Limit','Shared state, database and coordination may bottleneck.','amber',18)
banner(s,'Interview','Prefer stateless request handlers when distributing traffic; measure before scaling.')

two('Performance','Measure performance under load','A fast single request does not establish capacity or tail latency.',
    ('User-facing signals',[('Latency','Elapsed time per request; inspect p50 and p95.'),('Throughput','Completed requests per second.'),('Error rate','Failed requests / total requests.')]),
    ('Resource signals',[('Saturation','CPU, memory, I/O, connection or queue pressure.'),('Measurement','Repeat under a defined workload and concurrency.'),('Diagnosis','Profile and trace; fix the measured bottleneck.')]),
    'Watch latency, traffic, errors and saturation together; averages hide tails.')

s=D.page('Performance','Cache-aside reads','Cache frequently requested data while preserving the source of truth.')
block(s,.85,2.68,2.75,1.26,'Application','Check key','ink')
block(s,5.30,2.68,2.75,1.26,'Cache','Hit or miss','blue')
block(s,9.75,2.68,2.75,1.26,'Database','Authoritative data','teal')
line(s,3.60,3.31,5.30,3.31,'muted',True);txt(s,3.70,2.98,1.50,.26,'lookup',14,'muted',False,'center')
line(s,2.225,3.94,2.225,4.32,'muted');line(s,2.225,4.32,11.125,4.32,'muted');line(s,11.125,4.32,11.125,3.94,'muted',True)
txt(s,4.00,4.43,5.35,.28,'miss: application reads DB, then populates cache',14,'muted',False,'center')
note(s,M,4.98,5.70,'Benefit','Lower read latency and database load.','teal',18)
note(s,6.85,4.98,5.70,'Risk','Stale data; define expiry and invalidation.','amber',18)
banner(s,'Interview','A cache is not automatically consistent with the database.')

flow('Performance','Queue-based load levelling','Buffer bursts so workers process jobs at a controlled rate.',
    [('API','Accept request'),('Durable queue','Pending jobs'),('Worker pool','Process and ack'),('Result store','Persist status')],
    [('Benefit','Absorb short spikes and decouple request time from processing.'),('Backpressure','Bound queue depth; monitor lag, retry safely and handle poison jobs.')],
    'A queue shifts work in time; it cannot fix sustained overload by itself.')

two('Reliability','Availability, reliability and recovery','Design for faults and verify service objectives against real measurements.',
    ('Service objectives',[('Availability','Fraction of eligible time or requests served successfully.'),('Reliability','Correct operation over a specified period.'),('Example','99.9% time availability allows 43.2 min in 30 days.')]),
    ('Failure design',[('Contain','Timeouts, isolation and circuit breakers.'),('Recover','Redundancy, tested backups and failover.'),('Targets','RTO: restore time; RPO: tolerable data loss in time.')]),
    'Redundancy does not replace backups; test recovery and failure paths.')

two('Platform constraints','Web, mobile and desktop','Architecture follows the deployment environment and user workflow.',
    ('Web and mobile',[('Web','Browser/server boundary, network latency and sessions.'),('Mobile','Intermittent links, battery and background limits.'),('Design','Offline cache and sync need conflict handling.')]),
    ('Desktop and local-first',[('Desktop','Local files, process lifetime and OS permissions.'),('Local-first','Useful work without network; sync when available.'),('Design','Atomic writes, backups and versioned local state.')]),
    'Separate domain logic from platform adapters to preserve portability.')

flow('Platform constraints','Embedded and real-time systems','A real-time system must meet timing constraints, not merely run quickly.',
    [('Sensor','Sample input'),('Controller','Compute action'),('Actuator','Apply output')],
    [('Constraints','Limited RAM, CPU, energy and deadlines shape scheduling and I/O.'),('Safety','Hard deadlines cannot be missed; worst-case timing matters.')],
    'Soft real-time tolerates some deadline misses with degraded quality.')

s=D.page('Decision reference','Design a small order system','Start with a modular application and add infrastructure only for a measured need.')
block(s,.85,2.65,2.55,1.16,'Client','Order request','ink')
block(s,4.05,2.65,2.85,1.16,'Order module','Validate and save','blue')
block(s,9.65,2.65,2.85,1.16,'Database','Order + outbox','teal')
line(s,3.40,3.23,4.05,3.23,'muted',True);line(s,6.90,3.23,9.65,3.23,'muted',True)
txt(s,7.13,2.87,2.30,.28,'atomic transaction',14,'muted',False,'center')
block(s,9.65,4.37,2.85,1.10,'Relay / queue','Deliver event','blue')
block(s,4.05,4.37,2.85,1.10,'Notification','Idempotent worker','teal')
line(s,11.075,3.81,11.075,4.37,'muted',True);line(s,9.65,4.92,6.90,4.92,'muted',True)
txt(s,7.16,4.59,2.24,.25,'async event',14,'muted',False,'center')
txt(s,.85,4.39,2.65,.28,'CHECK FIRST',13,'amber',True)
txt(s,.85,4.74,2.65,1.02,'Peak load, failure modes, consistency and recovery.',18)
banner(s,'Decision','An outbox avoids the dual-write gap; consumers still need duplicate handling.')

# Validate the displayed illustrative availability calculation.
assert abs(30*24*60*(1-.999)-43.2)<1e-9
assert len(D.p.slides)==15
for slide in D.p.slides:
    for shape in slide.shapes:
        try:flat(shape)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Software-Architecture-and-System-Design.pptx'))
D.save(out)
print('Illustrative 30-day availability arithmetic assertion passed; no runtime system benchmark.')
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
