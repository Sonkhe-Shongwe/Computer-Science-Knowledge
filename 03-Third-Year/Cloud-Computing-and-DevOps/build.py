"""Y3-07 quick reference; approved RC2 framework."""
import sys, json
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-07 / CLOUD & DEVOPS','CS KNOWLEDGE / YEAR 03')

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

pair('Foundations','What cloud computing changes','Consume configurable computing resources on demand through a shared service model.',
    ('Cloud characteristics',[('On demand','Provision resources without manual provider intervention.'),('Elasticity','Adapt capacity to demand within service limits.'),('Measured service','Track resource usage and consumption.')]),
    ('Engineering responsibilities',[('Design','Choose services around workload requirements.'),('Operate','Monitor health, security and dependencies.'),('Control','Manage access, reliability and consumption.')]),
    'Cloud does not remove engineering responsibility; it changes how resources are managed.')

s=D.page('Service models','IaaS, PaaS and SaaS','Service models differ in how much of the technology stack the provider manages.')
xs=[M,4.18,7.05,9.92];ws=[3.30,2.61,2.61,2.61]
for x,w,t in zip(xs,ws,['RESPONSIBILITY','IAAS','PAAS','SAAS']):txt(s,x,2.23,w,.31,t,14,'blue',True)
rows=[('Application','Customer','Customer','Provider'),('Runtime / OS','Customer','Provider','Provider'),('Infrastructure','Provider','Provider','Provider'),('Data and access','Shared*','Shared*','Shared*')]
for i,row in enumerate(rows):
    y=2.82+i*.67
    line(s,M,y-.11,W-M,y-.11)
    for j,(x,w,t) in enumerate(zip(xs,ws,row)):txt(s,x,y,w,.40,t,18,'ink' if j==0 else 'teal' if t=='Provider' else 'blue' if t=='Customer' else 'amber',j==0)
txt(s,M,5.67,W-2*M,.38,'*Illustrative split: data protection, identity and configuration depend on the service contract.',16,'muted')
banner(s,'Decision','More managed services reduce some operational work, not all customer obligations.')

s=D.page('Compute','Virtual machines versus containers','Virtualisation isolates whole guest systems; containers isolate processes on a host kernel.')
for x,title in [(M,'Virtual machines'),(6.85,'Containers')]:
    txt(s,x,2.18,5.70,.40,title,24,'blue' if x==M else 'teal',True)
    rect(s,x,2.85,5.70,2.58,'white','line',1)
for i in range(2):
    x=M+.15+i*2.73
    rect(s,x,3.00,2.56,1.10,'blueTint','blue',1)
    txt(s,x+.08,3.10,2.40,.30,'App + guest OS',17,'blue',True,'center')
    x=7.00+i*2.73
    rect(s,x,3.00,2.56,1.10,'tealTint','teal',1)
    txt(s,x+.08,3.10,2.40,.30,'App + libraries',17,'teal',True,'center')
for x,t in [(M,'Hypervisor'),(6.85,'Container runtime / host kernel')]:
    rect(s,x+.15,4.30,5.40,.70,'ink')
    txt(s,x+.22,4.49,5.26,.31,t,17,'white',True,'center')
txt(s,M,5.65,5.70,.30,'Guest OS per VM',17,'muted',False,'center')
txt(s,6.85,5.65,5.70,.30,'Shared host kernel in typical containers',17,'muted',False,'center')
banner(s,'Interview','Containers package dependencies; isolation and resource limits still require configuration.')

flow('Compute','From source to running container','Build a versioned image, then create running instances from that artifact.',
    [('Source','App + Dockerfile'),('Image','Immutable digest'),('Registry','Store image'),('Container','Run with config')],
    [('Reproducibility','Pin base images and dependencies; scan and rebuild.'),('Runtime','Inject config and secrets; use persistent storage when needed.')],
    'An image is an artifact; a container is a running instance of an image.')

pair('Compute','Serverless execution','The provider manages underlying infrastructure and scales execution within service limits.',
    ('Good fit',[('Events','React to requests, schedules or messages.'),('Operations','No direct server provisioning for functions.'),('Cost','Often billed by invocation and resource use.')]),
    ('Trade-offs',[('Latency','Cold starts can add delay.'),('Limits','Execution time, memory and concurrency quotas.'),('State','Use durable external storage for persistent data.')]),
    'Serverless still has servers, operational limits and potentially significant costs.')

flow('Delivery','Continuous integration and delivery','Automate verification and promotion of the same versioned artifact.',
    [('Commit','Integrate changes'),('CI','Build + test'),('Artifact','Versioned release'),('Deploy','Promote safely')],
    [('Continuous delivery','Keep changes deployable; release may require approval.'),('Continuous deployment','Automatically release changes that pass defined gates.')],
    'Build once and promote the artifact; keep approval gates explicit.')

pair('Delivery','Separate environments','Isolate development, test and production to reduce unintended impact.',
    ('Environment design',[('Development','Fast feedback with safe test data.'),('Staging','Representative configuration and integration checks.'),('Production','Real users; controlled access and monitoring.')]),
    ('Control differences',[('Config','Inject environment-specific settings.'),('Secrets','Use distinct scoped runtime identities.'),('Data','Avoid copying sensitive production data without controls.')]),
    'Promote the same tested artifact with environment-specific configuration.')

flow('Infrastructure','Infrastructure as code','Declare infrastructure in version control and reconcile changes through tooling.',
    [('Declare','Desired resources'),('Plan','Review changes'),('Apply','Approved changes'),('Verify','State + health')],
    [('Benefits','Reviewable changes, reproducibility and reduced manual drift.'),('Risks','Protect state, credentials and destructive changes; detect drift.')],
    'A plan is not proof of a successful apply; verify actual infrastructure.')

s=D.page('Deployment','Choose a deployment strategy','Balance change exposure, capacity and rollback complexity.')
xs=[M,3.82,8.27];ws=[2.94,4.20,4.32]
for x,w,t in zip(xs,ws,['STRATEGY','HOW IT WORKS','TRADE-OFF']):txt(s,x,2.24,w,.32,t,14,'blue',True)
rows=[('Rolling','Replace instances gradually.','Mixed versions must coexist.'),('Blue / green','Switch between two environments.','Extra capacity and state handling.'),('Canary','Expose a small traffic subset first.','Needs reliable health signals.')]
for i,row in enumerate(rows):
    y=2.91+i*.90;line(s,M,y-.12,W-M,y-.12)
    for j,(x,w,t) in enumerate(zip(xs,ws,row)):txt(s,x,y,w,.65,t,18,'ink',j==0)
txt(s,M,5.82,W-2*M,.28,'Deployment is not necessarily release: feature flags can control user exposure.',16,'muted')
banner(s,'Decision','Select a strategy by risk, service compatibility and recovery capability.')

flow('Deployment','Rollback is a recovery decision','Detect a bad release early and restore a verified service state.',
    [('Detect','Health gate fails'),('Stop','Halt rollout'),('Recover','Rollback / fix forward'),('Verify','Health + data')],
    [('Version control','Retain previous immutable artifacts and configuration.'),('Data changes','Use compatible migrations; irreversible changes need a recovery plan.')],
    'Rolling back code does not automatically undo database or external effects.')

s=D.page('Cost','Understand the cost model','Estimate the whole workload, then compare against actual metered consumption.')
txt(s,M,2.22,W-2*M,.34,'ILLUSTRATIVE MONTHLY COST / NOT PROVIDER PRICING',14,'blue',True)
costs=[('Compute',120),('Storage',30),('Data transfer',40),('Monitoring',10)]
for i,(label,v) in enumerate(costs):
    y=2.85+i*.65
    txt(s,M,y,3.55,.36,label,18,'ink',True)
    rect(s,4.40,y+.04,5.80*v/120,.29,'blue' if i==0 else 'teal')
    txt(s,10.80,y,1.79,.35,'R'+str(v),17,'ink',True,'right')
txt(s,M,5.60,W-2*M,.42,'Total R200. Set budgets and alerts; verify free-tier limits and resource cleanup.',18,'ink',True)
banner(s,'Decision','Budget alerts are not hard spending caps unless the provider explicitly guarantees it.')

pair('Decision reference','Operate with a feedback loop','DevOps combines collaboration, automation and operational learning.',
    ('Before deployment',[('Verify','Tests, scans and reviewed infrastructure plan.'),('Gate','Check permissions, cost and recovery readiness.'),('Release','Promote immutable artifacts with health gates.')]),
    ('After deployment',[('Observe','Service metrics, logs and traces.'),('Respond','Contain incidents and verify recovery.'),('Learn','Review lead time, failures and recovery outcomes.')]),
    'Optimise delivery speed and reliability together; avoid automating unsafe decisions.')

# Validate the arithmetic displayed on slide 11; no cloud resources are provisioned.
assert sum(v for _,v in costs)==200
print('Illustrative cost total R200 verified; no provider quote or cloud deployment.')
assert len(D.p.slides)==12
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Cloud-Computing-and-DevOps.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
