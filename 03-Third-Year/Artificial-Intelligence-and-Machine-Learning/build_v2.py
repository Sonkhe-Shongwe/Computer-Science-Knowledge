"""Y3-10 quick reference; approved RC2 framework."""
import sys, math
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-10 / AI & ML','CS KNOWLEDGE / YEAR 03')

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

pair('Foundations','AI is broader than machine learning','Artificial intelligence builds systems that perform tasks requiring intelligent behaviour.',
    ('Classical AI',[('Knowledge','Represent facts, rules and states.'),('Reasoning','Derive conclusions from representations.'),('Search','Explore possible actions or solutions.')]),
    ('Machine learning',[('Learning','Estimate patterns from examples.'),('Inference','Apply a learned model to new inputs.'),('Evaluation','Measure generalisation on unseen data.')]),
    'Choose rules, search or learning based on the problem; many systems combine them.')

s=D.page('Search','Explore a state space','A search algorithm selects which reachable state to explore next.')
box(s,5.02,2.27,3.28,1.10,'Start S','Initial state','ink')
for x,t,d in [(M,'A','Cost 1'),(9.41,'B','Cost 2')]:
    box(s,x,3.88,3.28,1.10,t,d,'blue')
    line(s,6.66,3.37,x+1.64,3.88,'muted',True)
box(s,5.02,4.66,3.28,1.10,'Goal G','Via A or B','teal')
line(s,3.93,4.43,5.02,5.21,'muted',True)
line(s,9.41,4.43,8.30,5.21,'muted',True)
txt(s,4.12,5.26,.68,.30,'+ 4',15,'muted',False,'center')
txt(s,8.52,5.26,.68,.30,'+ 1',15,'muted',False,'center')
banner(s,'Decision','Path via B costs 3; via A costs 5. Cheapest path need not be explored first.')

pair('Search','Choose a search strategy','Search methods trade memory, speed and guarantees under stated assumptions.',
    ('Uninformed',[('BFS','Explore by depth; shortest path for equal costs.'),('DFS','Follow a branch; may miss shortest solutions.'),('Uniform cost','Expand lowest path cost; nonnegative costs.')]),
    ('Informed',[('Greedy','Expand by estimated remaining cost h(n).'),('A*','Expand f(n) = g(n) + h(n); g is cost so far.'),('Guarantee','Optimal with suitable admissibility and reopening.')]),
    'A consistent heuristic supports optimal A* graph search without reopening closed nodes.')

pair('Reasoning','Represent knowledge and infer facts','Explicit symbols and rules make some kinds of reasoning inspectable.',
    ('Representation',[('Fact','Order 101 has been paid.'),('Rule','Paid AND in stock implies ready.'),('Structure','Graphs connect entities and relations.')]),
    ('Inference',[('Deduction','Derive ready if both premises hold.'),('Uncertainty','Use probabilities for uncertain beliefs.'),('Limit','Missing facts are not necessarily false.')]),
    'Reasoning quality depends on the representation, rules and assumptions.')

flow('Agents','Plan and act in an environment','An agent observes its environment, selects actions and may revise its plan.',
    [('Observe','Perceive state'),('Reason','Evaluate options'),('Act','Execute choice'),('Feedback','Update state')],
    [('Planning','Search for actions that reach a goal from the current state.'),('Limits','Uncertain observations and changing conditions require replanning.')],
    'Define goals, allowed actions, stopping conditions and safe human oversight.')

pair('Learning','Supervised and unsupervised learning','The training objective differs depending on the labels and task.',
    ('Supervised',[('Data','Examples with target labels or values.'),('Classification','Predict a discrete class.'),('Regression','Predict a numeric quantity.')]),
    ('Unsupervised',[('Data','Examples without target labels.'),('Clustering','Group similar observations.'),('Reduction','Represent data with fewer dimensions.')]),
    'Unsupervised patterns require interpretation; a cluster is not automatically a real class.')

s=D.page('Learning','Classification versus regression','The predicted quantity determines how the model is trained and evaluated.')
txt(s,M,2.25,5.65,.40,'Classification',24,'blue',True)
txt(s,6.85,2.25,5.65,.40,'Regression',24,'teal',True)
for i,(x,y) in enumerate([(1.43,4.02),(1.95,3.58),(2.38,4.25),(3.04,3.72),(4.05,3.22),(4.48,3.76),(4.90,2.98),(5.27,3.43)]):
    rect(s,x,y,.17,.17,'blue' if i<4 else 'teal')
line(s,3.62,2.99,3.62,4.75,'muted')
txt(s,M,5.10,5.65,.38,'Example: predict spam / not spam.',18,'muted',False,'center')
for x,y in [(7.55,4.65),(8.30,4.25),(9.02,4.42),(9.80,3.72),(10.62,3.50),(11.40,3.04)]:
    rect(s,x,y,.17,.17,'teal')
line(s,7.43,4.80,11.70,3.03,'blue')
txt(s,6.85,5.10,5.65,.38,'Example: predict delivery duration.',18,'muted',False,'center')
banner(s,'Decision','Use classification metrics for classes and regression metrics for numeric errors.')

flow('Evaluation','Separate training, validation and test','Keep final evaluation independent of model development.',
    [('Split data','Before fitting'),('Train','Fit parameters'),('Validate','Tune choices'),('Test','Final estimate')],
    [('Preprocessing','Fit imputers, scalers and encoders on training data only.'),('Splitting','Use time or group splits when random splits leak information.')],
    'Use cross-validation within development data; preserve a final untouched test set.')

s=D.page('Evaluation','Read a confusion matrix','Specify the positive class; different errors can have different costs.')
txt(s,4.0,2.18,6.10,.35,'PREDICTED CLASS',15,'blue',True,'center')
for x,t in [(4.0,'Positive'),(7.30,'Negative')]:txt(s,x,2.65,3.0,.35,t,18,'ink',True,'center')
for y,t in [(3.12,'Actual positive'),(4.30,'Actual negative')]:txt(s,M,y+.29,3.04,.35,t,18,'ink',True)
for x,y,t,d,a in [(4.0,3.12,'TP = 40','Correct positive','teal'),(7.30,3.12,'FN = 10','Missed positive','amber'),(4.0,4.30,'FP = 5','False alarm','amber'),(7.30,4.30,'TN = 45','Correct negative','teal')]:
    box(s,x,y,3.0,.99,t,d,a)
txt(s,M,5.62,W-2*M,.38,'Accuracy 85%   |   Precision 88.9%   |   Recall 80%   |   F1 84.2%',19,'ink',True)
banner(s,'Interview','Precision = TP / (TP + FP); recall = TP / (TP + FN).')

pair('Evaluation','Regression errors and baselines','Assess numeric predictions against an appropriate reference and use case.',
    ('Metrics',[('MAE','Mean absolute error; original target units.'),('RMSE','Root mean squared error; penalises large errors.'),('R squared','Fit relative to a mean baseline; can be negative.')]),
    ('Evaluation choices',[('Baseline','Compare against a simple plausible predictor.'),('Segments','Inspect errors for important subgroups.'),('Cost','Select a metric aligned with real decision costs.')]),
    'A better aggregate metric may still hide unacceptable errors in specific cases.')

pair('Generalisation','Overfitting and data leakage','A model can appear accurate during development yet fail in real use.',
    ('Overfitting',[('Cause','Learns noise or overly specific training patterns.'),('Signal','Training error low; validation error higher.'),('Mitigation','Regularisation, simpler models, more data.')]),
    ('Leakage',[('Cause','Training sees information unavailable at inference.'),('Example','Use future cancellation status to predict churn.'),('Mitigation','Respect time, groups and preprocessing boundaries.')]),
    'Leakage invalidates evaluation; overfitting reduces generalisation.')

s=D.page('Neural networks','A neuron transforms weighted inputs','Layers compose learned transformations; nonlinear activation adds expressive power.')
for i,t in enumerate(['x1','x2','x3']):
    box(s,M,2.37+i*1.02,2.02,.88,t,'Input','blue')
    line(s,M+2.02,2.81+i*1.02,5.01,3.82,'muted',True)
box(s,5.01,3.22,3.25,1.20,'Weighted sum','z = w·x + b','ink')
box(s,9.17,3.22,3.52,1.20,'Activation','a = f(z)','teal')
line(s,8.26,3.82,9.17,3.82,'muted',True)
txt(s,M,5.66,W-2*M,.36,'Training adjusts weights to reduce a loss; inference uses the learned weights.',18)
banner(s,'Decision','Without nonlinearities, stacked affine layers collapse to one affine transformation.')

flow('Neural networks','Train by reducing a loss','A training iteration estimates predictions, errors and parameter updates.',
    [('Forward','Predict outputs'),('Loss','Compare to target'),('Backward','Compute gradients'),('Update','Adjust weights')],
    [('Optimisation','Gradient descent follows a local downhill direction; step size matters.'),('Generalisation','Monitor validation performance; use regularisation and early stopping.')],
    'Training loss alone does not establish useful performance on unseen data.')

flow('Language models','Large language models predict tokens','Autoregressive language models generate text by predicting successive tokens.',
    [('Text','Tokenise input'),('Transformer','Context + attention'),('Distribution','Next-token scores'),('Generate','Select token')],
    [('Strength','Flexible language tasks and pattern synthesis.'),('Limit','Outputs may be plausible but incorrect; verify evidence.')],
    'Retrieval and tools can supply context or actions; they do not guarantee correctness.')

pair('Computer vision','Understand images through models','Computer vision extracts information from images or video.',
    ('Common tasks',[('Classification','Assign an image-level label.'),('Detection','Locate and classify objects.'),('Segmentation','Assign labels to pixels or regions.')]),
    ('Engineering concerns',[('Inputs','Resolution, lighting and camera conditions.'),('Models','CNNs and vision transformers learn features.'),('Evaluation','Match metrics to task and deployment conditions.')]),
    'Test on realistic camera conditions; performance can shift across environments.')

pair('Responsible AI','Evaluate risks beyond accuracy','Responsible AI considers people, data, consequences and ongoing oversight.',
    ('Before deployment',[('Fairness','Inspect relevant group outcomes and harms.'),('Privacy','Minimise sensitive data and access.'),('Transparency','Document purpose, limits and evidence.')]),
    ('During operation',[('Monitor','Track drift, errors and user impact.'),('Oversight','Provide review, escalation and appeal paths.'),('Safety','Restrict actions and verify high-impact outputs.')]),
    'No single fairness metric resolves every trade-off; involve affected stakeholders.')

s=D.page('Decision reference','Verify the metrics you report','A tiny executable example makes classification arithmetic transparent.')
rect(s,M,2.25,6.30,3.73,'ink',None,1)
txt(s,M+.22,2.44,5.86,.26,'PYTHON / SYNTHETIC COUNTS',13,'93C5FD',True)
code="""tp, fp, fn, tn = 40, 5, 10, 45
accuracy = (tp + tn) / (tp + fp + fn + tn)
precision = tp / (tp + fp)
recall = tp / (tp + fn)
f1 = 2 * precision * recall / (precision + recall)"""
txt(s,M+.22,2.94,5.86,2.54,code,13,'white',font=F['code'])
for i,(l,b) in enumerate([('Accuracy','0.85; overall fraction correct.'),('Precision / recall','0.889 / 0.80 for the positive class.'),('F1','0.842; harmonic mean of precision and recall.')]):
    note(s,7.43,2.34+i*1.22,5.17,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Decision','Handle zero denominators explicitly and report class balance alongside metrics.')

ns={}
exec(code,ns)
assert math.isclose(ns['accuracy'],.85)
assert math.isclose(ns['precision'],40/45)
assert math.isclose(ns['recall'],.8)
assert math.isclose(ns['f1'],80/95)
assert min(1+4,2+1)==3
print('Displayed classification arithmetic: four assertions passed; path-cost example passed. No trained model or benchmark.')
assert len(D.p.slides)==17
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Artificial-Intelligence-and-Machine-Learning-v2.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
