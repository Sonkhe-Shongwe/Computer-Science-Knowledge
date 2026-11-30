"""Y1-04: Computer Systems Fundamentals, approved RC2 visual framework."""
import sys, struct
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *

D=Deck("Y1-04 / SYSTEMS","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body,kind="Principle"):banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.84,body,size)
def box(s,x,y,w,h,label,accent="blue",size=19):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.09,y+.05,w-.18,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def table(s,headers,rows,xs,ws,top=2.27,step=.78,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,top,w-.12,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=top+.62+i*step
        line(s,xs[0],y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):txt(s,x,y,w-.14,step-.18,str(v),size,"ink" if j<len(row)-1 else "teal",j==0)

s=page("Concept anatomy","The computer system","Hardware executes instructions; software specifies what the hardware should do.")
for x,w,t,ac in [(M,2.2,"Input","blue"),(4.02,5.05,"CPU + main memory","ink"),(10.25,2.42,"Output","teal")]:
    box(s,x,2.64,w,.95,t,ac,21)
line(s,2.85,3.115,4.02,3.115,"muted",True)
line(s,9.07,3.115,10.25,3.115,"muted",True)
box(s,4.02,4.65,5.05,.81,"Persistent storage","blue",20)
line(s,6.33,3.59,6.33,4.65,"muted",True);line(s,6.75,4.65,6.75,3.59,"muted",True)
txt(s,M,4.78,2.82,.64,"Keyboard, sensor, network",18,"muted")
txt(s,10.25,4.78,2.42,.64,"Display, file, network",18,"muted")
cue(s,"A program needs computation, data, memory and input/output to produce useful results.")

s=page("Concept anatomy","Binary and hexadecimal","Binary uses base 2; hexadecimal uses base 16 and compactly represents bits.")
bits=[0,0,1,0,1,0,1,0]
for i,(b,v) in enumerate(zip(bits,[128,64,32,16,8,4,2,1])):
    x=M+i*.81
    txt(s,x,2.33,.70,.28,str(v),15,"muted",False,"center")
    box(s,x,2.79,.70,.66,str(b),"blue" if b else "ink",24)
txt(s,M,3.80,6.5,.50,"32 + 8 + 2 = 42",25,"teal",True)
block(s,M,4.77,6.35,"Units","1 byte = 8 bits; 1 KiB = 1,024 bytes.",size=18)
block(s,7.52,2.38,5.12,"Hexadecimal","Each hex digit represents four bits.")
box(s,7.52,3.52,2.32,.75,"0010 = 2","blue",19)
box(s,10.18,3.52,2.49,.75,"1010 = A","teal",19)
txt(s,7.52,4.70,5.15,.56,"42 = 0x2A = 0b00101010",21,"ink",True)
cue(s,"Hex is useful for memory addresses, masks and debugging; it does not change the value.")

s=page("Technical comparison","Integer representation","A fixed number of bits limits the values that can be represented.")
table(s,["8-BIT FORMAT","RANGE","EXAMPLE"],[
("Unsigned","0 to 255","11111111 = 255"),
("Two's complement","-128 to 127","11111111 = -1"),
("Unsigned wrap","Modulo 256","255 + 1 wraps to 0")],
[M,4.02,8.18],[3.20,3.85,4.49],step=1.0,size=20)
txt(s,M,5.52,12,.36,"Signed overflow behaviour depends on the language; C++ signed overflow is undefined.",17,"muted")
cue(s,"Check bit width, signedness and overflow rules before interpreting raw data.","Interview")

s=page("Concept anatomy","Floating-point representation","IEEE 754 binary32 encodes sign, exponent and fraction in 32 bits.")
for x,w,label,ac in [(M,1.58,"SIGN\n1 bit","ink"),(2.45,3.20,"EXPONENT\n8 bits","blue"),(5.88,6.79,"FRACTION\n23 bits","teal")]:
    box(s,x,2.43,w,1.05,label,ac,19)
txt(s,M,3.89,12,.55,"1.5 = 1.1 in binary = 0x3FC00000 (binary32)",25,"ink",True)
block(s,M,4.83,5.75,"Precision","Some decimal fractions, such as 0.1, are not exact in binary.")
block(s,6.89,4.83,5.78,"Special values","Infinity, NaN, signed zero and subnormal values.","teal")
cue(s,"Use decimal or fixed-point arithmetic when exact decimal amounts are required.")

s=page("Technical comparison","Data is represented as bits","Interpretation depends on encoding, data type and the agreed format.")
table(s,["DATA","REPRESENTATION","EXAMPLE"],[
("Text","Unicode code points; UTF-8 bytes","A = U+0041 = 0x41"),
("Image","Pixels and channel values","RGB: 3 x 8 bits per pixel"),
("Audio","Sample values over time","PCM: sample rate and bit depth"),
("Boolean","Two logical values","0 or 1 in a bit model")],
[M,3.32,8.0],[2.50,4.48,4.67],step=.81,size=18)
cue(s,"A bit pattern has no inherent meaning without a representation convention.")

s=page("Technical comparison","Digital logic and gates","Logic gates implement Boolean functions in hardware.")
table(s,["A","B","AND","OR","XOR","NOT A"],[
("0","0","0","0","0","1"),("0","1","0","1","1","1"),
("1","0","0","1","1","0"),("1","1","1","1","0","0")],
[M,1.60,2.55,4.85,7.1,9.6],[.95,.95,2.30,2.25,2.5,3.07],step=.73,size=20)
txt(s,M,5.48,12,.42,"Combinational logic computes outputs; sequential logic also retains state.",18,"muted")
cue(s,"A half adder uses XOR for the sum bit and AND for the carry bit.")

s=page("Architecture map","Inside the processor","A simplified CPU contains control logic, execution units and registers.")
rect(s,M,2.24,7.10,3.62,"white","line",1)
txt(s,M+.22,2.44,6.60,.31,"CPU / CONCEPTUAL VIEW",15,"blue",True)
box(s,1.0,3.00,2.72,.75,"Control unit","blue",18)
box(s,4.55,3.00,2.72,.75,"ALU","teal",20)
line(s,3.72,3.375,4.55,3.375,"muted",True)
box(s,1.0,4.54,6.27,.70,"Registers (PC, operands, results)","ink",18)
line(s,2.36,3.75,2.36,4.54,"muted",True)
line(s,5.91,3.75,5.91,4.54,"muted",True)
block(s,8.15,2.34,4.52,"Control","Coordinates instruction execution.",size=18)
block(s,8.15,3.56,4.52,"ALU","Performs arithmetic and logic.",size=18)
block(s,8.15,4.78,4.52,"Registers","Small, fast CPU state and operands.","teal",18)
cue(s,"The program counter (PC) tracks the instruction position; real CPUs are more complex.")

s=page("Process and lifecycle","The instruction cycle","Fetch, decode and execute is a conceptual model of instruction processing.")
for i,(a,b) in enumerate([("Fetch","Read instruction"),("Decode","Identify operation"),("Execute","Compute or access"),("Complete","Commit result")]):
    x=M+i*3.12
    txt(s,x,2.30,2.75,.48,str(i+1).zfill(2),28,"blue",True)
    node(s,x,2.95,2.75,1.39,a,b,"teal" if i==3 else "blue")
    if i<3:line(s,x+2.75,3.64,x+3.12,3.64,"muted",True)
block(s,M,4.81,5.75,"Example","ADD R1, R2: read operands, add, write result.",size=18)
block(s,6.89,4.81,5.78,"Reality","Pipelined CPUs overlap stages; branches change the instruction stream.","teal",18)
cue(s,"The instruction set architecture defines visible operations; implementation can vary.")

s=page("Architecture map","Memory hierarchy","Smaller, faster storage is placed closer to the CPU to exploit locality.")
for i,(a,w,ac) in enumerate([("Registers",2.6,"ink"),("Cache (L1/L2/L3)",4.2,"blue"),("Main memory (RAM)",5.8,"blue"),("SSD / HDD storage",7.1,"teal")]):
    x=M+(7.1-w)/2;y=2.24+i*.86
    box(s,x,y,w,.66,a,ac,18)
block(s,8.24,2.35,4.43,"Temporal locality","Recently accessed data may be reused.",size=18)
block(s,8.24,3.57,4.43,"Spatial locality","Nearby addresses may be accessed next.",size=18)
block(s,8.24,4.79,4.43,"Trade-off","Lower levels offer more capacity but generally higher latency.","amber",18)
cue(s,"Cache hits avoid slower accesses; cache misses require fetching from a lower level.")

s=page("Technical comparison","Memory and persistent storage","Volatility, latency and access patterns determine the right storage layer.")
table(s,["LAYER","KEY PROPERTY","USE"],[
("RAM","Volatile working memory","Active programs and data"),
("SSD","Non-volatile; flash storage","Fast persistent files"),
("HDD","Non-volatile; mechanical disks","Large capacity; sequential I/O"),
("Backup","Separate recoverable copy","Recovery after loss or corruption")],
[M,3.68,8.05],[2.90,4.17,4.62],step=.80,size=18)
cue(s,"RAM is not a replacement for persistent storage, and storage is not a backup.")

s=page("Process and lifecycle","Input/output and interrupts","Devices exchange data with the CPU and memory through controllers.")
for x,t,ac in [(M,"Device","blue"),(3.77,"Controller","blue"),(6.90,"CPU / handler","ink"),(10.03,"Application","teal")]:
    box(s,x,2.56,2.65,.82,t,ac,18)
for x in [M,3.77,6.90]:line(s,x+2.65,2.97,x+3.12,2.97,"muted",True)
txt(s,M,3.70,12,.39,"Conceptual notification path: device event to software response",18,"muted")
block(s,M,4.63,5.75,"Polling","Software repeatedly checks device state.")
block(s,6.89,4.63,5.78,"Interrupt","A signal requests CPU attention; a handler services the event.","teal")
cue(s,"DMA can transfer blocks between a device and memory without CPU copying each byte.")

s=page("Decision reference","Performance and energy","Measure the workload rather than choosing hardware by a single specification.")
table(s,["METRIC","WHAT IT MEASURES","WHY IT MATTERS"],[
("Latency","Time for one operation","Response time"),
("Throughput","Work completed per unit time","Batch or service capacity"),
("CPU time","Instruction count x CPI / clock rate","Compute cost"),
("Energy","Average power x elapsed time","Battery life and operating cost")],
[M,3.62,8.52],[2.86,4.70,4.15],step=.82,size=18)
cue(s,"Clock speed alone is not performance; memory, I/O and parallelism can dominate.","Interview")

def self_test():
    assert int("00101010",2)==42==int("2A",16)
    assert int.from_bytes(b"\xff","big",signed=True)==-1
    assert (255+1)%256==0
    assert struct.pack(">f",1.5).hex()=="3fc00000"
    assert "A".encode("utf-8")==b"\x41"
    for a in (0,1):
        for b in (0,1):
            assert (a^b)+2*(a&b)==a+b
    assert 1_000_000*2/2_000_000_000==.001
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Computer-Systems-Fundamentals.pptx"))
    print("Binary, encoding, floating-point, gate and CPU-time examples checked;",len(D.p.slides),"slides")
