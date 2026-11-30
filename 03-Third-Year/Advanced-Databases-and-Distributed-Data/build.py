"""Y3-03 quick reference; approved RC2 framework."""
import sys, sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-03 / ADVANCED DATA','CS KNOWLEDGE / YEAR 03')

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

flow('Transactions','A transaction is a unit of work','Group related operations so partial failure does not leave an invalid outcome.',
    [('BEGIN','Open transaction'),('Debit A','Update balance'),('Credit B','Update balance'),('COMMIT','Make changes durable')],
    [('Atomic outcome','Commit both updates or roll them back on failure.'),('Business rule','Validate funds and protect the invariant against concurrent changes.')],
    'Rollback undoes uncommitted database work, not arbitrary external side effects.')

pair('Transactions','ACID guarantees','ACID describes transaction properties, not every distributed-system guarantee.',
    ('Atomicity and consistency',[('Atomicity','All transaction changes succeed or none do.'),('Consistency','Preserve specified integrity constraints.'),('Responsibility','Applications must enforce business invariants.')]),
    ('Isolation and durability',[('Isolation','Controls effects of concurrent transactions.'),('Durability','Committed changes survive covered failures.'),('Scope','Guarantees depend on isolation and configuration.')]),
    'ACID consistency concerns invariants; replica consistency concerns observed data.')

pair('Concurrency','Recognise transaction anomalies','Interleaving transactions can expose intermediate or incompatible states.',
    ('Read anomalies',[('Dirty read','Read changes not yet committed.'),('Non-repeatable read','Reread a row and observe a committed change.'),('Phantom','Repeat a predicate; its matching row set changes.')]),
    ('Write anomalies',[('Lost update','One write overwrites another intended update.'),('Write skew','Separate writes jointly violate an invariant.'),('Mitigation','Use atomic updates, constraints or stronger isolation.')]),
    'Check the actual invariant and engine semantics, not just the isolation label.')

s=D.page('Concurrency','Isolation levels','The SQL standard names minimum guarantees; engines may provide stronger behaviour.')
xs=[M,5.0,7.53,10.06];ws=[4.17,2.35,2.35,2.35]
for x,w,t in zip(xs,ws,['ISOLATION LEVEL','DIRTY READ','NON-REPEATABLE','PHANTOM']):txt(s,x,2.24,w,.40,t,13,'blue',True)
rows=[('Read uncommitted','May occur','May occur','May occur'),('Read committed','Prevented','May occur','May occur'),('Repeatable read','Prevented','Prevented','May occur'),('Serializable','Prevented','Prevented','Prevented')]
for i,row in enumerate(rows):
    y=2.90+i*.74
    line(s,M,y-.12,W-M,y-.12)
    for j,(x,w,t) in enumerate(zip(xs,ws,row)):txt(s,x,y,w,.41,t,18,'ink' if j==0 else 'teal' if t=='Prevented' else 'amber',j==0)
txt(s,M,5.94,W-2*M,.25,'PostgreSQL repeatable read prevents phantoms; serialization failures may require retries.',15,'muted')
banner(s,'Decision','Serializable execution is equivalent to some serial order; retry aborted transactions.')

pair('Concurrency','Locks and MVCC','Concurrency mechanisms coordinate access to shared data.',
    ('Locks',[('Shared / exclusive','Coordinate readers and writers where applicable.'),('Deadlock','Transactions wait cyclically; one may be aborted.'),('Mitigation','Acquire locks consistently; keep transactions short.')]),
    ('MVCC',[('Versions','Readers see a snapshot of visible row versions.'),('Benefit','Reads and writes often interfere less.'),('Cost','Version cleanup and write conflicts still matter.')]),
    'MVCC does not eliminate all locks, conflicts or serialization failures.')

s=D.page('Access paths','Indexes trade writes for reads','A B-tree index can navigate ordered keys instead of scanning every row.')
box(s,5.20,2.26,2.90,1.13,'Root','Key ranges','ink')
for i,(x,t,d) in enumerate([(M+.55,'Leaf range A','10, 20, 30'),(5.20,'Leaf range B','40, 50, 60'),(9.75,'Leaf range C','70, 80, 90')]):
    line(s,6.65,3.39,x+1.45,4.00,'muted',True)
    box(s,x,4.00,2.90,1.13,t,d,'teal' if i==1 else 'blue')
txt(s,M,5.59,W-2*M,.36,'Useful for selective filters, ordered access and ranges; extra storage and write maintenance.',18)
banner(s,'Decision','Composite index key order matters; validate the actual query plan.')

s=D.page('Access paths','Read the query plan','An index is useful only when the optimiser selects a suitable access path.')
rect(s,M,2.28,6.25,3.72,'ink',None,1)
txt(s,M+.22,2.48,5.80,.28,'SQLITE / ILLUSTRATIVE SQL',13,'93C5FD',True)
code="""CREATE INDEX ix_order_customer
ON orders(customer_id);

EXPLAIN QUERY PLAN
SELECT id FROM orders
WHERE customer_id = 42;"""
txt(s,M+.22,2.94,5.80,2.40,code,17,'white',font=F['code'])
for i,(l,b) in enumerate([('Scan','Read rows sequentially; can be optimal for broad queries.'),('Search','Use a selective index to find matching rows.'),('Validate','Compare plans and real elapsed time on realistic data.')]):
    note(s,7.30,2.30+i*1.23,5.33,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Interview','EXPLAIN estimates or describes access; measured runtime is separate.')

pair('Data models','Choose a data model by access pattern','NoSQL is a family of models, not a single consistency or transaction policy.',
    ('Relational and document',[('Relational','Tables, joins and explicit constraints.'),('Document','Aggregate related fields into documents.'),('Trade-off','Embedding can duplicate shared data.')]),
    ('Key-value and graph',[('Key-value','Fetch a value by a known key.'),('Graph','Traverse relationships between entities.'),('Trade-off','Model for access, integrity and query flexibility.')]),
    'NoSQL systems can support transactions; capabilities vary by engine.')

s=D.page('Distribution','Replication copies data','Replicas can improve read capacity and resilience but need a consistency policy.')
box(s,.85,3.18,2.60,1.18,'Client','Write request','ink')
box(s,4.25,3.18,2.85,1.18,'Leader','Accept writes','blue')
line(s,3.45,3.77,4.25,3.77,'muted',True)
for x,y,t in [(9.52,2.40,'Replica A'),(9.52,4.14,'Replica B')]:
    line(s,7.10,3.77,x,y+.59,'muted',True);box(s,x,y,2.85,1.18,t,'Apply changes','teal')
txt(s,7.35,3.55,1.80,.27,'replicate',14,'muted',False,'center')
txt(s,M,5.65,W-2*M,.40,'Synchronous replication can add latency; asynchronous replication may lag or lose recent writes.',17)
banner(s,'Interview','Replicas are not backups; deletion or corruption can propagate.')

s=D.page('Distribution','Partitioning divides data','Sharding places subsets on different nodes; replication copies those subsets.')
box(s,.85,3.15,3.00,1.25,'Router','Choose partition','ink')
for i,(y,t,d) in enumerate([(2.22,'Shard A','Keys 0–99'),(3.56,'Shard B','Keys 100–199'),(4.90,'Shard C','Keys 200–299')]):
    line(s,3.85,3.775,7.10,y+.55,'muted',True);box(s,7.10,y,4.75,1.10,t,d,'blue' if i!=1 else 'teal')
txt(s,M,5.47,5.45,.60,'Range partitioning shown. Hash keys can distribute load but complicate range scans.',17)
banner(s,'Decision','Choose a partition key that avoids hotspots and unnecessary cross-shard queries.')

pair('Distribution','Consistency models','Define what reads may observe when data is copied across nodes.',
    ('Stronger guarantees',[('Linearizability','Operations appear atomic in real-time order.'),('Read your writes','A session observes its own completed writes.'),('Cost','Coordination may add latency or reduce availability.')]),
    ('Weaker guarantees',[('Eventual consistency','Replicas converge if updates stop and delivery succeeds.'),('Risk','Reads can be stale; conflicts need resolution.'),('Choice','Match guarantees to the business invariant.')]),
    'Transaction isolation and replica consistency answer different questions.')

pair('Distribution','CAP during network partitions','When communication is partitioned, a distributed service faces a trade-off.',
    ('Consistency first',[('C','Linearizable reads and writes.'),('During partition','Some operations may reject or wait.'),('Example','Protect a single authoritative balance.')]),
    ('Availability first',[('A','Every request to a live node gets a non-error reply.'),('During partition','Some responses may use divergent state.'),('Example','Accept local updates and reconcile later.')]),
    'CAP is not a permanent pick-two menu; the trade-off applies during partitions.')

flow('Distribution','Coordinate work across services','A saga uses local transactions and compensating actions instead of one global rollback.',
    [('Reserve','Local transaction'),('Charge','Local transaction'),('Confirm','Local transaction')],
    [('Failure handling','If charge fails, release the reservation with a compensating action.'),('Limits','Intermediate states are visible; compensation can fail and require retry.')],
    'Two-phase commit coordinates an atomic decision but can block on failures.')

pair('Decision reference','Design from invariants and workload','Choose the simplest database architecture that meets measurable requirements.',
    ('Start with correctness',[('Invariant','Identify constraints and atomic operations.'),('Concurrency','Pick isolation and retry policy.'),('Access','Index measured queries; inspect plans.')]),
    ('Scale when justified',[('Read capacity','Replicate with explicit staleness policy.'),('Write capacity','Partition using a suitable key.'),('Recovery','Test backups, failover and recovery targets.')]),
    'Do not trade away correctness until the business accepts the exact failure semantics.')

# Execute a representative version of the displayed SQLite query.
con=sqlite3.connect(':memory:')
con.execute('CREATE TABLE orders(id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL)')
con.executemany('INSERT INTO orders VALUES (?,?)',[(i,i%100) for i in range(1,1001)])
con.execute('CREATE INDEX ix_order_customer ON orders(customer_id)')
plan=con.execute('EXPLAIN QUERY PLAN SELECT id FROM orders WHERE customer_id = 42').fetchall()
assert any('ix_order_customer' in str(r) for r in plan),plan
assert len(con.execute('SELECT id FROM orders WHERE customer_id = 42').fetchall())==10
# Rollback preserves balances after interrupted transfer.
con.execute('CREATE TABLE account(id INTEGER PRIMARY KEY, balance INTEGER)')
con.executemany('INSERT INTO account VALUES (?,?)',[(1,100),(2,100)])
con.commit()
con.execute('BEGIN')
con.execute('UPDATE account SET balance=balance-30 WHERE id=1')
con.rollback()
assert con.execute('SELECT balance FROM account ORDER BY id').fetchall()==[(100,),(100,)]
print('SQLite index query plan and rollback assertions passed; no performance claim.')
assert len(D.p.slides)==14
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Advanced-Databases-and-Distributed-Data.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
