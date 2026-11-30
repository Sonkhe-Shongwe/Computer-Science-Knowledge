"""Y3-08 quick reference; approved RC2 framework."""
import sys, sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-08 / ANALYTICS & BI','CS KNOWLEDGE / YEAR 03')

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

flow('Foundations','Start with a business decision','Business intelligence turns reliable data into information that supports action.',
    [('Question','Decision and owner'),('Data','Acquire and clean'),('Model','Grain and measures'),('Insight','Interpret and act')],
    [('Stakeholder','Agree the decision, definitions and reporting period.'),('Validation','Reconcile totals and document uncertainty before publishing.')],
    'A dashboard is useful only if the audience can make a better decision.')

pair('Data preparation','Clean data without hiding problems','Make transformations reproducible and retain evidence of data quality.',
    ('Inspect',[('Types','Check numbers, dates and text formats.'),('Completeness','Identify missing fields and records.'),('Uniqueness','Test keys against the expected grain.')]),
    ('Transform',[('Standardise','Align units, labels and date conventions.'),('Handle missingness','Choose a rule based on business meaning.'),('Validate','Compare row counts, totals and rejected rows.')]),
    'Missing data is not automatically zero; duplicates are not always errors.')

pair('Measurement','Define a useful KPI','A key performance indicator measures progress towards a stated objective.',
    ('Define the metric',[('Objective','Improve completed order value.'),('Formula','Net sales / distinct completed orders.'),('Context','Currency, time window and filters.')]),
    ('Make it actionable',[('Target','Agree an appropriate comparison value.'),('Ownership','Assign responsibility for investigation.'),('Caution','Specify exclusions and zero denominators.')]),
    'A metric becomes a KPI when linked to an objective and a decision.')

s=D.page('Modelling','Grain determines what a row means','Define the fact table grain before joining, aggregating or calculating measures.')
xs=[M,3.52,6.40,9.22];ws=[2.60,2.60,2.60,3.00]
for x,w,t in zip(xs,ws,['ORDER ID','LINE ID','PRODUCT','NET SALES']):txt(s,x,2.26,w,.32,t,14,'blue',True)
rows=[('101','1','A','R120'),('101','2','B','R80'),('102','1','A','R100')]
for i,row in enumerate(rows):
    y=2.91+i*.72;line(s,M,y-.12,W-M,y-.12)
    for j,(x,w,t) in enumerate(zip(xs,ws,row)):txt(s,x,y,w,.42,t,20,'ink',j==0)
txt(s,M,5.30,W-2*M,.38,'3 order lines | 2 distinct orders | R300 net sales | R150 average order value',20,'teal',True)
banner(s,'Decision','Counting fact rows as orders would overcount orders at line-item grain.')

s=D.page('Modelling','A star schema supports analysis','Dimensions describe entities; facts record events or measurements at a declared grain.')
box(s,4.91,3.06,3.52,1.40,'Fact Sales','Order line grain','ink')
for x,y,t,d in [(M,2.28,'Dim Date','DateKey (PK)'),(M,4.15,'Dim Product','ProductKey (PK)'),(9.17,2.28,'Dim Customer','CustomerKey (PK)'),(9.17,4.15,'Dim Store','StoreKey (PK)')]:
    box(s,x,y,3.52,1.14,t,d,'blue')
    left=x<M+1
    line(s,x+3.52 if left else x,y+.57,4.91 if left else 8.43,3.76,'muted',True)
txt(s,M,5.65,W-2*M,.33,'Typical one-to-many relationships: unique dimension keys filter matching fact rows.',17,'muted')
banner(s,'Interview','Keep dimension keys unique; avoid accidental many-to-many joins and double counting.')

s=D.page('Measurement','Calculate at the correct grain','Aggregate the additive value and count unique order identifiers.')
rect(s,M,2.25,6.30,3.72,'ink',None,1)
txt(s,M+.22,2.44,5.86,.26,'SQL / SQLITE',13,'93C5FD',True)
query="""SELECT SUM(net_sales) AS sales,
       COUNT(DISTINCT order_id) AS orders,
       1.0 * SUM(net_sales) /
       NULLIF(COUNT(DISTINCT order_id),0)
       AS avg_order_value
FROM sales;"""
txt(s,M+.22,2.95,5.86,2.60,query,15,'white',font=F['code'])
for i,(l,b) in enumerate([('Sales','R300 across three lines.'),('Orders','Two distinct order IDs.'),('Average order value','R150; undefined for zero orders.')]):
    note(s,7.43,2.34+i*1.22,5.17,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Decision','Ratios generally need recalculation at each filter context, not summation.')

pair('Analysis','Descriptive versus diagnostic analytics','Distinguish what happened from evidence about why it happened.',
    ('Descriptive',[('Question','What happened and when?'),('Methods','Totals, rates, distributions and trends.'),('Example','Revenue declined 10% versus last month.')]),
    ('Diagnostic',[('Question','Which factors may explain the change?'),('Methods','Segment, drill down and test hypotheses.'),('Caution','Association alone does not establish causation.')]),
    'Check data quality and alternative explanations before recommending action.')

s=D.page('Visualisation','Encode values for comparison','Choose a visual encoding that matches the analytical question.')
txt(s,M,2.23,W-2*M,.32,'ILLUSTRATIVE SALES BY PRODUCT / ZAR',14,'blue',True)
for i,(label,v) in enumerate([('Product A',220),('Product B',80)]):
    y=2.92+i*.93
    txt(s,M,y,3.10,.40,label,20,'ink',True)
    rect(s,4.06,y+.04,6.30*v/220,.34,'blue' if i==0 else 'teal')
    txt(s,10.83,y,1.65,.39,'R'+str(v),19,'ink',True,'right')
txt(s,M,5.48,W-2*M,.40,'Length on a common zero baseline supports accurate magnitude comparison.',18)
banner(s,'Decision','Use position and length for precise comparison; colour can distinguish groups.')

pair('Visualisation','Choose charts by the question','The chart should expose the pattern without distorting the underlying values.',
    ('Comparison and trend',[('Bar chart','Compare categories on a shared baseline.'),('Line chart','Show change across ordered time points.'),('Scatter plot','Explore association between two variables.')]),
    ('Distribution and detail',[('Histogram','Show frequency across numeric bins.'),('Table','Provide exact values and detailed lookup.'),('Caution','Avoid misleading scales and unnecessary 3D.')]),
    'Label units and time windows; use accessible contrast and clear legends.')

s=D.page('Graphics','Coordinate systems map positions','A viewport transforms data or world coordinates into screen coordinates.')
for x,title in [(M,'Data space'),(7.05,'Screen space')]:
    txt(s,x,2.22,5.30,.40,title,23,'blue',True)
for x in [M+.48,7.53]:
    rect(s,x,2.95,4.50,2.46,'white','line',1)
# Axes are intentionally labelled; screen origin is top left.
line(s,1.43,5.08,5.23,5.08,'muted',True);line(s,1.43,5.08,1.43,3.25,'muted',True)
txt(s,5.22,4.80,.30,.28,'x',15,'muted');txt(s,1.53,3.19,.30,.28,'y',15,'muted')
rect(s,3.30,3.86,.16,.16,'teal')
txt(s,2.38,3.36,2.65,.32,'(2, 3)',17,'teal',True,'center')
line(s,7.81,3.22,11.61,3.22,'muted',True);line(s,7.81,3.22,7.81,5.12,'muted',True)
txt(s,11.59,3.33,.32,.27,'x',15,'muted');txt(s,7.94,4.95,.30,.28,'y',15,'muted')
rect(s,9.70,4.01,.16,.16,'teal')
txt(s,9.13,4.28,2.35,.34,'(100, 50)',17,'teal',True,'center')
line(s,5.80,4.12,6.86,4.12,'muted',True)
txt(s,M,5.68,W-2*M,.32,'Illustrative mapping: screen x = 50x; screen y = 200 - 50y (pixels).',17)
banner(s,'Interview','Many screen coordinate systems increase y downwards; verify the convention.')

s=D.page('Graphics','Raster versus vector graphics','Raster stores samples on a pixel grid; vector stores geometric descriptions.')
txt(s,M,2.19,5.65,.41,'Raster / pixels',24,'blue',True)
txt(s,6.85,2.19,5.65,.41,'Vector / geometry',24,'teal',True)
for r in range(6):
    for c in range(6):
        filled=(r-c)**2<=1
        rect(s,2.02+c*.36,2.88+r*.36,.36,.36,'blue' if filled else 'white','line',.4)
line(s,8.13,2.88,11.00,5.04,'teal')
txt(s,M,5.30,5.65,.34,'Resolution-dependent sampling',17,'muted',False,'center')
txt(s,6.85,5.30,5.65,.34,'Geometric line between endpoints',17,'muted',False,'center')
banner(s,'Decision','Use raster for photographs, vector for scalable diagrams; both may render to pixels.')

flow('Graphics','Basic rendering pipeline','Rendering converts scene or chart descriptions into visible output.',
    [('Geometry','Shapes and data'),('Transform','Map coordinates'),('Rasterise','Sample coverage'),('Display','Composite pixels')],
    [('Quality','Resolution, sampling and antialiasing affect clarity.'),('Performance','Reduce unnecessary geometry, redraws and expensive effects.')],
    'Rendering and interaction are distinct; a visual can be rendered without being interactive.')

flow('Interactive BI','Filters change the analytical context','User interaction changes which records contribute to an aggregate.',
    [('User','Select Product A'),('Filter','Matching fact rows'),('Measure','Recalculate totals'),('Visual','Refresh result')],
    [('Example','Product A contributes R220 across two orders.'),('Caution','Cross-filtering must follow deliberate relationship rules.')],
    'Distinguish filter, highlight and drill-down behaviour; totals must remain meaningful.')

pair('Interpretation','From findings to recommendations','Translate a validated observation into an action that can be evaluated.',
    ('Evidence',[('Compare','Use a relevant target or baseline.'),('Investigate','Segment results and inspect exceptions.'),('Uncertainty','State missing data and assumptions.')]),
    ('Action',[('Recommend','Propose a specific decision and owner.'),('Monitor','Define how success will be measured.'),('Reassess','Check outcomes against the original objective.')]),
    'A visually persuasive report is not a substitute for validated evidence.')

pair('Decision reference','Validate the report before delivery','Use an explicit checklist to avoid reporting the wrong answer with confidence.',
    ('Model and measures',[('Grain','Confirm row meaning and key uniqueness.'),('Reconcile','Match control totals and sample records.'),('Test','Check filters, empty sets and date boundaries.')]),
    ('Communication',[('Context','Show definitions, units and refresh time.'),('Accessibility','Readable labels and meaningful contrast.'),('Privacy','Restrict access to necessary information.')]),
    'Document limitations and provide a clear route from evidence to decision.')

# Validate the exact displayed SQL and the examples; all figures are synthetic.
conn=sqlite3.connect(':memory:')
conn.execute('CREATE TABLE sales(order_id INTEGER,line_id INTEGER,product TEXT,net_sales INTEGER)')
conn.executemany('INSERT INTO sales VALUES (?,?,?,?)',[(101,1,'A',120),(101,2,'B',80),(102,1,'A',100)])
assert conn.execute(query).fetchone()==(300,2,150.0)
assert conn.execute("SELECT SUM(net_sales),COUNT(DISTINCT order_id) FROM sales WHERE product='A'").fetchone()==(220,2)
assert conn.execute(query.replace('FROM sales;','FROM sales WHERE 0;')).fetchone()==(None,0,None)
assert (50*2,200-50*3)==(100,50)
print('Displayed SQLite aggregate, filtered totals, empty-set semantics and coordinate transform: four assertions passed.')
assert len(D.p.slides)==15
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Data-Analytics-and-Business-Intelligence.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
