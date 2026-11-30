"""Y2-02: data structures quick reference, approved RC2 framework."""
import sys, heapq
from collections import deque
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-02 / DATA STRUCTURES","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def box(s,x,y,w,h,label,ac="blue",size=20):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.08,y+.04,w-.16,h-.08,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def block(s,x,y,w,label,body,ac="blue",size=18):
    txt(s,x,y,w,.24,label.upper(),13,ac,True)
    txt(s,x,y+.34,w,.82,body,size)
def side(s,notes):
    for i,(a,b) in enumerate(notes):block(s,7.24,2.30+i*1.23,5.43,a,b,"amber" if i==2 else "blue")
def table(s,headers,rows,xs,ws,step=.82,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.23,w-.12,.31,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):txt(s,x,y,w-.12,step-.18,v,size,"ink" if j<len(row)-1 else "teal",j==0)
def cells(s,values,x,y,w=.99,h=.68,highlight=None):
    for i,v in enumerate(values):box(s,x+i*w,y,w-.06,h,str(v),"teal" if i==highlight else "blue",19)
def tree_node(s,x,y,label,ac="blue"):
    box(s,x-.47,y-.30,.94,.60,str(label),ac,18)
def edges(s,pts,pairs):
    for a,b in pairs:
        x,y=pts[a];u,v=pts[b];line(s,x,y+.30,u,v-.30,"muted")

s=page("Concept anatomy","Arrays and dynamic arrays","Contiguous storage supports indexing; resizing a dynamic array may allocate a new block.")
cells(s,[12,24,36,48,60],M,3.02,1.12,1.0,2)
for i in range(5):txt(s,M+i*1.12,2.61,1.06,.29,str(i),15,"muted",False,"center")
txt(s,M,4.52,6.0,.60,"address(i) = base + i × element size",19,"ink",True)
side(s,[("Access","Index directly in O(1) time."),("Update","Middle insertion or deletion shifts elements: O(n)."),("Dynamic array","Append is amortised O(1) with geometric capacity growth.")])
cue(s,"Use arrays or vectors for indexed access and efficient sequential traversal.")

s=page("Architecture map","Linked lists","Nodes store values and links; the nodes need not occupy adjacent memory.")
for i,v in enumerate([12,24,36]):
    x=M+i*1.88
    box(s,x,3.12,1.16,.78,str(v),"blue")
    if i<2:line(s,x+1.16,3.51,x+1.88,3.51,"muted",True)
line(s,M+4.92,3.51,6.14,3.51,"muted",True);txt(s,6.18,3.34,.82,.35,"null",17,"muted")
txt(s,M,2.62,1.1,.27,"HEAD",14,"blue",True)
txt(s,M,4.45,6.20,.72,"A doubly linked list also stores a link to the previous node.",18,"muted")
side(s,[("Access","Finding the i-th node requires traversal: O(n)."),("Insertion","O(1) after a known node; removal needs the required links."),("Trade-off","Extra links and allocations can hurt cache locality.")])
cue(s,"Do not confuse constant-time insertion at a known position with finding that position.")

s=page("Concept anatomy","Stacks: last in, first out","A stack exposes the most recently inserted item.")
for i,v in enumerate(["A","B","C"]):
    box(s,2.0,5.00-i*.78,3.2,.68,v,"teal" if i==2 else "blue",21)
line(s,3.6,2.18,3.6,3.34,"muted",True);txt(s,1.72,2.34,1.75,.35,"push",18,"blue",True)
line(s,5.43,3.44,5.43,2.33,"muted",True);txt(s,5.57,2.35,1.1,.35,"pop",18,"teal",True)
side(s,[("Operations","Push, pop and peek at the top; normally O(1)."),("Implementation","Dynamic array or linked nodes."),("Use","Undo history, expression parsing and function call stacks.")])
cue(s,"LIFO means the last item added is the first item removed.")

s=page("Concept anatomy","Queues and deques","A queue serves items in arrival order; a deque supports both ends.")
cells(s,["A","B","C","D"],1.40,3.14,1.27,.91,0)
line(s,1.40,3.59,.75,3.59,"muted",True);line(s,6.84,3.59,6.42,3.59,"muted",True)
txt(s,M,2.58,2.5,.31,"FRONT / REMOVE",15,"teal",True)
txt(s,4.44,2.58,2.36,.31,"REAR / ADD",15,"blue",True)
txt(s,M,4.56,6.14,.75,"Circular buffers reuse array slots instead of shifting every remaining item.",18,"muted")
side(s,[("Queue","FIFO: enqueue at rear, dequeue at front."),("Deque","Add or remove at either end."),("Implementation","Circular array or suitable linked list: O(1) end operations (amortised for resizable buffers).")])
cue(s,"Use queues for work scheduling and breadth-first search; deques for both-end access.")

s=page("Architecture map","Hash maps and sets","A hash function selects a bucket; collisions require an explicit resolution strategy.")
box(s,M,2.35,2.10,.68,"key: 42","ink",18)
line(s,2.75,2.69,3.875,2.69,"muted",True);box(s,3.875,2.35,2.0,.68,"42 mod 4","blue",18)
line(s,4.875,3.03,4.875,3.55,"muted",True)
cells(s,["0","1","2","3"],2.43,3.55,.99,.70,2)
line(s,4.875,4.25,4.875,4.64,"muted",True)
box(s,3.00,4.64,3.75,.70,"42 → A; 46 → B","teal",17)
txt(s,M,5.47,6.3,.52,"Chaining: 42 and 46 both map to bucket 2.\nIllustrative hash; real functions differ.",16,"muted")
side(s,[("Map","Unique keys associate with values."),("Set","Store unique elements and test membership."),("Complexity","Expected O(1) lookup with suitable hashing and load; worst case O(n).")])
cue(s,"Hash tables are not inherently sorted; collisions do not imply identical keys.")

s=page("Architecture map","Binary search trees","A search tree maintains an ordering invariant across its subtrees.")
pts={8:(3.66,2.60),4:(2.02,3.73),12:(5.30,3.73),2:(1.15,4.86),6:(2.90,4.86),10:(4.43,4.86),14:(6.15,4.86)}
edges(s,pts,[(8,4),(8,12),(4,2),(4,6),(12,10),(12,14)])
for k,(x,y) in pts.items():tree_node(s,x,y,k,"teal" if k==10 else "blue")
txt(s,M,5.53,6.2,.34,"Search for 10: 8 → 12 → 10",18,"muted",True)
side(s,[("Invariant","For distinct keys: left subtree smaller, right subtree larger."),("Operations","Search, insert and delete take O(h), where h is height."),("Balance","Balanced search trees keep height O(log n); skewed trees can reach O(n).")])
cue(s,"Use a balanced search tree for ordered traversal, range queries and predictable logarithmic lookup.")

s=page("Architecture map","Binary heaps and priority queues","A binary min-heap is a complete tree with each parent no larger than its children.")
pts={2:(3.66,2.59),5:(2.02,3.69),7:(5.30,3.69),9:(1.15,4.79),8:(2.90,4.79),11:(4.43,4.79)}
edges(s,pts,[(2,5),(2,7),(5,9),(5,8),(7,11)])
for k,(x,y) in pts.items():tree_node(s,x,y,k,"teal" if k==2 else "blue")
txt(s,M,5.49,6.35,.36,"Array order: [2, 5, 7, 9, 8, 11]",18,"muted")
side(s,[("Peek","Minimum is at the root: O(1)."),("Update","Insert or remove minimum: O(log n)."),("Use","Priority queues, scheduling and shortest-path algorithms.")])
cue(s,"A heap is partially ordered, not a sorted array or a binary search tree.")

s=page("Architecture map","Tries: prefix trees","A trie follows one symbol per edge; shared prefixes reuse nodes.")
pts={"root":(3.55,2.40),"c":(2.10,3.30),"d":(5.0,3.30),"a":(2.10,4.18),"o":(5.0,4.18),"r":(1.15,5.11),"t":(3.05,5.11),"g":(5.0,5.11)}
edges(s,pts,[("root","c"),("root","d"),("c","a"),("d","o"),("a","r"),("a","t"),("o","g")])
for k,(x,y) in pts.items():tree_node(s,x,y,"root" if k=="root" else k+"*" if k in ["r","t","g"] else k,"teal" if k in ["r","t","g"] else "blue")
txt(s,M,5.64,6.3,.32,"Stored words: car, cat, dog. * = word end.",16,"muted")
side(s,[("Lookup","Follow L symbols: O(L) with constant-time child access."),("Prefix search","Locate a prefix, then enumerate matching descendants."),("Trade-off","Extra nodes and child references may consume substantial memory.")])
cue(s,"Choose tries when prefix operations matter, such as autocomplete or routing prefixes.")

s=page("Architecture map","Graphs: vertices and edges","Graphs represent relationships without requiring a hierarchy.")
p={"A":(1.35,2.84),"B":(4.05,2.84),"C":(1.35,4.83),"D":(4.05,4.83)}
for a,b in [("A","B"),("A","C"),("B","D"),("C","D")]:
    x,y=p[a];u,v=p[b];line(s,x,y,u,v,"muted")
for k,(x,y) in p.items():tree_node(s,x,y,k)
txt(s,4.75,2.45,1.75,.32,"Adjacency list",15,"blue",True)
txt(s,4.75,2.93,2.12,2.15,"A: B, C\nB: A, D\nC: A, D\nD: B, C",17,"ink",font=F["code"])
side(s,[("Adjacency list","O(V + E) space; efficient neighbour iteration."),("Adjacency matrix","O(V²) space; O(1) edge existence test."),("Variants","Directed, undirected, weighted and unweighted graphs.")])
cue(s,"Choose a representation according to graph density and the operations needed.")

s=page("Technical comparison","Complexity at a glance","Typical operations for common implementations; n is the number of stored elements.")
table(s,["STRUCTURE","ACCESS / LOOKUP","INSERT / REMOVE"],[
("Dynamic array","Index: O(1)","Middle: O(n)"),
("Linked list","Index: O(n)","Known links: O(1)"),
("Hash map / set","Key: expected O(1)","Expected O(1) amortised"),
("Balanced BST","Key: O(log n)","O(log n)"),
("Binary heap","Minimum: O(1)","Insert / remove min: O(log n)")],
[M,4.15,8.03],[3.35,3.78,4.64],step=.61,size=17)
cue(s,"Bounds depend on the implementation and operation; amortised and expected are distinct.")

s=page("Code and implementation","Use tested library containers","Choose a container by its operations rather than implementing every structure yourself.")
rect(s,M,2.25,6.20,3.72,"ink",None,1)
txt(s,M+.23,2.45,5.73,.27,"PYTHON 3",13,"93C5FD",True)
txt(s,M+.23,2.92,5.73,2.80,'from collections import deque\nimport heapq\n\nq = deque(["A", "B"])\nassert q.popleft() == "A"\nh = [7, 2, 5]\nheapq.heapify(h)\nassert heapq.heappop(h) == 2',17,"white",font=F["code"])
side(s,[("Queue","deque supports efficient operations at both ends."),("Heap","heapq maintains a min-heap in a list."),("Language choice","Check actual container guarantees; similar names may hide different implementations.")])
cue(s,"Use the standard library unless a specialised representation is justified.")

s=page("Decision reference","Choose by workload","The right structure depends on access patterns, ordering, memory and update frequency.")
table(s,["NEED","CHOOSE","REASON"],[
("Index and scan","Dynamic array","Locality and direct access"),
("Key lookup / uniqueness","Hash map or set","Expected fast membership"),
("Ordered keys / ranges","Balanced search tree","Maintains key order"),
("Next highest priority","Heap","Efficient priority updates")],
[M,4.32,8.00],[3.55,3.58,4.67],step=.78,size=18)
cue(s,"State the workload, compare time and space, then verify with representative measurements.")

def self_test():
    a=[12,24,36,48,60];assert a[2]==36
    a.insert(2,99);assert a.pop(2)==99
    stack=[];stack.extend(["A","B","C"]);assert stack.pop()=="C"
    q=deque(["A","B"]);assert q.popleft()=="A"
    q.appendleft("Z");assert q.popleft()=="Z"
    m={42:"value"};assert m[42]=="value" and len({42,42})==1
    buckets=[[] for _ in range(4)]
    for key,value in [(42,"A"),(46,"B")]:buckets[key%4].append((key,value))
    assert buckets[2]==[(42,"A"),(46,"B")]
    h=[7,2,5];heapq.heapify(h);assert heapq.heappop(h)==2
    tree={8:(4,12),4:(2,6),12:(10,14)}
    k=8;path=[]
    while True:
        path.append(k)
        if k==10:break
        k=tree[k][int(10>k)]
    assert path==[8,12,10]
    trie={}
    for word in ("car","cat","dog"):
        node=trie
        for ch in word:node=node.setdefault(ch,{})
        node["$"]=True
    assert trie["c"]["a"]["t"]["$"] and "x" not in trie
    adj={"A":["B","C"],"B":["A","D"],"C":["A","D"],"D":["B","C"]}
    assert all(a in adj[b] for a,ns in adj.items() for b in ns)
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Data-Structures-v2.pptx"))
    print("Representative array, stack, deque, hash, heap, tree, trie and graph checks passed;",len(D.p.slides),"slides")
