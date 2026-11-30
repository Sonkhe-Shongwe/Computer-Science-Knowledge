"""Y1-06: mathematics and statistics reference using approved RC2."""
import sys, math, statistics as st
from pathlib import Path
from decimal import Decimal
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *

D=Deck("Y1-06 / MATH & STATS","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body,kind="Principle"):banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.35,w,.85,body,size)
def box(s,x,y,w,h,label,accent="blue",size=21):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.09,y+.05,w-.18,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def table(s,headers,rows,xs,ws,step=.84,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.24,w-.14,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.88+i*step
        line(s,xs[0],y-.16,W-M,y-.16)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):
            txt(s,x,y,w-.16,step-.16,v,size,"ink" if j<len(row)-1 else "teal",j==0)
def dot(s,x,y,r=.05,colour="blue"):
    a=s.shapes.add_shape(MSO_SHAPE.OVAL,I(x-r),I(y-r),I(2*r),I(2*r))
    a.fill.solid();a.fill.fore_color.rgb=rgb(colour);a.line.fill.background();flat(a)

s=page("Concept anatomy","Vectors and dot products","A vector is an ordered list of components; it can represent a point, direction or features.")
ox,oy=1.25,5.20
line(s,ox,oy,5.94,oy,"muted",True);line(s,ox,oy,ox,2.37,"muted",True)
for i in range(1,5):
    x=ox+i*.94;line(s,x,oy-.05,x,oy+.05,"muted");txt(s,x-.17,oy+.16,.34,.28,str(i),14,"muted",False,"center")
for i in range(1,3):
    y=oy-i*1.02;line(s,ox-.05,y,ox+.05,y,"muted");txt(s,ox-.48,y-.12,.30,.28,str(i),14,"muted",False,"right")
line(s,ox,oy,ox+3*.94,oy-2*1.02,"blue",True)
line(s,ox+3*.94,oy-2*1.02,ox+3*.94,oy,"line",dashed=True)
line(s,ox,oy-2*1.02,ox+3*.94,oy-2*1.02,"line",dashed=True)
txt(s,4.25,2.86,1.65,.36,"v = (3, 2)",18,"blue",True)
block(s,6.73,2.38,5.94,"Magnitude","Length of v = sqrt(3² + 2²) = sqrt(13).")
block(s,6.73,3.60,5.94,"Dot product","(3, 2) dot (1, 4) = 3 + 8 = 11.")
block(s,6.73,4.82,5.94,"Use","Feature vectors, similarity, geometry and weighted scores.","teal")
cue(s,"Cosine similarity = dot product / product of lengths (for non-zero vectors).")

s=page("Concept anatomy","Matrices and linear transformations","A matrix stores rows and columns; multiplication combines linear mappings.")
box(s,M,2.35,3.18,1.35,"[ 2   0 ]\n[ 0   3 ]","blue",22)
txt(s,4.01,2.79,.47,.45,"×",28,"muted",True,"center")
box(s,4.56,2.35,2.14,1.35,"[ 1 ]\n[ 2 ]","ink",22)
txt(s,6.87,2.79,.50,.45,"=",28,"muted",True,"center")
box(s,7.58,2.35,2.52,1.35,"[ 2 ]\n[ 6 ]","teal",22)
txt(s,10.31,2.60,2.36,.85,"Scale x by 2\nScale y by 3",18,"muted")
block(s,M,4.35,5.75,"Multiplication rule","Each output entry is a row dot a column. Inner dimensions must match.")
block(s,6.89,4.35,5.78,"Dimensions","(m × n) times (n × p) produces an (m × p) matrix.","teal")
cue(s,"Matrix multiplication is generally not commutative; A times B may differ from B times A.")

s=page("Concept anatomy","Derivatives and rates of change","A derivative describes the instantaneous rate of change of a function.")
x0,y0=1.02,5.46
line(s,x0,y0,6.05,y0,"muted",True);line(s,x0,y0,x0,2.38,"muted",True)
def xy(x,y):return x0+x*2.0,y0-y*.66
for i in range(1,41):
    a=(i-1)*.05;b=i*.05
    line(s,*xy(a,a*a),*xy(b,b*b),"blue")
line(s,*xy(.50,0),*xy(1.85,2.70),"teal")
# Tangent at x=1: y=2x-1, starting at the horizontal axis.
dot(s,*xy(1,1),.07,"ink")
txt(s,3.35,5.00,2.60,.37,"Slope at x = 1: 2",17,"teal",True)
txt(s,2.10,2.80,1.5,.32,"f(x) = x²",18,"blue",True)
txt(s,5.73,5.57,.30,.27,"x",15,"muted")
block(s,6.73,2.35,5.94,"Example","For f(x) = x², f'(x) = 2x; at x = 1 the slope is 2.")
block(s,6.73,3.59,5.94,"Meaning","A positive derivative at a point gives an upward tangent there.")
block(s,6.73,4.83,5.94,"Use","Rates of change, sensitivity and optimisation.","teal")
cue(s,"A derivative is local information, not the total change over an interval.")

s=page("Concept anatomy","Integrals and accumulation","A definite integral accumulates a rate over an interval.")
x0,y0=1.00,5.37
line(s,x0,y0,6.03,y0,"muted",True);line(s,x0,y0,x0,2.32,"muted",True)
for i in range(8):
    x=i*.25;mid=x+.125
    rect(s,x0+x*2.2,y0-mid*1.25,.55,mid*1.25,"tealTint","teal")
line(s,x0,y0,x0+4.4,y0-2.5,"blue")
txt(s,5.50,2.63,.70,.30,"y = x",17,"blue",True)
txt(s,x0-.12,5.52,.40,.28,"0",15,"muted")
txt(s,5.22,5.52,.40,.28,"2",15,"muted")
block(s,6.73,2.35,5.94,"Example","Area under y = x from 0 to 2 is 2 square units.")
block(s,6.73,3.60,5.94,"Accumulation","Integral of a rate gives total change, e.g. displacement from velocity.")
block(s,6.73,4.85,5.94,"Numerical methods","Approximate areas with small intervals when exact formulas are impractical.","teal",18)
cue(s,"A definite integral gives signed area; the illustrated function is non-negative.")

s=page("Process and lifecycle","Gradients and optimisation","A gradient collects partial derivatives and points towards steepest local increase.")
box(s,M,2.38,5.60,1.03,"Loss: L(w) = (w - 3)²","ink",24)
txt(s,M,3.73,5.60,.48,"Gradient: dL/dw = 2(w - 3)",22,"blue",True)
txt(s,M,4.49,5.60,.48,"Update: w = w - 0.1 × gradient",20,"ink")
for i,(a,b) in enumerate([("0.00","Start"),("0.60","Step 1"),("1.08","Step 2")]):
    x=6.77+i*1.98
    box(s,x,2.80,1.66,.78,a,"blue" if i<2 else "teal",23)
    txt(s,x,3.79,1.66,.36,b,17,"muted",False,"center")
    if i<2:line(s,x+1.66,3.19,x+1.98,3.19,"muted",True)
block(s,6.77,4.58,5.90,"Learning rate","Too large may overshoot; too small can converge slowly.","amber",18)
cue(s,"Gradient descent can lower loss without guaranteeing a global minimum.")

s=page("Technical comparison","Numerical precision and stability","Computers approximate many real numbers; rounding errors can accumulate.")
table(s,["ISSUE","EXAMPLE","PRACTICE"],[
("Representation","0.1 + 0.2 may differ from 0.3","Use suitable tolerance for float comparisons"),
("Cancellation","Subtract nearly equal values","Rearrange unstable formulas"),
("Exact decimal","Currency and fixed scales","Use decimal or integer cents")],
[M,3.60,8.05],[2.82,4.27,4.62],step=1.04,size=18)
cue(s,"Precision is limited by representation; more digits do not necessarily mean greater accuracy.")

s=page("Concept anatomy","Describe a dataset","Centre and spread answer different questions about observations.")
txt(s,M,2.35,12,.48,"Data:  2,  4,  4,  6,  9",28,"ink",True)
for i,(a,b,c) in enumerate([("Mean","5","Arithmetic average"),("Median","4","Middle ordered value"),("Range","7","Maximum minus minimum")]):
    x=M+i*4.15
    txt(s,x,3.25,3.8,.31,a.upper(),15,"blue",True)
    txt(s,x,3.72,3.8,.65,b,36,"ink",True)
    txt(s,x,4.49,3.8,.50,c,18,"muted")
    if i<2:line(s,x+3.90,3.25,x+3.90,5.03)
txt(s,M,5.47,12,.40,"Population variance = 5.6; population standard deviation = sqrt(5.6).",19,"teal",True)
cue(s,"The median is less sensitive to extreme values; standard deviation measures spread.")

s=page("Concept anatomy","Probability and conditional events","Probability quantifies uncertainty under a stated model.")
block(s,M,2.30,5.65,"Probability","P(A) = favourable outcomes / total outcomes for equally likely outcomes.")
block(s,M,3.56,5.65,"Conditional probability","P(A given B) = P(A and B) / P(B), if P(B) > 0.")
block(s,M,4.82,5.65,"Independence","P(A and B) = P(A) × P(B) when A and B are independent.","teal",18)
box(s,6.87,2.34,5.80,.79,"100 orders","ink",22)
line(s,9.77,3.13,9.77,3.46,"muted",True)
box(s,7.46,3.46,4.62,.72,"20 late orders","blue",22)
line(s,9.77,4.18,9.77,4.51,"muted",True)
box(s,7.75,4.51,4.04,.72,"5 late and damaged","teal",20)
txt(s,6.87,5.47,5.80,.39,"Observed fraction: 5/20 = 0.25",19,"ink",True,"center")
cue(s,"Conditional probabilities depend on the conditioning event; reverse conditions can differ.")

s=page("Technical comparison","Probability distributions","A distribution describes possible values and their probabilities or density.")
table(s,["DISTRIBUTION","WHEN USEFUL","PARAMETERS"],[
("Bernoulli","One binary trial","Success probability p"),
("Binomial","Successes in n independent trials","n and common p"),
("Normal","Continuous bell-shaped model","Mean and standard deviation"),
("Poisson","Event counts in a fixed interval","Mean event count (rate × time)")],
[M,3.43,8.47],[2.65,4.82,4.20],step=.82,size=18)
cue(s,"Check model assumptions: real data need not follow a convenient named distribution.")

s=page("Process and lifecycle","Populations and samples","A sample provides evidence about a population, not a perfect copy of it.")
box(s,M,2.48,4.70,1.10,"Population","ink",24)
line(s,5.35,3.03,6.65,3.03,"muted",True)
box(s,6.65,2.48,3.05,1.10,"Sample","blue",24)
line(s,9.70,3.03,10.31,3.03,"muted",True)
box(s,10.31,2.48,2.36,1.10,"Estimate","teal",22)
block(s,M,4.29,5.75,"Sampling error","Random samples vary; larger independent samples reduce standard error.")
block(s,6.89,4.29,5.78,"Selection bias","Unrepresentative selection can distort estimates even with large samples.","amber")
cue(s,"Random sampling supports generalisation; random assignment supports causal comparison.")

s=page("Concept anatomy","Confidence intervals","A confidence interval reflects sampling uncertainty under a specified model.")
txt(s,M,2.32,12,.50,"Example:  sample mean = 50     |     standard error = 2",25,"ink",True)
x0=1.30;scale=1.10
line(s,x0,4.04,x0+10*scale,4.04,"muted")
for i in range(11):
    x=x0+i*scale;line(s,x,3.97,x,4.11,"muted");txt(s,x-.24,4.23,.48,.28,str(45+i),14,"muted",False,"center")
a=x0+1.08*scale;b=x0+8.92*scale
line(s,a,3.63,b,3.63,"teal");line(s,a,3.47,a,3.79,"teal");line(s,b,3.47,b,3.79,"teal")
dot(s,x0+5*scale,3.63,.08,"ink")
txt(s,M,5.12,12,.47,"Approximate 95% interval: 50 ± 1.96 × 2 = [46.08, 53.92]",23,"teal",True)
cue(s,"Under the assumptions, about 95% of repeated intervals cover the true parameter.")

s=page("Decision reference","Hypothesis testing","Compare observed evidence against a specified null model.")
for i,(a,b,c) in enumerate([
("Null hypothesis","Example H0: no difference","Define before testing."),
("P-value","Chance of a test statistic at least as extreme under H0","Not the probability H0 is true."),
("Decision","If p <= chosen alpha, reject H0","Otherwise fail to reject."),
("Interpretation","Report effect size and uncertainty","Statistical significance is not business value.")
]):
    y=2.28+i*.94
    txt(s,M,y,2.72,.42,a,20,"blue",True)
    txt(s,3.57,y,4.80,.72,b,18)
    txt(s,8.62,y,4.05,.72,c,18,"teal")
    if i<3:line(s,M,y+.80,W-M,y+.80)
cue(s,"Type I error: false rejection. Type II error: failing to reject a false null.","Interview")

s=page("Concept anatomy","Correlation and regression","Correlation measures linear association; regression models a response from predictors.")
ox,oy=1.08,5.41
line(s,ox,oy,6.18,oy,"muted",True);line(s,ox,oy,ox,2.35,"muted",True)
pts=[(1,1.1),(2,1.7),(3,2.4),(4,2.6),(5,3.5),(6,3.9),(7,4.0),(8,4.9)]
def plot(x,y):return ox+x*.57,oy-y*.53
fit=st.linear_regression([x for x,y in pts],[y for x,y in pts])
line(s,*plot(.5,fit.intercept+.5*fit.slope),*plot(8.5,fit.intercept+8.5*fit.slope),"teal")
for x,y in pts:dot(s,*plot(x,y),.07)
txt(s,1.16,2.39,1.6,.28,"Response",15,"muted")
txt(s,4.60,5.58,1.55,.28,"Predictor",15,"muted")
block(s,6.73,2.34,5.94,"Pearson r","Ranges from -1 to +1 when defined; measures linear association.")
block(s,6.73,3.58,5.94,"Linear regression","Fit a line to predict y from x; residual = observed minus predicted.")
block(s,6.73,4.82,5.94,"Caution","Confounding, outliers and non-linear patterns can mislead.","amber")
cue(s,"Correlation does not establish causation; check assumptions and residuals.","Interview")

def self_test():
    assert math.sqrt(13)>3 and 3*1+2*4==11
    A=((2,0),(0,3));v=(1,2);assert tuple(sum(a*b for a,b in zip(row,v)) for row in A)==(2,6)
    w=.0
    w=w-.1*2*(w-3);assert math.isclose(w,.6)
    w=w-.1*2*(w-3);assert math.isclose(w,1.08)
    assert Decimal("0.1")+Decimal("0.2")==Decimal("0.3")
    data=[2,4,4,6,9]
    assert st.mean(data)==5 and st.median(data)==4 and max(data)-min(data)==7
    assert math.isclose(st.pvariance(data),5.6)
    assert 5/20==.25
    assert math.isclose(50-1.96*2,46.08) and math.isclose(50+1.96*2,53.92)
    assert st.correlation([x for x,y in pts],[y for x,y in pts])>.95
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Mathematics-and-Statistics-v2.pptx"))
    print("Representative linear algebra, optimisation and statistics checks passed;",len(D.p.slides),"slides")
