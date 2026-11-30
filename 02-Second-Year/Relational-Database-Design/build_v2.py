"""Y2-04: relational database design, RC2 reference."""
import sys, sqlite3
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-04 / DATABASE DESIGN","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def block(s,x,y,w,label,body,ac="blue"):
    txt(s,x,y,w,.25,label.upper(),13,ac,True)
    txt(s,x,y+.33,w,.83,body,18)
def side(s,notes):
    for i,(a,b) in enumerate(notes):block(s,7.30,2.30+i*1.22,5.37,a,b,"amber" if i==2 else "blue")
def table(s,headers,rows,xs,ws,step=.78,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,xs[0],y-.15,min(W-M,xs[-1]+ws[-1]),y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
def entity(s,x,y,w,title,fields):
    h=.48+.34*len(fields)+.18
    rect(s,x,y,w,h,"white","blue",1)
    rect(s,x,y,w,.48,"blueTint","blue")
    txt(s,x+.13,y+.08,w-.26,.31,title,19,"blue",True)
    for i,(field,key) in enumerate(fields):
        yy=y+.56+i*.34
        txt(s,x+.13,yy,.60,.28,key,13,"teal",True)
        txt(s,x+.79,yy,w-.92,.28,field,16,"ink")
    return h
def box(s,x,y,w,h,label,ac="blue",size=18):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.08,y+.05,w-.16,h-.10,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def code(s,body,size=16):
    rect(s,M,2.25,6.24,3.70,"ink",None,1)
    txt(s,M+.23,2.44,5.78,.28,"SQL / SQLITE",13,"93C5FD",True)
    txt(s,M+.23,2.83,5.78,2.98,body,size,"white",font=F["code"])

s=page("Concept anatomy","Design around the grain","A relation describes facts at a defined level of detail.")
table(s,["ORDER_ID","PRODUCT_ID","QUANTITY"],[
("101","P1","2"),("101","P2","1"),("102","P1","4")],
[M,3.00,5.28],[2.15,2.12,1.60],step=.78,size=19)
side(s,[("Entity","A distinguishable business object or concept."),("Attribute","A property of an entity or relationship."),("Grain","Here, one row per order and product pair.")])
cue(s,"Define what one row means before choosing keys or combining tables.")

s=page("Technical comparison","Keys establish identity","Candidate keys identify rows; foreign keys reference rows.")
table(s,["KEY TYPE","MEANING","EXAMPLE"],[
("Candidate","Minimal set that uniquely identifies a row","customer_id or unique email*"),
("Primary","Chosen candidate key","customer_id"),
("Alternate","Candidate key not chosen as primary","email*"),
("Composite","Key with multiple attributes","(order_id, product_id)"),
("Foreign","References a key in another or same table","Order.customer_id")],
[M,3.55,8.30],[2.75,4.60,4.37],step=.62,size=17)
cue(s,"*Email is a candidate only if business rules ensure it is unique and non-null.")

s=page("Architecture map","Read cardinality and optionality","An ERD expresses how many instances may participate in a relationship.")
entity(s,.80,3.05,2.65,"Customer",[("customer_id","PK"),("name","")])
entity(s,4.35,3.05,2.60,"Order",[("order_id","PK"),("customer_id","FK")])
line(s,3.45,3.83,4.35,3.83,"muted")
txt(s,3.56,3.43,.30,.30,"1",16,"blue",True)
txt(s,3.80,4.02,.51,.30,"0..*",15,"blue",True)
txt(s,.80,5.16,6.10,.50,"Each order has one customer.",19,"teal",True)
side(s,[("Minimum","0 means optional; 1 means mandatory."),("Maximum","1 means at most one; * means many."),("Read both ends","A customer can have zero or many orders.")])
cue(s,"Use business rules to determine cardinality, not sample data.")

s=page("Architecture map","Resolve many-to-many relationships","An associative relation stores a relationship and its own attributes.")
entity(s,.66,2.50,3.03,"Order",[("order_id","PK"),("order_date","")])
entity(s,5.15,2.50,3.10,"OrderLine",[("order_id","PK/FK"),("product_id","PK/FK"),("quantity","")])
entity(s,9.64,2.50,3.03,"Product",[("product_id","PK"),("name","")])
line(s,3.69,3.38,5.15,3.38,"muted");line(s,8.25,3.38,9.64,3.38,"muted")
txt(s,3.78,2.97,.36,.25,"1",15,"blue",True);txt(s,4.62,3.55,.52,.25,"0..*",14,"blue",True)
txt(s,8.30,2.97,.52,.25,"0..*",14,"blue",True);txt(s,9.26,3.55,.30,.25,"1",15,"blue",True)
block(s,M,4.75,5.75,"Composite primary key","One line per order-product pair.")
block(s,6.90,4.75,5.70,"Alternative grain","Use a line identifier if products can repeat.","teal")
cue(s,"Replace an M:N relationship with two 1:N relationships.")

s=page("Technical comparison","Integrity protects data meaning","Constraints reject states that violate declared rules.")
table(s,["INTEGRITY","RULE","EXAMPLE"],[
("Entity","Primary key is unique and non-null","No duplicate order IDs"),
("Referential","Non-null foreign key matches a parent key","No orphan order lines"),
("Domain","Values belong to the permitted domain","Quantity is a positive integer"),
("Business","Specific organisational rules","One line per product per order")],
[M,3.75,8.35],[2.95,4.45,4.32],step=.80,size=17)
cue(s,"Enforce durable invariants in the database wherever practical.")

s=page("Concept anatomy","Functional dependencies","X determines Y if rows agreeing on X must also agree on Y.")
box(s,M,2.48,5.80,.67,"order_id → order_date, customer_id","blue",17)
box(s,M,3.42,5.80,.67,"customer_id → customer_name","blue",17)
box(s,M,4.36,5.80,.67,"product_id → product_name","blue",17)
txt(s,M,5.40,6.10,.40,"(order_id, product_id) → quantity",17,"teal",True)
side(s,[("Determinant","The attribute set on the left of the arrow."),("Dependency","A constraint on every valid relation state."),("Not coincidence","A small sample cannot establish a business dependency.")])
cue(s,"Use dependencies to identify redundancy and guide decomposition.")

s=page("Concept anatomy","First normal form (1NF)","Each attribute holds one value from its intended domain; no repeating groups.")
box(s,M,2.40,5.90,.68,"Order 101 | P1, P2","amber",18)
txt(s,M,3.22,5.90,.36,"Repeating product group",17,"muted")
box(s,M,4.00,5.90,.60,"OrderLine 101 | P1","teal",18)
box(s,M,4.74,5.90,.60,"OrderLine 101 | P2","teal",18)
side(s,[("Problem","A list of product IDs hides individual line facts."),("Restructure","Represent each product on its own order line."),("Grain","One line per order and product in this example.")])
cue(s,"Atomicity depends on the intended domain and operations.")

s=page("Concept anatomy","Second normal form (2NF)","2NF requires 1NF and full dependence of non-prime attributes on every candidate key.")
txt(s,M,2.35,6.2,.32,"KEY = (order_id, product_id)",16,"blue",True)
box(s,M,2.94,6.15,.61,"order_id → order_date, customer_id","amber",16)
box(s,M,3.80,6.15,.61,"product_id → product_name","amber",16)
box(s,M,4.66,6.15,.61,"(order_id, product_id) → quantity","teal",16)
side(s,[("Partial dependency","Order and product facts depend on only part of the key."),("Decompose","Move order facts to Order; product facts to Product."),("Keep","OrderLine retains both keys and quantity.")])
cue(s,"A non-prime attribute is one that belongs to no candidate key.")

s=page("Concept anatomy","Third normal form (3NF)","Remove problematic transitive dependencies between non-key facts.")
box(s,M,2.52,2.04,.75,"order_id","blue",18)
box(s,3.05,2.52,2.23,.75,"customer_id","blue",17)
box(s,5.64,2.52,2.45,.75,"customer_name","amber",16)
line(s,2.69,2.895,3.05,2.895,"muted",True);line(s,5.28,2.895,5.64,2.895,"muted",True)
entity(s,M,4.04,3.46,"Order",[("order_id","PK"),("customer_id","FK")])
entity(s,4.55,4.04,3.61,"Customer",[("customer_id","PK"),("customer_name","")])
block(s,8.55,2.56,4.12,"Formal test","For every nontrivial X → A, X is a superkey or A is prime.")
block(s,8.55,4.10,4.12,"Example","Store customer name only in Customer.","teal")
cue(s,"3NF reduces update, insert and delete anomalies.")

s=page("Decision reference","Check decomposition quality","Normalisation should preserve the information represented by the original relation.")
table(s,["CHECK","QUESTION","WHY IT MATTERS"],[
("Lossless join","Can the original legal rows be reconstructed?","Avoid spurious rows or lost facts"),
("Dependency preservation","Can dependencies be checked locally?","Avoid unnecessary join checks"),
("BCNF","Is every nontrivial determinant a superkey?","Stronger than 3NF"),
("Denormalisation","Is duplication justified by measurement?","Requires consistency controls")],
[M,3.90,8.70],[3.05,4.60,3.97],step=.80,size=17)
cue(s,"Prefer a sound logical schema before tuning for a particular workload.")

s=page("Code and implementation","Translate rules into constraints","Declare identity, references and permitted values in the schema.")
code(s,'CREATE TABLE OrderLine (\n  order_id INTEGER NOT NULL,\n  product_id INTEGER NOT NULL,\n  quantity INTEGER NOT NULL\n    CHECK (quantity > 0),\n  PRIMARY KEY (order_id, product_id),\n  FOREIGN KEY (order_id)\n    REFERENCES Orders(id),\n  FOREIGN KEY (product_id)\n    REFERENCES Product(id)\n) STRICT;',14)
side(s,[("NOT NULL","Disallows missing values where required."),("CHECK","Rejects invalid quantity; NOT NULL covers unknown values."),("Foreign keys","Enable enforcement in SQLite; choose delete policy deliberately.")])
cue(s,"Constraints protect every writer; application validation improves feedback.")

s=page("Decision reference","Validate a relational design","Turn business rules into a model that supports reliable change.")
table(s,["STEP","DELIVERABLE","VERIFY"],[
("Identify facts","Entities, attributes and grain","Each row has a clear meaning"),
("Model links","Keys, minimum and maximum cardinality","Both directions of each rule"),
("Normalise","Dependencies and decompositions","Lossless joins and key rules"),
("Implement","Constraints and representative test data","Reject invalid rows and changes")],
[M,3.45,8.30],[2.65,4.65,4.37],step=.80,size=18)
cue(s,"Test duplicates, missing parents, nulls and invalid domain values.")

def self_test():
    db=sqlite3.connect(":memory:")
    db.execute("PRAGMA foreign_keys=ON")
    db.executescript("""
    CREATE TABLE Customer(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE Orders(id INTEGER PRIMARY KEY, customer_id INTEGER NOT NULL REFERENCES Customer(id), order_date TEXT NOT NULL);
    CREATE TABLE Product(id INTEGER PRIMARY KEY, name TEXT NOT NULL);
    CREATE TABLE OrderLine(
      order_id INTEGER NOT NULL, product_id INTEGER NOT NULL,
      quantity INTEGER NOT NULL CHECK(quantity > 0),
      PRIMARY KEY(order_id,product_id),
      FOREIGN KEY(order_id) REFERENCES Orders(id),
      FOREIGN KEY(product_id) REFERENCES Product(id)
    ) STRICT;
    INSERT INTO Customer VALUES(1,'A');
    INSERT INTO Orders VALUES(101,1,'2026-01-01'),(102,1,'2026-01-02');
    INSERT INTO Product VALUES(1,'P1'),(2,'P2');
    INSERT INTO OrderLine VALUES(101,1,2),(101,2,1),(102,1,4);
    """)
    for q in ["INSERT INTO OrderLine VALUES(101,1,9)","INSERT INTO OrderLine VALUES(999,1,1)","INSERT INTO OrderLine VALUES(102,999,1)","INSERT INTO OrderLine VALUES(102,2,0)","INSERT INTO OrderLine VALUES(102,2,NULL)","INSERT INTO OrderLine VALUES(102,2,1.5)","DELETE FROM Orders WHERE id=101"]:
        try:db.execute(q)
        except sqlite3.IntegrityError:pass
        else:raise AssertionError("Expected constraint rejection: "+q)
    rows=db.execute("""SELECT o.id,p.name,l.quantity,c.name FROM OrderLine l
    JOIN Orders o ON l.order_id=o.id JOIN Product p ON l.product_id=p.id
    JOIN Customer c ON o.customer_id=c.id ORDER BY o.id,p.id""").fetchall()
    assert rows==[(101,'P1',2,'A'),(101,'P2',1,'A'),(102,'P1',4,'A')]
    db.close()
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Relational-Database-Design-v2.pptx"))
    print("SQLite key, foreign key, domain and join reconstruction checks passed;",len(D.p.slides),"slides")
