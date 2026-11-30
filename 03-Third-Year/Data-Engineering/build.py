"""Y3-09 quick reference; approved RC2 framework."""
import sys, sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-09 / DATA ENGINEERING','CS KNOWLEDGE / YEAR 03')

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

flow('Foundations','Engineering reliable data flows','A pipeline moves and transforms data into dependable, usable datasets.',
    [('Sources','Apps, files, APIs'),('Ingest','Capture changes'),('Process','Validate + transform'),('Serve','Publish datasets')],
    [('Consumers','Agree freshness, grain, schema and intended use.'),('Reliability','Track failures, rejected records and data completeness.')],
    'Design around the downstream data contract, not only the extraction mechanism.')

s=D.page('Processing','ETL versus ELT','The difference is where and when transformations run relative to loading.')
for y,label,steps in [(2.30,'ETL',['Extract','Transform','Load target']),(4.03,'ELT',['Extract','Load target','Transform'])]:
    txt(s,M,y,1.10,.42,label,23,'blue',True)
    for i,t in enumerate(steps):
        x=2.10+i*3.52
        box(s,x,y,3.10,1.15,t,['Source data','Processing stage','Result'][i],'ink' if i==0 else 'blue' if i==1 else 'teal')
        if i<2:line(s,x+3.10,y+.575,x+3.52,y+.575,'muted',True)
txt(s,M,5.62,W-2*M,.36,'ELT uses target-platform compute; ETL transforms before loading the target.',17)
banner(s,'Decision','Choose by data sensitivity, target capabilities, latency and operational cost.')

pair('Storage','Warehouses, lakes and lakehouses','Choose storage architecture according to workload, governance and access patterns.',
    ('Warehouse',[('Purpose','Curated analytical tables and SQL access.'),('Strength','Consistent models and analytical workloads.'),('Trade-off','Upfront modelling and managed compute.')]),
    ('Lake and lakehouse',[('Lake','Files or objects in varied formats.'),('Lakehouse','Adds table management to lake storage.'),('Trade-off','Metadata, quality and file layout need care.')]),
    'A lake is not automatically a warehouse; architecture and table guarantees matter.')

pair('Ingestion','Batch and streaming','Choose processing cadence using freshness and recovery requirements.',
    ('Batch',[('Input','Bounded sets of records or files.'),('Schedule','Run periodically or on arrival.'),('Recovery','Reprocess a known batch safely.')]),
    ('Streaming',[('Input','Potentially unbounded event sequence.'),('Time','Event time may differ from arrival time.'),('Recovery','Use offsets, state and replay policies.')]),
    'Streaming is not necessarily faster for every workload; measure end-to-end freshness.')

flow('Ingestion','Full and incremental loads','Avoid unnecessary reloads while preserving completeness.',
    [('Initial load','Snapshot'),('Capture','New or changed rows'),('Merge','Apply by stable key'),('Checkpoint','Record progress')],
    [('Change tracking','Use CDC, versioned records or a reliable watermark.'),('Edge cases','Handle deletes, ties, late data and replay explicitly.')],
    'Advance the checkpoint only after durable output; retries must not lose records.')

s=D.page('Processing','Make incremental loads idempotent','An upsert can safely replay the same event when key and version rules hold.')
rect(s,M,2.25,6.30,3.73,'ink',None,1)
txt(s,M+.22,2.44,5.86,.26,'SQLITE / VERSIONED UPSERT',13,'93C5FD',True)
query="""INSERT INTO target(id, version, value)
VALUES (?, ?, ?)
ON CONFLICT(id) DO UPDATE SET
  version = excluded.version,
  value = excluded.value
WHERE excluded.version > target.version;"""
txt(s,M+.22,2.94,5.86,2.54,query,15,'white',font=F['code'])
for i,(l,b) in enumerate([('Key','One target row per source ID.'),('Version','Only a newer version changes the row.'),('Replay','Older or repeated versions do not overwrite.')]):
    note(s,7.43,2.34+i*1.22,5.17,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Decision','Assume versions uniquely identify immutable updates; handle deletes separately.')

pair('Data quality','Make quality measurable','Check data against explicit rules before exposing it to consumers.',
    ('Record checks',[('Completeness','Required fields are populated.'),('Validity','Values match types, ranges and rules.'),('Uniqueness','Keys match the declared grain.')]),
    ('Dataset checks',[('Consistency','Related values and totals reconcile.'),('Freshness','Data arrives within agreed delay.'),('Accuracy','Compare against trusted evidence.')]),
    'Define thresholds and failure policies; quarantine invalid data rather than silently dropping it.')

s=D.page('Orchestration','Dependencies determine execution','An orchestrator schedules tasks and tracks dependencies, failures and retries.')
box(s,M,3.22,2.65,1.16,'Ingest','Raw snapshot','ink')
box(s,4.08,2.38,3.20,1.16,'Clean','Validate records','blue')
box(s,4.08,4.06,3.20,1.16,'Audit','Check row counts','blue')
box(s,9.62,3.22,3.05,1.16,'Publish','Both checks pass','teal')
for y in [2.96,4.64]:
    line(s,M+2.65,3.80,4.08,y,'muted',True)
    line(s,7.28,y,9.62,3.80,'muted',True)
txt(s,M,5.66,W-2*M,.35,'Directed acyclic graph (DAG): independent tasks may run concurrently.',17,'muted')
banner(s,'Decision','A successful task is not proof of a correct dataset; enforce data quality gates.')

pair('Reliability','Design for recovery and replay','Treat each stage as a recoverable operation with known input and output.',
    ('Prevent loss',[('Checkpoint','Persist progress after durable writes.'),('Retry','Use bounded retry for transient faults.'),('Quarantine','Retain rejected data with reasons.')]),
    ('Recover safely',[('Replay','Reuse source IDs and deduplication rules.'),('Backfill','Process historical intervals explicitly.'),('Verify','Reconcile output totals after recovery.')]),
    'A retry-safe pipeline needs idempotent effects or an equivalent transactional guarantee.')

flow('Governance','Trace data lineage','Lineage records where data came from and how it was transformed.',
    [('Source','Orders table'),('Raw','Extract snapshot'),('Curated','Clean + join'),('Report','Revenue KPI')],
    [('Impact analysis','Identify downstream datasets affected by schema changes.'),('Evidence','Record run IDs, versions, inputs and transformation metadata.')],
    'Lineage explains dependencies; it does not by itself prove data correctness.')

pair('Governance','Govern data across its lifecycle','Governance assigns accountability and rules for trustworthy data use.',
    ('Accountability',[('Owner','Accountable for dataset purpose and policy.'),('Steward','Maintains definitions and quality rules.'),('Catalog','Discover datasets, schemas and owners.')]),
    ('Controls',[('Access','Apply least privilege and audit access.'),('Retention','Keep and delete data under policy.'),('Contract','Agree schema, meaning and change procedure.')]),
    'A technical catalog is useful only when metadata is maintained and responsibility is clear.')

pair('Decision reference','Operate a dependable pipeline','Review correctness, freshness and cost as connected engineering goals.',
    ('Before publishing',[('Contract','Check schema, grain and quality gates.'),('Recovery','Verify retry and backfill behaviour.'),('Security','Protect credentials and personal data.')]),
    ('During operation',[('Monitor','Track lag, errors and rejected records.'),('Reconcile','Compare source and target control totals.'),('Improve','Review incidents and resource usage.')]),
    'A green pipeline run is insufficient if the data is stale, incomplete or incorrect.')

# Execute the displayed SQL and test newer, repeated and older versions.
conn=sqlite3.connect(':memory:')
conn.execute('CREATE TABLE target(id INTEGER PRIMARY KEY, version INTEGER NOT NULL, value TEXT NOT NULL)')
conn.execute(query,(1,1,'old'))
conn.execute(query,(1,2,'new'))
conn.execute(query,(1,2,'new'))
conn.execute(query,(1,1,'old'))
assert conn.execute('SELECT * FROM target').fetchall()==[(1,2,'new')]
conn.execute(query,(2,1,'other'))
assert conn.execute('SELECT COUNT(*) FROM target').fetchone()==(2,)
print('Displayed SQLite upsert: replay, older version and new key assertions passed. No distributed delivery guarantee.')
assert len(D.p.slides)==12
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Data-Engineering.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
