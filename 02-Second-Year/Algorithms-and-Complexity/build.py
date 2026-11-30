"""Y2-03: Algorithms and Complexity, RC2 engineering reference."""
import sys, heapq, itertools
from collections import deque
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-03 / ALGORITHMS","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def block(s,x,y,w,label,body,ac="blue"):
    txt(s,x,y,w,.24,label.upper(),13,ac,True)
    txt(s,x,y+.33,w,.83,body,18)
def side(s,notes):
    for i,(a,b) in enumerate(notes):block(s,7.24,2.30+i*1.22,5.43,a,b,"amber" if i==2 else "blue")
def box(s,x,y,w,h,label,ac="blue",size=19):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.08,y+.04,w-.16,h-.08,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def table(s,headers,rows,xs,ws,step=.78,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
def cells(s,values,x,y,w=.78,active=None):
    for i,v in enumerate(values):box(s,x+i*w,y,w-.05,.59,str(v),"teal" if i==active else "blue",18)
def code(s,body,size=17):
    rect(s,M,2.26,6.20,3.68,"ink",None,1)
    txt(s,M+.23,2.46,5.73,.28,"PYTHON 3",13,"93C5FD",True)
    txt(s,M+.23,2.93,5.73,2.75,body,size,"white",font=F["code"])

s=page("Technical comparison","Analyse growth, not stopwatch time","Asymptotic bounds describe how resource use grows with input size n.")
table(s,["NOTATION","MEANING","EXAMPLE"],[
("O(g(n))","Asymptotic upper bound","3n + 2 is O(n)"),
("Ω(g(n))","Asymptotic lower bound","3n + 2 is Ω(n)"),
("Θ(g(n))","Matching upper and lower bounds","3n + 2 is Θ(n)"),
("Space complexity","Memory as a function of n","Track extra memory separately")],
[M,4.10,8.45],[3.25,4.20,4.22],step=.80,size=18)
cue(s,"Big O is an upper bound, not inherently a worst-case statement.")

s=page("Technical comparison","Common complexity classes","Compare representative growth counts before choosing an approach.")
table(s,["ORDER","n = 16","n = 1,024","TYPICAL EXAMPLE"],[
("O(1)","1","1","Array indexing"),
("O(log n)","4","10","Binary search"),
("O(n)","16","1,024","Linear scan"),
("O(n log n)","64","10,240","Merge sort"),
("O(n²)","256","1,048,576","All ordered pairs")],
[M,3.50,5.70,8.10],[2.75,2.10,2.25,4.57],step=.61,size=18)
cue(s,"These are growth illustrations, not measured operation counts; log uses base 2.")

s=page("Concept anatomy","Searching: linear or binary?","Binary search halves a sorted search interval; linear search needs no ordering.")
cells(s,[2,4,7,9,12,16,21],M,2.87,.86,3)
txt(s,M,2.40,6.1,.30,"SORTED ARRAY / TARGET 16",15,"blue",True)
txt(s,M,3.70,6.1,.38,"9 < 16: discard indices 0 to 3.",18,"muted")
cells(s,[12,16,21],M+4*.86,4.36,.86,1)
txt(s,M,5.20,6.1,.42,"16 found at index 5 (zero-based).",18,"teal",True)
side(s,[("Linear search","Scan until found: worst-case O(n)."),("Binary search","Sorted random-access data: worst-case O(log n)."),("Precondition","An unsorted array invalidates binary search.")])
cue(s,"Include sorting or index-maintenance costs when comparing search strategies.")

s=page("Technical comparison","Sorting trade-offs","Typical comparison sorts differ in stability, memory and worst-case time.")
table(s,["ALGORITHM","AVERAGE / WORST","AUXILIARY SPACE","STABLE?"],[
("Insertion","O(n²) / O(n²)","O(1)","Yes"),
("Merge","O(n log n) / O(n log n)","O(n)","Yes"),
("Quick","O(n log n) / O(n²)","O(log n) avg stack","Not usually"),
("Heap","O(n log n) / O(n log n)","O(1)","No")],
[M,3.02,7.28,10.80],[2.25,4.15,3.42,1.87],step=.80,size=17)
cue(s,"Stability preserves the relative order of equal keys; use a tested library sort.")

s=page("Process and lifecycle","Divide and conquer: merge sort","Split into smaller independent problems, solve them, then combine results.")
box(s,2.45,2.35,2.85,.60,"[8, 3, 5, 1]","ink",18)
line(s,3.875,2.95,1.95,3.40,"muted",True);line(s,3.875,2.95,5.75,3.40,"muted",True)
box(s,.95,3.40,2.0,.63,"[8, 3]");box(s,4.75,3.40,2.0,.63,"[5, 1]")
line(s,1.95,4.03,1.95,4.47,"muted",True);line(s,5.75,4.03,5.75,4.47,"muted",True)
box(s,.95,4.47,2.0,.63,"[3, 8]","teal");box(s,4.75,4.47,2.0,.63,"[1, 5]","teal")
line(s,1.95,5.10,3.875,5.42,"muted",True);line(s,5.75,5.10,3.875,5.42,"muted",True)
box(s,2.45,5.42,2.85,.58,"[1, 3, 5, 8]","teal",18)
side(s,[("Divide","Split until subproblems contain at most one item."),("Conquer","Sort each half recursively."),("Combine","Merge ordered halves in linear time; O(n log n) overall.")])
cue(s,"Merge sort trades temporary memory for predictable logarithmic levels of work.")

s=page("Code and implementation","Recursion and stack cost","Each recursive call must progress towards a terminating base case.")
code(s,'def sum_to(n):\n    if n == 0:\n        return 0\n    return n + sum_to(n-1)\n\nassert sum_to(4) == 10')
side(s,[("Contract","n is a non-negative integer."),("Cost","n + 1 calls: O(n) time and O(n) call-stack space."),("Alternative","An iterative sum needs O(1) extra space; a formula can avoid the loop.")])
cue(s,"Analyse recursion depth as well as the number of calls.")

s=page("Architecture map","Breadth-first and depth-first search","Traversal explores reachable vertices; the frontier discipline determines the order.")
pts={"A":(3.60,2.71),"B":(1.62,3.92),"C":(5.62,3.92),"D":(1.62,5.24),"E":(5.62,5.24)}
for a,b in [("A","B"),("A","C"),("B","D"),("C","E")]:
    x,y=pts[a];u,v=pts[b];line(s,x,y,u,v,"muted")
for k,(x,y) in pts.items():box(s,x-.44,y-.28,.88,.56,k,"teal" if k=="A" else "blue")
side(s,[("BFS / queue","A, B, C, D, E. Explores by distance in edges."),("DFS / stack","A, B, D, C, E. Explores a branch before returning."),("Cost","O(V + E) on adjacency lists for full traversal; mark visited nodes.")])
cue(s,"BFS finds shortest paths by edge count; DFS is useful for reachability.")

s=page("Architecture map","Shortest paths: Dijkstra","Relax edges from the unsettled vertex with the smallest tentative distance.")
pts={"A":(1.25,3.68),"B":(3.62,2.78),"C":(3.62,4.62),"D":(6.04,3.68)}
for a,b,l,lx,ly in [("A","B","2",2.16,2.89),("A","C","5",2.16,4.16),("B","C","1",3.79,3.57),("B","D","6",4.87,2.89),("C","D","2",4.87,4.16)]:
    x,y=pts[a];u,v=pts[b];line(s,x,y,u,v,"teal" if (a,b) in [("A","B"),("B","C"),("C","D")] else "muted");txt(s,lx,ly,.42,.28,l,16,"ink",True)
for k,(x,y) in pts.items():box(s,x-.43,y-.27,.86,.54,k,"teal" if k in ("A","D") else "blue")
txt(s,M,5.45,6.3,.36,"A → B → C → D: total cost 5",18,"teal",True)
side(s,[("Relaxation","If d[u] + w(u,v) < d[v], update distance and predecessor."),("Priority queue","Extract minimum distance; ignore stale heap entries."),("Constraint","Dijkstra requires non-negative edge weights.")])
cue(s,"Use BFS for equal unit weights; use Bellman-Ford when negative edges are possible.")

s=page("Concept anatomy","Greedy algorithms","Make a locally best choice; prove that it preserves an optimal solution.")
txt(s,M,2.36,6.2,.30,"MAXIMISE NON-OVERLAPPING INTERVALS",15,"blue",True)
for i,(a,b) in enumerate([(0,2),(1,5),(2,4),(4,6)]):
    y=2.88+i*.63; x=1.30+a*.76;w=(b-a)*.76
    box(s,x,y,w,.43,f"{a}–{b}","teal" if i!=1 else "amber",15)
txt(s,M,5.55,6.2,.35,"Select [0,2), [2,4), [4,6).",18,"teal",True)
side(s,[("Rule","Choose the compatible interval with earliest finish time."),("Why it works","An exchange argument can replace the first optimal choice."),("Warning","A greedy rule is not automatically optimal for every problem.")])
cue(s,"Greedy needs a proof, not just good results on sample inputs.")

s=page("Concept anatomy","Dynamic programming","Reuse solutions to overlapping subproblems rather than recomputing them.")
txt(s,M,2.35,6.2,.35,"WAYS TO CLIMB n STEPS (1 OR 2 AT A TIME)",15,"blue",True)
for i,(n,v) in enumerate(enumerate([1,1,2,3,5,8])):
    x=M+i*1.04;txt(s,x,2.92,.98,.29,str(n),15,"muted",False,"center");box(s,x,3.30,.98,.72,str(v),"teal" if n==5 else "blue",22)
txt(s,M,4.46,6.3,.45,"ways[n] = ways[n-1] + ways[n-2]",19,"ink",True)
txt(s,M,5.10,6.2,.55,"Base cases: ways[0] = ways[1] = 1.",18,"muted")
side(s,[("State","Define precisely what each subproblem means."),("Transition","Express each state in terms of smaller states."),("Evaluation","Memoise top-down or fill a table bottom-up.")])
cue(s,"This recurrence takes O(n) additions; only the previous two values are needed.")

s=page("Architecture map","Backtracking: explore and undo","Build candidates incrementally; prune branches that cannot satisfy constraints.")
pts={"start":(3.62,2.49),"A":(1.83,3.57),"B":(5.41,3.57),"AB":(1.83,4.72),"BA":(5.41,4.72)}
for a,b in [("start","A"),("start","B"),("A","AB"),("B","BA")]:
    x,y=pts[a];u,v=pts[b];line(s,x,y,u,v,"muted")
for k,(x,y) in pts.items():box(s,x-.61,y-.28,1.22,.56,k,"teal" if len(k)==2 else "blue",18)
txt(s,M,5.54,6.2,.34,"Permutations of A and B; repeated letters excluded.",16,"muted")
side(s,[("Choose","Append one feasible option."),("Explore","Recurse until a complete candidate is found."),("Undo","Remove the choice; try alternatives. Search may be exponential.")])
cue(s,"Prune only when a branch cannot contain a valid or better solution.")

s=page("Decision reference","Establish correctness","State the contract, explain why results are valid, and show termination.")
table(s,["CHECK","QUESTION","EVIDENCE"],[
("Precondition","What inputs are permitted?","Sorted data for binary search"),
("Invariant","What remains true each step?","Target stays in interval if present"),
("Termination","What strictly progresses?","Search interval shrinks"),
("Postcondition","What must the result satisfy?","Matching index or absence")],
[M,3.80,8.10],[2.95,4.15,4.57],step=.80,size=18)
cue(s,"Tests expose defects; a proof establishes correctness under stated assumptions.")

s=page("Decision reference","Select by problem structure","The best algorithm depends on the constraints and input representation.")
table(s,["PROBLEM","APPROACH","CHECK FIRST"],[
("Find a record","Binary search or hash lookup","Ordering or index cost"),
("Reachability / paths","BFS, DFS, Dijkstra","Weights and representation"),
("Optimise choices","Greedy or dynamic programming","Proof or state recurrence"),
("Enumerate solutions","Backtracking","Pruning and output size")],
[M,4.05,8.45],[3.25,4.25,4.22],step=.80,size=18)
cue(s,"State assumptions, analyse time and space, then measure representative workloads.")

def binary_search(a,target):
    lo,hi=0,len(a)
    while lo<hi:
        mid=(lo+hi)//2
        if a[mid]<target:lo=mid+1
        elif a[mid]>target:hi=mid
        else:return mid
    return -1
def merge_sort(a):
    if len(a)<2:return a[:]
    m=len(a)//2;l,r=merge_sort(a[:m]),merge_sort(a[m:])
    i=j=0;out=[]
    while i<len(l) and j<len(r):
        if l[i]<=r[j]:out.append(l[i]);i+=1
        else:out.append(r[j]);j+=1
    return out+l[i:]+r[j:]
def sum_to(n):
    if n==0:return 0
    return n+sum_to(n-1)
def bfs(g,start):
    seen={start};q=deque([start]);out=[]
    while q:
        u=q.popleft();out.append(u)
        for v in g[u]:
            if v not in seen:seen.add(v);q.append(v)
    return out
def dfs(g,start):
    seen=set();out=[]
    def visit(u):
        if u in seen:return
        seen.add(u);out.append(u)
        for v in g[u]:visit(v)
    visit(start);return out
def dijkstra(g,start):
    d={v:float("inf") for v in g};d[start]=0;q=[(0,start)];prev={}
    while q:
        dist,u=heapq.heappop(q)
        if dist!=d[u]:continue
        for v,w in g[u]:
            if dist+w<d[v]:
                d[v]=dist+w;prev[v]=u;heapq.heappush(q,(d[v],v))
    return d,prev
def greedy(intervals):
    end=float("-inf");out=[]
    for a,b in sorted(intervals,key=lambda x:x[1]):
        if a>=end:out.append((a,b));end=b
    return out
def ways(n):
    if n<2:return 1
    a=b=1
    for _ in range(2,n+1):a,b=b,a+b
    return b
def perms(items):
    out=[]
    def visit(path,remaining):
        if not remaining:out.append(tuple(path));return
        for i,v in enumerate(remaining):visit(path+[v],remaining[:i]+remaining[i+1:])
    visit([],items);return out
def self_test():
    a=[2,4,7,9,12,16,21];assert binary_search(a,16)==5 and binary_search(a,3)==-1 and binary_search([],1)==-1
    for a in ([],[1],[8,3,5,1],[4,4,-1,2],list(range(9,-1,-1))):assert merge_sort(a)==sorted(a)
    assert sum_to(4)==10 and sum_to(0)==0
    g={"A":["B","C"],"B":["A","D"],"C":["A","E"],"D":["B"],"E":["C"]}
    assert bfs(g,"A")==list("ABCDE") and dfs(g,"A")==list("ABDCE")
    g={k:[] for k in "ABCD"}
    for a,b,w in [("A","B",2),("A","C",5),("B","C",1),("B","D",6),("C","D",2)]:g[a].append((b,w));g[b].append((a,w))
    d,prev=dijkstra(g,"A");assert d=={"A":0,"B":2,"C":3,"D":5} and [prev["D"],prev["C"],prev["B"]]==list("CBA")
    intervals=[(0,2),(1,5),(2,4),(4,6)];assert greedy(intervals)==[(0,2),(2,4),(4,6)]
    assert [ways(i) for i in range(6)]==[1,1,2,3,5,8]
    assert set(perms(["A","B"]))==set(itertools.permutations(["A","B"]))
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Algorithms-and-Complexity.pptx"))
    print("Representative binary search, sorting, recursion, graph, greedy, DP and backtracking checks passed;",len(D.p.slides),"slides")
