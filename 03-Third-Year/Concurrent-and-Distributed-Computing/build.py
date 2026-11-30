"""Y3-04 quick reference; approved RC2 framework."""
import sys, threading, asyncio
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-04 / CONCURRENCY','CS KNOWLEDGE / YEAR 03')

def pair(section,title,subtitle,left,right,insight):
    s=D.page(section,title,subtitle)
    for i,(head,items) in enumerate((left,right)):
        x=M+i*6.25
        txt(s,x,2.17,5.65,.40,head,24,'blue' if i==0 else 'teal',True)
        for j,(label,body) in enumerate(items):
            y=2.80+j*1.08
            txt(s,x,y,5.65,.24,label.upper(),13,'amber' if j==2 else 'blue',True)
            txt(s,x,y+.31,5.65,.71,body,18)
    line(s,6.63,2.15,6.63,5.96)
    banner(s,'Decision',insight)
    return s

def box(s,x,y,w,h,title,detail,accent='blue'):
    rect(s,x,y,w,h,{'ink':'ink','blue':'blueTint','teal':'tealTint','amber':'amberTint'}[accent],accent,1)
    txt(s,x+.12,y+.16,w-.24,.32,title,19,'white' if accent=='ink' else accent,True,'center')
    txt(s,x+.12,y+.55,w-.24,h-.60,detail,15,'white' if accent=='ink' else 'ink',False,'center')

def flow(section,title,subtitle,items,notes,insight):
    s=D.page(section,title,subtitle);n=len(items);gap=.44;w=(W-2*M-gap*(n-1))/n
    for i,(name,detail) in enumerate(items):
        x=M+i*(w+gap)
        box(s,x,2.58,w,1.35,name,detail,'ink' if i==0 else 'teal' if i==n-1 else 'blue')
        if i<n-1:line(s,x+w,3.255,x+w+gap,3.255,'muted',True)
    for i,(label,body) in enumerate(notes):note(s,M+i*6.20,4.58,5.70,label,body,'blue' if i==0 else 'amber',18)
    banner(s,'Interview',insight)
    return s

pair('Foundations','Concurrency and parallelism','Concurrency structures overlapping tasks; parallelism executes work simultaneously.',
    ('Concurrency',[('Purpose','Make progress across multiple tasks.'),('Example','Serve requests while waiting for I/O.'),('Constraint','Interleaving creates coordination risks.')]),
    ('Parallelism',[('Purpose','Use multiple execution units at once.'),('Example','Process independent image tiles.'),('Constraint','Communication and serial work limit gains.')]),
    'A concurrent program can run on one core; parallel execution needs multiple execution units.')

s=D.page('Threads','Threads share process resources','A thread has its own execution context but shares its process address space.')
rect(s,M,2.35,W-2*M,3.32,'white','line',1)
txt(s,M+.24,2.48,W-2*M-.48,.29,'PROCESS / SHARED ADDRESS SPACE',15,'muted',True)
for i,t in enumerate(['Thread A','Thread B','Thread C']):
    x=M+.30+i*4.04
    box(s,x,3.00,3.58,1.00,t,'Stack and registers','blue')
    line(s,x+1.79,4.00,x+1.79,4.36,'muted',True)
rect(s,M+.30,4.36,W-2*M-.60,.85,'tealTint','teal',1)
txt(s,M+.48,4.58,W-2*M-.96,.32,'Shared heap, code and process resources',19,'teal',True,'center')
banner(s,'Interview','Processes isolate address spaces; threads need synchronisation for shared mutable state.')

s=D.page('Shared state','Race conditions and lost updates','The result depends on the ordering of unsynchronised operations.')
xs=[M,2.10,6.60,10.85]
for x,w,t in zip(xs,[1.15,4.20,4.00,1.75],['STEP','THREAD A','THREAD B','COUNT']):txt(s,x,2.23,w,.32,t,14,'blue',True)
rows=[('1','Read count = 0','Waiting','0'),('2','Waiting','Read count = 0','0'),('3','Write 0 + 1','Waiting','1'),('4','Done','Write 0 + 1','1')]
for i,row in enumerate(rows):
    y=2.85+i*.67;line(s,M,y-.12,W-M,y-.12)
    for j,(x,w,t) in enumerate(zip(xs,[1.15,4.20,4.00,1.75],row)):txt(s,x,y,w,.43,t,18,'amber' if j==3 and i==3 else 'ink',j==3)
txt(s,M,5.66,W-2*M,.35,'Expected 2, observed 1: read, modify and write are not one indivisible operation.',18,'amber',True)
banner(s,'Decision','Protect the entire critical section, not just the final write.')

pair('Shared state','Synchronisation primitives','Choose the primitive that matches the resource and coordination requirement.',
    ('Mutual exclusion',[('Mutex / lock','Only one holder enters a critical section.'),('Semaphore','Permit up to a configured number of holders.'),('Atomic operation','Indivisible update under a defined memory model.')]),
    ('Coordination',[('Condition variable','Wait for a predicate; recheck after waking.'),('Barrier','Wait until the required participants arrive.'),('Memory visibility','Use the language memory model and primitives.')]),
    'A lock protects a shared invariant only when all relevant accesses follow its discipline.')

s=D.page('Shared state','Protect an update in Python','A lock serialises access to the shared counter, not all unrelated work.')
rect(s,M,2.25,6.00,3.73,'ink',None,1)
txt(s,M+.22,2.43,5.56,.30,'PYTHON / THREADING',13,'93C5FD',True)
code="""lock = threading.Lock()
count = 0

def increment():
    global count
    with lock:
        count += 1"""
txt(s,M+.22,2.91,5.56,2.55,code,19,'white',font=F['code'])
for i,(l,b) in enumerate([('Critical section','Read and update under the same lock.'),('Test','Four threads perform 1,000 increments each.'),('Limit','Contention can reduce throughput.')]):
    note(s,7.12,2.33+i*1.24,5.48,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Interview','Do not rely on a runtime implementation detail for compound-operation atomicity.')

pair('Shared state','Deadlock, starvation and livelock','Progress can fail even when individual operations are correct.',
    ('Deadlock',[('Cycle','Tasks hold resources while waiting for each other.'),('Prevention','Acquire multiple locks in a consistent order.'),('Recovery','Abort or release work only when safe.')]),
    ('Other progress failures',[('Starvation','A runnable task repeatedly misses access.'),('Livelock','Tasks react but do not make useful progress.'),('Mitigation','Fairness, bounded retry and backoff where suitable.')]),
    'Avoid holding a lock across unbounded network or blocking I/O operations.')

s=D.page('Asynchronous I/O','An event loop coordinates waiting','Cooperative tasks yield at await points so other ready tasks can run.')
for i,(x,t,d,a) in enumerate([(M,'Task A','Starts I/O','ink'),(4.82,'Event loop','Runs ready work','blue'),(8.98,'Task B','Runs while A waits','teal')]):
    box(s,x,2.65,3.67,1.36,t,d,a)
line(s,4.32,3.33,4.82,3.33,'muted',True);line(s,8.49,3.33,8.98,3.33,'muted',True)
note(s,M,4.72,5.70,'Use','Many network or file waits with compatible async APIs.','blue',18)
note(s,6.85,4.72,5.70,'Caution','Blocking calls and CPU-heavy loops can stall the event loop.','amber',18)
banner(s,'Decision','Async I/O is concurrency, not automatic multicore parallelism.')

s=D.page('Parallelism','Amdahl’s law limits speedup','For a fixed workload, the serial fraction sets a theoretical upper bound.')
txt(s,M,2.22,5.65,.31,'ILLUSTRATIVE WORKLOAD',14,'blue',True)
txt(s,M,2.75,5.65,.62,'S(N) = 1 / (s + (1 - s) / N)',23,'ink',True)
txt(s,M,3.53,5.65,.52,'s = 0.20 serial fraction; N = worker count',18)
note(s,M,4.45,5.65,'Assumptions','Ideal parallel work; no extra overhead.','amber',18)
for i,(n,value) in enumerate([(1,1),(2,1.667),(4,2.5),(8,3.333)]):
    y=2.35+i*.83
    txt(s,6.75,y,1.10,.30,str(n)+' workers',13,'muted',True)
    rect(s,8.08,y,3.68*value/5,.28,'blue')
    txt(s,11.90,y-.015,.75,.31,f'{value:.2f}x',15,'ink',True,'right')
txt(s,6.75,5.70,5.88,.30,'Upper limit as N grows: 5x',17,'teal',True)
banner(s,'Decision','Measure serial bottlenecks, scheduling, contention and communication costs.')

pair('Distributed systems','Local versus distributed execution','Independent machines communicate by messages rather than shared memory.',
    ('Local concurrency',[('Communication','Shared state or local message passing.'),('Failure','A process may fail while others survive.'),('Coordination','Locks and local scheduling primitives.')]),
    ('Distributed execution',[('Communication','Network messages, serialization and protocols.'),('Failure','Nodes and links can fail independently.'),('Coordination','No perfect shared clock or failure detector.')]),
    'A network timeout does not prove that a remote operation failed.')

flow('Communication','Message passing and delivery','Producers and consumers communicate through a defined message contract.',
    [('Producer','Create message'),('Channel','Buffer / transport'),('Consumer','Process message')],
    [('Delivery semantics','At-most-once can lose work; at-least-once can repeat it.'),('Ordering','Define ordering scope, acknowledgement and retry policy.')],
    'Exactly-once delivery or processing requires specific guarantees and boundaries.')

pair('Distributed failures','Partial failure and uncertainty','Distinguish a remote fault from an unknown result.',
    ('Failure models',[('Crash-stop','A node stops executing and does not return.'),('Omission','Messages may be lost or not delivered.'),('Partition','Groups cannot communicate reliably.')]),
    ('Design response',[('Timeout','Bound local waiting; result may be unknown.'),('Byzantine fault','A component may behave arbitrarily.'),('Assumptions','Choose the protocol for the failure model.')]),
    'Fault tolerance is conditional on assumptions about nodes, networks and timing.')

s=D.page('Coordination','Consensus and leader election','Agree on a value or log order despite specified faults.')
box(s,M,3.06,2.75,1.25,'Leader','Proposes entry','ink')
for i,(y,t) in enumerate([(2.28,'Follower A'),(4.11,'Follower B')]):
    line(s,M+2.75,3.685,5.02,y+.59,'muted',True)
    box(s,5.02,y,2.90,1.18,t,'Replicate entry','blue')
box(s,9.24,3.06,3.03,1.25,'Commit','Protocol rule','teal')
for y in [2.87,4.70]:line(s,7.92,y,9.24,3.685,'muted',True)
txt(s,M,5.57,W-2*M,.35,'Illustrative leader-based consensus: a majority is 2 of 3; election alone does not ensure safety.',17)
banner(s,'Interview','Raft uses terms, majority quorums and log rules; progress needs sufficient connectivity.')

pair('Resilience','Retries and idempotency','Design retries around the possibility that the first attempt already succeeded.',
    ('Retry policy',[('Bound','Set deadlines and maximum attempts.'),('Backoff','Increase delays and add jitter.'),('Scope','Retry transient faults, not permanent errors.')]),
    ('Idempotent handling',[('Key','Identify the intended operation uniquely.'),('Record','Persist outcome atomically with the effect.'),('Duplicate','Return prior outcome; reject conflicting reuse.')]),
    'Retrying a non-idempotent operation may duplicate its effect.')

flow('Resilience','Fault tolerance in practice','A durable workflow must recover without losing or duplicating intended effects.',
    [('Receive','Validate and identify'),('Commit','Effect + dedup record'),('Acknowledge','After durable commit')],
    [('Recovery','Redelivery repeats the key; return the stored outcome.'),('Boundaries','External side effects need their own idempotency or reconciliation.')],
    'Redundancy, health checks and failover help only within tested failure assumptions.')

# Verify the exact displayed lock example with real threads.
ns={'threading':threading}
exec(code,ns)
def worker():
    for _ in range(1000):
        ns['increment']()
threads=[threading.Thread(target=worker) for _ in range(4)]
for t in threads:t.start()
for t in threads:t.join()
assert ns['count']==4000
assert abs(1/(.20+.80/4)-2.5)<1e-9
assert abs(1/.20-5)<1e-9
print('Displayed Python lock example: 4 threads x 1000 increments = 4000; Amdahl arithmetic passed. No performance benchmark.')
assert len(D.p.slides)==14
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Concurrent-and-Distributed-Computing.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
