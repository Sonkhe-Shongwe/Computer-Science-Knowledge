"""Y2-05 SQL and Querying; RC2 engineering reference."""
import sys,sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-05 / SQL AND QUERYING","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def side(s,notes):
    for i,(a,b) in enumerate(notes):
        y=2.30+i*1.22
        txt(s,7.30,y,5.37,.25,a.upper(),13,"amber" if i==2 else "blue",True)
        txt(s,7.30,y+.33,5.37,.83,b,18)
def code(s,body,label="SQL",size=16):
    rect(s,M,2.25,6.24,3.70,"ink",None,1)
    txt(s,M+.23,2.44,5.78,.28,label,13,"93C5FD",True)
    txt(s,M+.23,2.90,5.78,2.85,body,size,"white",font=F["code"])
def example(title,subtitle,sql,notes,principle,label="SQL",size=16):
    s=page("Code and implementation",title,subtitle)
    code(s,sql,label,size);side(s,notes);cue(s,principle)
def table(title,subtitle,headers,rows,principle,xs=(.65,3.65,8.30),ws=(2.85,4.50,4.37),step=.80,size=17):
    s=page("Technical comparison",title,subtitle)
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
    cue(s,principle)
q_select="""SELECT id, total
FROM Orders
WHERE total >= 100
ORDER BY total DESC, id;"""
q_join="""SELECT c.name, o.id
FROM Customer AS c
LEFT JOIN Orders AS o
  ON c.id = o.customer_id
ORDER BY c.id, o.id;"""
q_group="""SELECT customer_id,
       SUM(total) AS revenue
FROM Orders
GROUP BY customer_id
HAVING SUM(total) >= 150
ORDER BY customer_id;"""
q_sub="""SELECT id, total
FROM Orders
WHERE total > (
    SELECT AVG(total)
    FROM Orders
)
ORDER BY id;"""
q_cte="""WITH Revenue AS (
    SELECT customer_id,
           SUM(total) AS amount
    FROM Orders
    GROUP BY customer_id
)
SELECT * FROM Revenue
WHERE amount >= 150
ORDER BY customer_id;"""
q_window="""SELECT id, customer_id, total,
    ROW_NUMBER() OVER (
      PARTITION BY customer_id
      ORDER BY total DESC, id
    ) AS rn
FROM Orders
ORDER BY customer_id, rn;"""
q_null="""SELECT c.id, COUNT(o.id) AS n
FROM Customer AS c
LEFT JOIN Orders AS o
  ON c.id = o.customer_id
GROUP BY c.id
ORDER BY c.id;"""
q_set="""SELECT customer_id FROM Orders
WHERE total >= 100
UNION
SELECT id FROM Customer
WHERE name = 'Cy'
ORDER BY 1;"""
q_view="""CREATE VIEW CustomerRevenue AS
SELECT customer_id,
       SUM(total) AS revenue
FROM Orders
GROUP BY customer_id;"""
q_param='SELECT id, total FROM Orders WHERE customer_id = ? ORDER BY id'
example("Filter and project rows","SELECT returns columns; WHERE filters individual input rows.",q_select,
[("Projection","Return only columns required by the consumer."),("Predicate","Keep rows for which the condition is TRUE."),("Ordering","ORDER BY defines result order; ties need a stable tie-breaker.")],
"Start with the required result grain and make the output order explicit.")
example("CRUD: change data deliberately","Create, read, update and delete rows; constrain each write.",
"""INSERT INTO Orders
  VALUES (104, 2, 80);
UPDATE Orders SET total = 90
WHERE id = 104;
SELECT * FROM Orders
WHERE id = 104;
DELETE FROM Orders
WHERE id = 104;""",
[("Insert","Add a row that satisfies the schema constraints."),("Update / delete","WHERE limits affected rows; omission can affect all rows."),("Safety","Preview the predicate; use a transaction and verify row counts.")],
"CRUD creation means INSERT; CREATE TABLE defines schema objects.")
table("Logical query processing","Reason about the logical result before considering the physical execution plan.",
["STAGE","PURPOSE","COMMON PITFALL"],[
("FROM / ON / JOIN","Construct the input row set","Unexpected row multiplication"),
("WHERE","Filter rows before grouping","Filtering NULL-extended rows"),
("GROUP BY / HAVING","Group rows; filter groups","Mixing detail and aggregate grain"),
("SELECT / DISTINCT","Project columns; remove duplicates","Hiding a faulty join"),
("ORDER BY / LIMIT","Order and restrict returned rows","Unstable ties")],
"Optimisers may reorder physical operations while preserving query semantics.",step=.62)
example("Joins preserve or multiply rows","A left join retains every left-side row, even without a match.",q_join,
[("Inner join","Returns matching pairs only."),("Left join","Unmatched right-side columns become NULL."),("Grain","A customer with two orders yields two result rows.")],
"Check key uniqueness and join cardinality before aggregating.")
example("Group and aggregate","GROUP BY defines result grain; HAVING filters aggregated groups.",q_group,
[("Grouping","One result row per distinct customer_id."),("Aggregate","SUM ignores NULL inputs; an empty sum is NULL."),("Filter","WHERE acts before grouping; HAVING acts on groups.")],
"Validate aggregate totals against the ungrouped facts.")
example("Subqueries: express dependencies","A nested query can supply a scalar, a set or a relation.",q_sub,
[("Scalar","The average is a single value for the outer comparison."),("Correlated","A subquery can reference an outer row."),("Existence","EXISTS tests whether at least one matching row exists.")],
"Choose a clear expression; do not assume a subquery is always slower.")
example("CTEs make query stages explicit","A common table expression names a relation for one statement.",q_cte,
[("Readability","Separate aggregation from filtering."),("Scope","Revenue exists within the statement only."),("Optimisation","A CTE is not guaranteed to be materialised.")],
"Use CTEs to expose changes in grain and simplify complex queries.",size=15)
example("Window functions retain detail","A window calculates over related rows without collapsing them.",q_window,
[("Partition","Restart row numbering for each customer."),("Window order","Highest total first; id breaks ties."),("Alternatives","RANK allows gaps; DENSE_RANK does not.")],
"Window ordering does not guarantee the final output order.",size=15)
example("NULL and three-valued logic","NULL represents missing or unknown information, not zero.",q_null,
[("IS NULL","Use IS NULL rather than = NULL."),("Count","COUNT(o.id) ignores NULL; COUNT(*) counts the joined row."),("Caution","NOT IN can yield UNKNOWN if its set contains NULL.")],
"Count a non-null matched key when measuring matches after a left join.")
example("Set operations combine results","Compatible result columns can be combined by row values.",q_set,
[("UNION","Combine and remove duplicate result rows."),("UNION ALL","Combine without duplicate elimination."),("INTERSECT / EXCEPT","Common rows / rows in the first result only.")],
"Set operations align columns by position, not by name.")
example("Views provide reusable interfaces","An ordinary view defines a named query, not a stored result set.",q_view,
[("Abstraction","Expose a stable selection or aggregation."),("Grain","This view has one row per customer with orders."),("Limits","Updateability and permissions vary by database engine.")],
"Do not confuse ordinary views with materialised views.")
example("Bind values, not SQL strings","Keep query structure separate from untrusted input.",
"""sql = (
  "SELECT id, total FROM Orders "
  "WHERE customer_id = ?"
)
rows = db.execute(sql, (1,)).fetchall()""",
[("Parameters","The SQLite driver binds the value separately."),("Identifiers","Allowlist dynamic table or column names."),("Security","Use least privilege as well as parameter binding.")],
"Never concatenate untrusted values into SQL statements.","PYTHON / SQLITE",14)
table("Validate query results","A syntactically valid query can still answer the wrong question.",
["CHECK","METHOD","FAILURE SIGNAL"],[
("Grain","Identify one output row","Repeated business keys"),
("Joins","Compare counts before and after","Unexpected fan-out"),
("NULL / edges","Test missing and empty cases","Incorrect zero or dropped rows"),
("Totals","Reconcile to trusted source facts","Inflated revenue")],
"Check meaning first; inspect execution plans only after correctness.")

def self_test():
    db=sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript("""
    CREATE TABLE Customer(id INTEGER PRIMARY KEY,name TEXT NOT NULL);
    CREATE TABLE Orders(id INTEGER PRIMARY KEY,customer_id INTEGER NOT NULL REFERENCES Customer(id),total INTEGER NOT NULL CHECK(total>=0));
    INSERT INTO Customer VALUES(1,'Ada'),(2,'Ben'),(3,'Cy');
    INSERT INTO Orders VALUES(101,1,120),(102,1,60),(103,2,100);
    """)
    def rows(q):return db.execute(q).fetchall()
    assert rows(q_select)==[(101,120),(103,100)]
    db.execute("INSERT INTO Orders VALUES (104,2,80)")
    db.execute("UPDATE Orders SET total=90 WHERE id=104")
    assert rows("SELECT * FROM Orders WHERE id=104")==[(104,2,90)]
    db.execute("DELETE FROM Orders WHERE id=104")
    assert rows("SELECT * FROM Orders WHERE id=104")==[]
    assert rows(q_join)==[('Ada',101),('Ada',102),('Ben',103),('Cy',None)]
    assert rows(q_group)==[(1,180)]
    assert rows(q_sub)==[(101,120),(103,100)]
    assert rows(q_cte)==[(1,180)]
    assert rows(q_window)==[(101,1,120,1),(102,1,60,2),(103,2,100,1)]
    assert rows(q_null)==[(1,2),(2,1),(3,0)]
    assert rows(q_set)==[(1,),(2,),(3,)]
    db.execute(q_view)
    assert rows("SELECT * FROM CustomerRevenue ORDER BY customer_id")==[(1,180),(2,100)]
    assert db.execute(q_param,(1,)).fetchall()==[(101,120),(102,60)]
    assert db.execute(q_param,("1 OR 1=1",)).fetchall()==[]
    assert rows("SELECT 1 WHERE 2 NOT IN (1,NULL)")==[]
    assert rows("SELECT COUNT(*) FROM Customer c LEFT JOIN Orders o ON c.id=o.customer_id WHERE c.id=3")==[(1,)]
    db.close()
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("SQL-and-Querying.pptx"))
    print("SQLite CRUD, filtering, joins, grouping, subquery, CTE, window, NULL, set, view and parameter binding checks passed;",len(D.p.slides),"slides")
