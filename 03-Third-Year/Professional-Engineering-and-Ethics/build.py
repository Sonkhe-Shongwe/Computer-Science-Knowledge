"""Y3-11 quick reference; approved RC2 framework."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-11 / PROFESSIONAL PRACTICE','CS KNOWLEDGE / YEAR 03')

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

pair('Foundations','Professional responsibility','Engineering decisions affect users, colleagues, organisations and the wider public.',
    ('Core duties',[('Public interest','Anticipate harm and protect people.'),('Competence','Work within skills; seek expert review.'),('Integrity','Report evidence and limitations accurately.')]),
    ('Accountability',[('Authority','Respect permissions and agreed scope.'),('Conflicts','Disclose competing interests.'),('Escalation','Raise significant risks through appropriate channels.')]),
    'An instruction from a manager does not remove professional responsibility.')

pair('Documentation','Document for the next engineer','Useful documentation makes a system understandable, operable and maintainable.',
    ('Build and operate',[('README','Purpose, setup, usage and prerequisites.'),('Runbook','Diagnosis, recovery and escalation steps.'),('API contract','Inputs, outputs, errors and versioning.')]),
    ('Preserve context',[('ADR','Record architectural context and decision.'),('Evidence','Link tests, limitations and assumptions.'),('Maintenance','Update documentation with the change.')]),
    'Keep documentation close to versioned source; verify instructions by following them.')

flow('Collaboration','Review changes before merging','Code review combines independent scrutiny, shared knowledge and risk reduction.',
    [('Prepare','Small focused change'),('Review','Inspect diff + tests'),('Resolve','Discuss and revise'),('Merge','Verify agreed gates')],
    [('Reviewer','Check correctness, security, readability and maintainability.'),('Author','Explain intent, respond constructively and retain evidence.')],
    'Review the change, not the person; automated checks complement human judgement.')

pair('Collaboration','Communicate to enable decisions','Professional communication makes the problem, evidence and requested action explicit.',
    ('Written updates',[('Context','What changed and why?'),('Evidence','What was tested or observed?'),('Next step','Who needs to act, and by when?')]),
    ('Team practices',[('Listen','Confirm shared understanding.'),('Disagree','Explain trade-offs with evidence.'),('Handover','Record state, blockers and ownership.')]),
    'State uncertainty explicitly; avoid claiming completion when validation is pending.')

s=D.page('Planning','Estimate with uncertainty','An estimate supports planning; it is not automatically a commitment.')
txt(s,M,2.25,W-2*M,.34,'ILLUSTRATIVE TASK ESTIMATE / PERSON-DAYS',14,'blue',True)
for i,(label,v,a) in enumerate([('Optimistic',2,'teal'),('Most likely',5,'blue'),('Pessimistic',8,'amber')]):
    y=2.92+i*.83
    txt(s,M,y,3.35,.40,label,20,'ink',True)
    rect(s,4.27,y+.04,6.0*v/8,.34,a)
    txt(s,10.70,y,1.80,.38,str(v)+' days',18,'ink',True,'right')
txt(s,M,5.62,W-2*M,.40,'Illustrative three-point PERT estimate: (2 + 4 × 5 + 8) / 6 = 5 days.',18)
banner(s,'Decision','Record assumptions, dependencies and uncertainty; revise estimates as evidence changes.')

s=D.page('Risk','Make risks explicit and actionable','A risk is an uncertain event or condition that may affect an objective.')
xs=[M,4.02,6.74,9.18];ws=[3.20,2.53,2.27,3.47]
for x,w,t in zip(xs,ws,['RISK','LIKELIHOOD','IMPACT','RESPONSE']):txt(s,x,2.25,w,.34,t,14,'blue',True)
rows=[('Data loss','Low','High','Test recovery'),('Late dependency','Medium','Medium','Plan fallback'),('Scope growth','High','Medium','Control changes')]
for i,row in enumerate(rows):
    y=2.96+i*.77;line(s,M,y-.12,W-M,y-.12)
    for j,(x,w,t) in enumerate(zip(xs,ws,row)):txt(s,x,y,w,.45,t,18,'ink',j==0)
txt(s,M,5.62,W-2*M,.38,'Assign an owner, review date, trigger and residual risk to each real risk.',18)
banner(s,'Decision','Qualitative ratings are prioritisation aids, not precise probabilities.')

flow('Decisions','Record an engineering decision','An architecture decision record preserves context, alternatives and consequences.',
    [('Context','Problem + limits'),('Options','Compare trade-offs'),('Decision','Select + justify'),('Review','Observe outcomes')],
    [('Example','Choose a relational database for constraints and familiar queries.'),('Consequences','Record migration cost, scaling limits and revisit conditions.')],
    'A decision record explains why a choice was made; it does not make the choice permanent.')

flow('HCI','Design around human tasks','Human-computer interaction studies how people use and experience systems.',
    [('Research','Users + context'),('Design','Tasks + prototype'),('Evaluate','Observe usability'),('Iterate','Improve design')],
    [('Usability','Assess task success, effort and satisfaction in context.'),('Design','Give clear feedback, consistent controls and recoverable errors.')],
    'Test with representative users rather than relying on developer assumptions.')

pair('Accessibility','Four web accessibility principles','WCAG organises web accessibility around four complementary principles.',
    ('Perceivable and operable',[('Perceivable','Offer text alternatives and readable contrast.'),('Operable','Support keyboard access and visible focus.'),('Example','Do not convey meaning by colour alone.')]),
    ('Understandable and robust',[('Understandable','Use clear labels and predictable behaviour.'),('Robust','Use semantic markup compatible with assistive tools.'),('Verification','Combine automated checks with manual testing.')]),
    'These examples are not a full WCAG conformance audit.')

pair('Intellectual property','Respect ownership and licences','Availability of source code is not blanket permission to reuse or distribute it.',
    ('Recognise rights',[('Copyright','Protects original expression, including code.'),('Patent','May protect qualifying inventions.'),('Trade secret','Protect confidential commercial knowledge.')]),
    ('Check permissions',[('Licence','Read terms for use, changes and distribution.'),('Attribution','Preserve required notices and credits.'),('Dependencies','Review compatibility and obligations.')]),
    'Confirm actual licence terms and applicable law before redistribution.')

pair('Intellectual property','Permissive and copyleft licences','Open-source licences grant rights subject to their specific conditions.',
    ('Permissive examples',[('MIT','Broad reuse; retain copyright and licence notice.'),('Apache 2.0','Includes patent grant and notice conditions.'),('Scope','Check the complete licence text.')]),
    ('Copyleft example',[('GPLv3','Covered distributed modified works retain GPL terms.'),('Source','Convey corresponding source as required.'),('Scope','Obligations depend on how software is combined and conveyed.')]),
    'Do not infer licence compatibility from the label alone; seek advice when uncertain.')

pair('Sustainability','Reduce unnecessary resource use','Sustainable computing considers energy, hardware, waste and service value.',
    ('Design choices',[('Efficiency','Reduce unnecessary compute and data movement.'),('Capacity','Match resources to measured demand.'),('Longevity','Maintain software and extend useful hardware life.')]),
    ('Evaluate trade-offs',[('Measure','Define workload and resource boundaries.'),('Carbon','Energy source and hardware lifecycle matter.'),('Balance','Protect reliability, privacy and usability.')]),
    'Optimise measured impact per useful outcome, not an isolated efficiency metric.')

pair('Societal impact','Consider who benefits and who bears risk','Computing systems can distribute opportunities, harms and costs unevenly.',
    ('Assess impacts',[('Inclusion','Consider access, language and disability.'),('Fairness','Inspect differential outcomes and exclusions.'),('Privacy','Limit collection and inappropriate reuse.')]),
    ('Respond responsibly',[('Engage','Include affected people in evaluation.'),('Mitigate','Reduce foreseeable harm and provide alternatives.'),('Monitor','Review outcomes and unintended effects.')]),
    'Technical accuracy is not sufficient evidence of a beneficial social outcome.')

flow('Ethics','Handle an ethical engineering dilemma','Use evidence, professional principles and accountable escalation.',
    [('Identify','People + potential harm'),('Evaluate','Facts + alternatives'),('Act','Mitigate or escalate'),('Review','Record + follow up')],
    [('Scenario','A release may expose private customer information.'),('Response','Raise the risk, propose a safe fix and seek an authorised release decision.')],
    'Never conceal a material risk or falsely claim that an unverified control works.')

pair('Decision reference','Deliver work that others can trust','Professional practice integrates evidence, responsibility and communication.',
    ('Before delivery',[('Quality','Verify requirements and test critical risks.'),('Access','Check accessibility and permissions.'),('Ownership','Review licences and protect private data.')]),
    ('After delivery',[('Handover','Document state and operating procedures.'),('Observe','Monitor outcomes and unexpected harm.'),('Learn','Review decisions and improve the process.')]),
    'A reliable engineer communicates what is known, what is uncertain and what remains to do.')

assert (2+4*5+8)/6==5
print('Illustrative three-point PERT arithmetic passed; estimates and risk ratings are synthetic.')
assert len(D.p.slides)==15
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Professional-Engineering-and-Ethics.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
