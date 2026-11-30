"""Y3-05 quick reference; approved RC2 framework."""
import sys, unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-05 / QUALITY','CS KNOWLEDGE / YEAR 03')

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

pair('Foundations','Quality is more than passing tests','Quality combines conformance to requirements and fitness for intended use.',
    ('Verification',[('Question','Are we building the product correctly?'),('Evidence','Reviews, static analysis and executed tests.'),('Limit','A correct implementation can miss user needs.')]),
    ('Validation',[('Question','Are we building the right product?'),('Evidence','User acceptance and realistic workflows.'),('Limit','Acceptance does not prove defect-free code.')]),
    'Define measurable acceptance criteria and test the risks that matter most.')

s=D.page('Test levels','Choose the right test scope','Use fast feedback for local behaviour and targeted tests for system boundaries.')
for x,y,w,t,d,a in [(4.36,2.23,4.60,'Acceptance / system','User workflows and requirements','teal'),(3.12,3.42,7.08,'Integration','Interfaces, database, component collaboration','blue'),(1.88,4.61,9.56,'Unit','Small units of behaviour; isolated where useful','ink')]:
    box(s,x,y,w,1.00,t,d,a)
banner(s,'Decision','The test pyramid is a heuristic, not a mandatory numerical ratio.')

pair('Test strategy','Regression and smoke testing','Test purpose is separate from the level or implementation of the test.',
    ('Regression',[('Purpose','Detect unintended changes to existing behaviour.'),('Scope','Any level: unit, integration or end-to-end.'),('Selection','Prioritise affected paths and critical invariants.')]),
    ('Smoke and acceptance',[('Smoke','Check essential functionality after a build.'),('Acceptance','Evaluate agreed business acceptance criteria.'),('Limit','Passing smoke tests does not establish readiness.')]),
    'Add a regression test that reproduces a confirmed defect before fixing it.')

s=D.page('Test design','Equivalence classes and boundaries','Partition inputs by expected behaviour, then test transitions between classes.')
txt(s,M,2.24,W-2*M,.36,'Example rule: accepted integer quantity is 1 to 100 inclusive.',20,'ink',True)
for i,(t,d,a) in enumerate([('Invalid','0 and below','amber'),('Valid','1 to 100','teal'),('Invalid','101 and above','amber')]):
    x=M+i*4.12
    box(s,x,2.97,3.78,1.10,t,d,a)
for i,(n,label) in enumerate([('0','Reject'),('1','Accept'),('2','Accept'),('99','Accept'),('100','Accept'),('101','Reject')]):
    x=M+i*2.04
    txt(s,x,4.51,1.82,.53,n,28,'ink',True,'center')
    txt(s,x,5.10,1.82,.32,label,16,'amber' if label=='Reject' else 'teal',True,'center')
banner(s,'Decision','Include invalid partitions, exact limits and values immediately beside the limits.')

s=D.page('Test design','Arrange, act, assert','Make each automated test show the initial state, action and observable result.')
rect(s,M,2.25,6.30,3.74,'ink',None,1)
txt(s,M+.22,2.44,5.86,.26,'PYTHON / UNITTEST',13,'93C5FD',True)
code="""def valid_qty(q):
    return 1 <= q <= 100

class QuantityTest(unittest.TestCase):
    def test_lower_boundary(self):
        q = 1
        result = valid_qty(q)
        self.assertTrue(result)"""
txt(s,M+.22,2.90,5.86,2.79,code,16,'white',font=F['code'])
for i,(l,b) in enumerate([('Arrange','Set a boundary input of 1.'),('Act','Evaluate the quantity rule.'),('Assert','Check the observable result, not internals.')]):
    note(s,7.43,2.34+i*1.22,5.17,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Interview','Tests should be deterministic, readable and independent where practical.')

pair('Test design','Test doubles and their roles','Replace dependencies selectively to control cost, failure and nondeterminism.',
    ('State and responses',[('Dummy','Fills a required parameter; not used.'),('Stub','Returns controlled responses.'),('Fake','Working simplified implementation, e.g. memory store.')]),
    ('Interactions',[('Spy','Records calls for later inspection.'),('Mock','Verifies expected interactions.'),('Risk','Too much mocking can hide integration defects.')]),
    'Terminology varies by framework; choose doubles by behaviour rather than class name.')

s=D.page('Coverage','Coverage identifies untested paths','Statement and branch coverage measure different aspects of executed code.')
rect(s,M,2.32,5.36,3.52,'ink',None,1)
txt(s,M+.22,2.52,4.92,.28,'PYTHON / ILLUSTRATIVE',13,'93C5FD',True)
txt(s,M+.22,3.00,4.92,2.30,'def fee(is_member):\n    if is_member:\n        return 0\n    return 10',21,'white',font=F['code'])
box(s,7.00,2.48,5.35,1.17,'Test: member','True branch; return 0','teal')
box(s,7.00,4.02,5.35,1.17,'Missing: non-member','False branch; return 10','amber')
banner(s,'Decision','Even 100% branch coverage does not prove correct assertions or exhaustive behaviour.')

flow('Automation','Build a reliable regression pipeline','Use repeatable automated checks to catch defects before release.',
    [('Commit','Version code'),('Fast checks','Lint + unit tests'),('Integration','Test real boundaries'),('Release gate','Review evidence')],
    [('Reproducibility','Pin dependencies and control clocks, fixtures and environment.'),('Failure policy','Investigate flaky tests; do not silently ignore failures.')],
    'CI provides feedback; passing a pipeline is not the same as production acceptance.')

flow('Debugging','Debug from evidence','Narrow the failure to a reproducible cause before changing the implementation.',
    [('Reproduce','Minimal failing case'),('Observe','Logs and debugger'),('Hypothesise','Test likely cause'),('Fix + verify','Regression test')],
    [('Techniques','Breakpoints, stack traces, watch values and binary search.'),('Discipline','Separate observations from guesses; validate the fix against the symptom.')],
    'A workaround suppresses a symptom; a verified fix addresses the cause.')

s=D.page('Performance','Profile before optimising','Use measured evidence to find resource hotspots under a defined workload.')
txt(s,M,2.24,W-2*M,.30,'ILLUSTRATIVE CPU SAMPLE SHARE / NOT MEASURED RESULTS',13,'blue',True)
for i,(label,v) in enumerate([('Parse input',15),('Transform rows',55),('Write output',20),('Other work',10)]):
    y=2.88+i*.64
    txt(s,M,y,3.70,.32,label,18,'ink',True)
    rect(s,4.63,y+.02,6.38*v/60,.30,'blue' if i==1 else 'teal')
    txt(s,11.49,y,1.07,.32,str(v)+'%',16,'ink',True,'right')
txt(s,M,5.64,W-2*M,.38,'CPU profiles identify hot execution paths; memory and I/O require suitable measurements.',17)
banner(s,'Decision','Benchmark representative loads before and after a change; check correctness too.')

pair('Observability','Logs, metrics and traces','Observability helps infer internal behaviour from external signals.',
    ('Signals',[('Logs','Discrete events with structured context.'),('Metrics','Aggregated numerical time series.'),('Traces','Related spans across a request path.')]),
    ('Use in production',[('Correlate','Propagate trace IDs across boundaries.'),('Detect','Alert on symptoms and service objectives.'),('Protect','Avoid secrets and unnecessary personal data.')]),
    'Monitoring detects known symptoms; telemetry supports investigation of unfamiliar failures.')

pair('Decision reference','Build quality into delivery','Select checks by risk, then use production feedback to improve test coverage.',
    ('Before release',[('Correctness','Boundary cases and business invariants.'),('Interfaces','Real dependency and contract checks.'),('Quality attributes','Performance, reliability and security tests.')]),
    ('After release',[('Observe','Track service health and user impact.'),('Respond','Diagnose, fix and validate regressions.'),('Improve','Review defect patterns and test gaps.')]),
    'Quality is a shared engineering responsibility, not a final testing phase.')

# Execute the displayed unittest example and representative boundary checks.
ns={'unittest':unittest}
exec(code,ns)
suite=unittest.defaultTestLoader.loadTestsFromTestCase(ns['QuantityTest'])
result=unittest.TextTestRunner(verbosity=2).run(suite)
assert result.wasSuccessful() and result.testsRun==1
for q,expected in [(0,False),(1,True),(2,True),(99,True),(100,True),(101,False)]:
    assert ns['valid_qty'](q)==expected,(q,expected)
print('Displayed unittest: 1 passed; six boundary assertions passed. Integer inputs assumed.')
assert len(D.p.slides)==12
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Testing-and-Software-Quality.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
