"""Y2-08 Computer Organisation and Operating Systems; RC2 reference."""
import sys,os,threading,tempfile,subprocess,platform
from collections import deque
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y2-08 / COMPUTER & OS","CS KNOWLEDGE / YEAR 02")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body):banner(s,"Principle",body)
def box(s,x,y,w,h,label,ac="blue",size=18):
    rect(s,x,y,w,h,{"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[ac],ac if ac!="ink" else None,1)
    t=txt(s,x+.10,y+.05,w-.20,h-.10,label,size,"white" if ac=="ink" else ac,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def side(s,notes):
    for i,(a,b) in enumerate(notes):
        y=2.30+i*1.22
        txt(s,7.30,y,5.37,.25,a.upper(),13,"amber" if i==2 else "blue",True)
        txt(s,7.30,y+.33,5.37,.83,b,18)
def table(title,subtitle,headers,rows,principle,xs=(.65,3.65,8.30),ws=(2.85,4.50,4.37),step=.80,size=17):
    s=page("Technical comparison",title,subtitle)
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.86+i*step
        line(s,M,y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):
            txt(s,x,y,w-.12,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
    cue(s,principle)
def code(s,body,label,size=16):
    rect(s,M,2.25,6.24,3.70,"ink",None,1)
    txt(s,M+.23,2.44,5.78,.28,label,13,"93C5FD",True)
    txt(s,M+.23,2.90,5.78,2.85,body,size,"white",font=F["code"])

s=page("Code and implementation","Assembly expresses machine operations","An instruction set architecture defines the operations visible to software.")
code(s,'add_two:\n    mov eax, edi\n    add eax, esi\n    ret',"X86-64 / INTEL SYNTAX",20)
side(s,[("Registers","EDI and ESI hold two integer arguments; EAX holds the result."),("Instructions","MOV copies; ADD performs arithmetic and updates flags."),("ABI","This example uses the Linux System V calling convention.")])
cue(s,"Assembly is ISA-specific; argument registers depend on the ABI.")

table("Addressing modes locate operands","Intel syntax examples use x86-64 registers and byte addresses.",
["MODE","EXAMPLE","MEANING"],[
("Immediate","mov eax, 5","Literal value"),
("Register","mov eax, ebx","Copy register contents"),
("Register indirect","mov eax, [rbx]","Load 4 bytes at address RBX"),
("Base + index","mov eax, [rbx+rcx*4]","Load indexed 4-byte element"),
("RIP-relative","mov eax, [rip+16]","Load at next RIP + 16")],
"An address is not the same as the value stored at that address.",step=.62,size=17)

s=page("Architecture map","Protection and system calls","Applications request privileged services through a controlled kernel interface.")
box(s,M,2.40,6.22,.67,"User application","blue",20)
line(s,3.76,3.07,3.76,3.65,"muted",True)
txt(s,4.02,3.22,2.72,.30,"System call",15,"muted")
box(s,M,3.65,6.22,.67,"Kernel / privileged mode","ink",19)
line(s,3.76,4.32,3.76,4.90,"muted",True)
box(s,M,4.90,6.22,.67,"Memory, files, devices","teal",19)
side(s,[("Protection","Hardware privilege and page permissions restrict access."),("Entry","A system call transfers control through a defined entry point."),("Return","The kernel checks arguments and returns a result or error.")])
cue(s,"A system call changes privilege; it need not switch to another process.")

s=page("Architecture map","Processes and threads","A process owns an address space and resources; threads execute within it.")
rect(s,M,2.34,6.22,3.58,"white","blue")
txt(s,M+.18,2.51,5.86,.28,"ONE PROCESS / SHARED ADDRESS SPACE",14,"blue",True)
box(s,.87,3.06,5.78,.56,"Code, heap and open files","teal",17)
for x,n in [(1.02,"Thread A"),(3.90,"Thread B")]:
    box(s,x,4.07,2.58,.57,n,"blue",18)
    txt(s,x,4.87,2.58,.58,"Registers + stack",17,"ink",False,"center")
side(s,[("Process","An executing program and its resource context."),("Thread","A schedulable execution context with its own stack and registers."),("Sharing","Threads share memory, making coordination essential.")])
cue(s,"Threads can be concurrent on one core or parallel across multiple cores.")

s=page("Process and lifecycle","Process states and context switches","A scheduler selects a ready execution context; waiting work is not runnable.")
for x,label,ac in [(M,"Ready","blue"),(2.90,"Running","teal"),(5.15,"Blocked","amber")]:
    box(s,x,3.17,1.70,.71,label,ac,18)
line(s,2.35,3.40,2.90,3.40,"muted",True)
line(s,4.60,3.40,5.15,3.40,"muted",True)
txt(s,2.35,2.79,.55,.29,"Run",13,"muted",False,"center")
txt(s,4.60,2.79,.55,.29,"Wait",13,"muted",False,"center")
line(s,6.00,3.88,6.00,5.05,"muted")
line(s,6.00,5.05,1.50,5.05,"muted")
line(s,1.50,5.05,1.50,3.88,"muted",True)
txt(s,2.44,5.23,3.26,.29,"Event completes",15,"muted",False,"center")
line(s,3.75,3.17,3.75,2.45,"muted")
line(s,3.75,2.45,1.50,2.45,"muted")
line(s,1.50,2.45,1.50,3.17,"muted",True)
txt(s,1.85,2.15,1.62,.28,"Preemption",14,"muted",False,"center")
side(s,[("Ready","Eligible for CPU time."),("Blocked","Waiting for an event, such as I/O completion."),("Context switch","Save the current execution state and restore another.")])
cue(s,"The three-state model is simplified; real kernels use additional states.")

table("CPU scheduling trade-offs","Schedulers balance latency, throughput, fairness and policy constraints.",
["POLICY","SELECTION RULE","TRADE-OFF"],[
("FCFS","First arrival runs first","Long jobs delay short jobs"),
("SJF / SRTF","Shortest job / remaining time","Needs duration estimates"),
("Round robin","Rotate using a time quantum","Short quantum adds overhead"),
("Priority","Prefer higher-priority work","Low priority may starve")],
"Turnaround is completion minus arrival; response is first run minus arrival.")

s=page("Concept anatomy","Round robin: a worked schedule","Three jobs arrive at time 0; quantum = 2; no switch overhead.")
txt(s,M,2.40,6.25,.33,"CPU BURSTS: A = 5, B = 3, C = 1",15,"blue",True)
segments=[("A",0,2),("B",2,4),("C",4,5),("A",5,7),("B",7,8),("A",8,9)]
for i,(k,a,b) in enumerate(segments):
    x=M+a*.68;w=(b-a)*.68
    box(s,x,3.18,w-.04,.71,k,"teal" if k=="C" else "blue",17)
    txt(s,x,4.05,.40,.26,str(a),14,"muted")
txt(s,M+9*.68-.12,4.05,.30,.26,"9",14,"muted")
txt(s,M,4.83,6.20,.70,"Completion: A = 9, B = 8, C = 5",19,"teal",True)
side(s,[("Quantum","At most two time units per turn."),("Response","A = 0, B = 2, C = 4."),("Trade-off","Responsive sharing can increase switch costs.")])
cue(s,"Use an explicit arrival order, quantum and overhead assumption.")

s=page("Concept anatomy","Paging translates virtual addresses","Fixed-size virtual pages map to physical frames through page tables.")
box(s,M,2.46,3.05,.65,"Page 3","blue",20)
box(s,3.82,2.46,3.05,.65,"Offset 42","teal",20)
line(s,2.175,3.11,2.175,3.70,"muted",True)
box(s,M,3.70,3.05,.64,"Frame 7","blue",20)
line(s,5.345,3.11,5.345,3.70,"muted",True)
box(s,3.82,3.70,3.05,.64,"Offset 42","teal",20)
txt(s,M,4.84,6.20,.40,"Physical address = 7 × 4096 + 42",19,"ink",True)
txt(s,M,5.37,6.20,.34,"= 28,714 bytes",19,"teal",True)
side(s,[("Page size","4 KiB = 4096 bytes in this example."),("Page table","Maps virtual page numbers to frames and permissions."),("TLB","Caches recent address translations.")])
cue(s,"Paging preserves the offset; frame mappings need not be contiguous.")

table("Virtual memory and faults","A virtual address space can contain mapped, unmapped and non-resident pages.",
["EVENT","MECHANISM","CONSEQUENCE"],[
("TLB miss","Consult translation structures","Not necessarily a page fault"),
("Page fault","Access needs OS handling","May load, allocate or reject"),
("Replacement","Reclaim a resident frame","Dirty data may need write-back"),
("Protection fault","Access violates permissions","Reject or handle per OS policy")],
"Virtual memory provides isolation and flexible mappings, not unlimited RAM.")

s=page("Code and implementation","Files and descriptors","A file system maps persistent names and data to storage abstractions.")
code(s,'fd = os.open(path, os.O_RDONLY)\ntry:\n    data = os.read(fd, 1024)\nfinally:\n    os.close(fd)',"PYTHON / POSIX-STYLE FILE API",16)
side(s,[("Descriptor","A process-local handle to an open file description."),("Read","Returns up to the requested byte count; may return fewer."),("Persistence","A successful buffered write need not be durable yet.")])
cue(s,"Check return values and errors; close resources even when operations fail.")

s=page("Process and lifecycle","Device I/O: polling, interrupts, DMA","The OS and device cooperate to transfer data and signal completion.")
for i,(a,b) in enumerate([("CPU / driver","Configure operation"),("Device","Transfer using DMA"),("RAM","Data buffer")]):
    x=M+i*2.11
    box(s,x,2.73,1.94,.66,a,"teal" if i==2 else "blue",16)
    txt(s,x,3.62,1.94,.78,b,16,"ink",False,"center")
    if i<2:line(s,x+1.94,3.06,x+2.11,3.06,"muted",True)
txt(s,M,4.96,6.15,.61,"Device signals completion to CPU",18,"teal",True)
side(s,[("Polling","CPU repeatedly checks device status."),("Interrupt","Device signals an event for CPU handling."),("DMA","Transfers data without CPU copying each item; setup is still required.")])
cue(s,"Interrupts and DMA can be combined; neither implies zero CPU overhead.")

s=page("Code and implementation","Synchronisation prevents lost updates","A shared read-modify-write operation can interleave with another thread.")
code(s,'import threading\nlock = threading.Lock()\ncount = 0\n\ndef increment():\n    global count\n    with lock:\n        count += 1',"PYTHON / MUTEX",17)
side(s,[("Race condition","Result depends on an uncontrolled execution order."),("Critical section","Protect the shared update with the same lock."),("Other primitives","Semaphores count permits; condition waits recheck a predicate.")])
cue(s,"A lock protects an invariant only if all relevant accesses obey it.")

s=page("Architecture map","Deadlock: a circular wait","Threads can remain blocked while each holds a resource the other needs.")
box(s,M,2.65,2.55,.73,"Thread A","blue",19)
box(s,4.35,2.65,2.55,.73,"Thread B","blue",19)
box(s,M,4.53,2.55,.73,"Lock 1","teal",19)
box(s,4.35,4.53,2.55,.73,"Lock 2","teal",19)
line(s,1.925,4.53,1.925,3.38,"muted",True)
line(s,5.625,4.53,5.625,3.38,"muted",True)
line(s,3.20,3.02,4.35,4.89,"amber",True)
line(s,4.35,3.02,3.20,4.89,"amber",True)
txt(s,M,5.60,6.20,.35,"Lock → thread: held; thread → lock: waits",15,"muted")
side(s,[("Conditions","Mutual exclusion, hold-and-wait, no preemption and circular wait."),("Prevention","Acquire shared locks in a consistent global order."),("Recovery","Detect cycles where applicable; abort or recover safely.")])
cue(s,"Deadlock differs from starvation and livelock.")

table("Virtualisation and isolation","Different abstraction boundaries support different deployment trade-offs.",
["MODEL","ISOLATION BOUNDARY","TRADE-OFF"],[
("Process","OS address space and permissions","Shares host kernel"),
("Container","OS-level isolation and limits","Shares host kernel"),
("Virtual machine","Guest OS over virtual hardware","Extra guest resources"),
("Hypervisor","Manages virtual machine execution","Hardware and policy dependent")],
"Choose isolation according to threat model, compatibility and overhead.")

table("Real-time constraints and priorities","Correctness can depend on meeting deadlines, not simply on average speed.",
["CONCEPT","MEANING","EXAMPLE"],[
("Hard real-time","Missing a deadline is unacceptable","Critical control system"),
("Soft real-time","Late results lose value","Interactive media"),
("Priority inversion","High priority waits on lower priority","Shared lock dependency"),
("Mitigation","Bound blocking and execution time","Priority inheritance")],
"Analyse worst-case latency and deadlines; a fast average is not a guarantee.")

def rr(bursts,quantum):
    q=deque(bursts);t=0;out=[];done={}
    while q:
        name,left=q.popleft();run=min(left,quantum)
        out.append((name,t,t+run));t+=run
        if left>run:q.append((name,left-run))
        else:done[name]=t
    return out,done
def self_test():
    assert rr([("A",5),("B",3),("C",1)],2)==([("A",0,2),("B",2,4),("C",4,5),("A",5,7),("B",7,8),("A",8,9)],{"C":5,"B":8,"A":9})
    assert divmod(3*4096+42,4096)==(3,42) and 7*4096+42==28714
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/"sample";path.write_bytes(b"data")
        fd=os.open(path,os.O_RDONLY)
        try:assert os.read(fd,1024)==b"data" and os.read(fd,1024)==b""
        finally:os.close(fd)
        if platform.machine() not in ("x86_64","AMD64") or sys.platform!="linux":
            raise RuntimeError("Assembly test requires x86-64 Linux System V")
        asm=Path(d)/"add.s";c=Path(d)/"check.c";exe=Path(d)/"check"
        asm.write_text(".intel_syntax noprefix\n.text\n.globl add_two\nadd_two:\n mov eax, edi\n add eax, esi\n ret\n.section .note.GNU-stack,\"\",@progbits\n")
        c.write_text("extern int add_two(int,int); int main(void){return add_two(2,3)==5 && add_two(-4,1)==-3 ? 0:1;}\n")
        subprocess.run(["cc",str(asm),str(c),"-o",str(exe)],check=True)
        subprocess.run([str(exe)],check=True)
    lock=threading.Lock();count=0
    def worker():
        nonlocal count
        for _ in range(1000):
            with lock:count+=1
    ts=[threading.Thread(target=worker) for _ in range(4)]
    for t in ts:t.start()
    for t in ts:t.join()
    assert count==4000
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Computer-Organisation-and-Operating-Systems-v2.pptx"))
    print("Native x86-64 assembly, round robin, paging arithmetic, file API and mutex assertions passed;",len(D.p.slides),"slides")
