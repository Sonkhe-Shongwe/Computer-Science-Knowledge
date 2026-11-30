"""Y3-06 quick reference; approved RC2 framework."""
import sys, sqlite3, html
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Design-System'/'Generator'))
from framework_rc2 import *
D=Deck('Y3-06 / SECURITY','CS KNOWLEDGE / YEAR 03')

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

s=D.page('Foundations','The CIA security objectives','Protect information and services against unauthorised access, changes and disruption.')
for i,(t,d,a) in enumerate([('Confidentiality','Only authorised access','ink'),('Integrity','Accurate, protected data','blue'),('Availability','Reliable access when needed','teal')]):
    box(s,M+i*4.12,2.53,3.78,1.38,t,d,a)
for i,(l,b) in enumerate([('Confidentiality','Access control and encryption.'),('Integrity','Validation, signatures and audit trails.'),('Availability','Redundancy and tested recovery.')]):
    note(s,M+i*4.12,4.53,3.78,l,b,'blue' if i!=2 else 'amber',17)
banner(s,'Decision','Security objectives depend on the asset, threat and business impact.')

pair('Foundations','Threats, vulnerabilities and risk','Threats may exploit weaknesses to harm assets; assess likelihood and impact.',
    ('Understand exposure',[('Asset','Information, service, identity or capability.'),('Threat','A potential cause of harm.'),('Vulnerability','A weakness that can be exploited.')]),
    ('Reduce risk',[('Prevent','Reduce exposure and attack opportunities.'),('Detect','Identify suspicious activity and failures.'),('Respond','Contain, recover and learn from incidents.')]),
    'Model trust boundaries, abuse cases and business impact before selecting controls.')

flow('Identity','Authentication and authorisation','Identity verification and permission checks are distinct security decisions.',
    [('Authenticate','Verify identity'),('Authorise','Check action + resource'),('Execute','Only if permitted')],
    [('Authentication','Use secure sessions and appropriate MFA.'),('Authorisation','Enforce server-side policy for every protected request.')],
    'A valid login does not grant permission to every record or action.')

pair('Identity','Least privilege and default deny','Grant only the access necessary to perform an authorised task.',
    ('Design controls',[('Default deny','Allow only explicitly permitted actions.'),('Roles','Group permissions by job responsibility.'),('Attributes','Evaluate resource, identity and context.')]),
    ('Operational controls',[('Scope','Separate service and administrator identities.'),('Review','Remove stale access and excess privileges.'),('Verify','Test denied actions and resource ownership.')]),
    'Hiding a button in the UI is not an access-control boundary.')

s=D.page('Cryptography','Encryption protects confidentiality','Use vetted protocols and libraries; never design your own cryptography.')
box(s,M,2.62,3.52,1.35,'Plaintext','Readable data','ink')
box(s,4.91,2.62,3.52,1.35,'Encrypt','Algorithm + key','blue')
box(s,9.17,2.62,3.52,1.35,'Ciphertext','Protected data','teal')
line(s,M+3.52,3.30,4.91,3.30,'muted',True)
line(s,8.43,3.30,9.17,3.30,'muted',True)
note(s,M,4.70,5.70,'Symmetric','Same secret key for encryption and decryption.','blue',18)
note(s,6.85,4.70,5.70,'Asymmetric','Public/private key pair; different operations by scheme.','amber',18)
banner(s,'Interview','Use authenticated encryption for data; TLS protects data in transit.')

pair('Cryptography','Hashing is not encryption','Hashes produce fixed-size digests; they are not designed for decryption.',
    ('Integrity primitives',[('Hash','Detect changes against a trusted digest.'),('HMAC','Keyed authentication of a message.'),('Signature','Verify origin and integrity with a public key.')]),
    ('Password storage',[('Salt','Unique random salt for each password hash.'),('KDF','Use a password hashing scheme such as Argon2id.'),('Cost','Tune work factors and support upgrades.')]),
    'Fast general-purpose hashes alone are unsuitable for storing passwords.')

s=D.page('Application security','Prevent SQL injection','Keep query structure separate from data; bind untrusted values as parameters.')
rect(s,M,2.25,6.30,3.73,'ink',None,1)
txt(s,M+.22,2.44,5.86,.26,'PYTHON / SQLITE',13,'93C5FD',True)
sql_code="""def find_user(conn, name):
    return conn.execute(
        "SELECT id FROM users "
        "WHERE name = ?",
        (name,)
    ).fetchall()"""
txt(s,M+.22,2.94,5.86,2.55,sql_code,18,'white',font=F['code'])
for i,(l,b) in enumerate([('Cause','Untrusted data becomes executable query syntax.'),('Defence','Bind values using database API parameters.'),('Scope','Allowlist dynamic identifiers; use restricted DB roles.')]):
    note(s,7.43,2.34+i*1.22,5.17,l,b,'amber' if i==2 else 'blue',18)
banner(s,'Decision','Parameter binding protects values, not arbitrary table names or SQL fragments.')

pair('Application security','Prevent cross-site scripting','XSS occurs when untrusted content becomes executable browser code.',
    ('Recognise the risk',[('Stored','Unsafe content is persisted and later rendered.'),('Reflected','Unsafe input returns in an immediate response.'),('DOM-based','Client-side code uses an unsafe browser sink.')]),
    ('Defensive controls',[('Encode','Escape output for its exact rendering context.'),('Sanitise','Use a vetted sanitizer for permitted rich HTML.'),('Layer','Prefer safe DOM APIs; CSP adds defence in depth.')]),
    'HTML encoding alone is not sufficient for every JavaScript, CSS or URL context.')

pair('Application security','Prevent cross-site request forgery','CSRF abuses a browser that automatically includes a victim’s credentials.',
    ('Risk',[('Session','Browser sends ambient credentials such as cookies.'),('Action','An unwanted request changes protected state.'),('Boundary','Authentication alone does not establish intent.')]),
    ('Defensive controls',[('Token','Verify framework-provided anti-CSRF tokens.'),('Origin','Validate request origin where appropriate.'),('Cookies','Use suitable SameSite policy as another layer.')]),
    'Avoid state changes on GET; XSS can undermine CSRF defences.')

pair('Operational security','Manage secrets through their lifecycle','Credentials, signing keys and tokens need controlled storage and use.',
    ('Prevent exposure',[('Store','Use a dedicated secret store or protected runtime.'),('Scope','Grant narrow access to workload identities.'),('Avoid','Never commit secrets or include them in logs.')]),
    ('Respond and maintain',[('Rotate','Replace credentials safely and revoke old ones.'),('Expire','Prefer short-lived credentials where suitable.'),('Audit','Monitor access without recording secret values.')]),
    'If a secret is exposed, revoke it; deleting a commit does not remove the exposure.')

pair('Privacy','Privacy by design','Security protects data; privacy also concerns appropriate collection and use.',
    ('Collect responsibly',[('Purpose','State why personal information is needed.'),('Minimise','Collect only data necessary for that purpose.'),('Transparency','Explain processing and applicable user rights.')]),
    ('Control lifecycle',[('Access','Restrict use to authorised purposes.'),('Retention','Keep data only as long as justified.'),('Disposal','Delete or de-identify using appropriate controls.')]),
    'Pseudonymised data may still identify people; privacy obligations vary by jurisdiction.')

flow('Decision reference','Build security into delivery','Security is an ongoing engineering responsibility, not a single release check.',
    [('Design','Threat model'),('Implement','Secure defaults'),('Verify','Test controls'),('Operate','Monitor + recover')],
    [('Verification','Review dependencies, permissions and negative test cases.'),('Recovery','Plan revocation, containment, backups and incident response.')],
    'A security control is effective only within its assumptions and verified scope.')

# Execute the exact displayed defensive query in a local in-memory fixture.
ns={}
exec(sql_code,ns)
conn=sqlite3.connect(':memory:')
conn.execute('CREATE TABLE users(id INTEGER PRIMARY KEY, name TEXT)')
conn.executemany('INSERT INTO users VALUES (?,?)',[(1,'Alex'),(2,"O'Neil")])
assert ns['find_user'](conn,'Alex')==[(1,)]
assert ns['find_user'](conn,"O'Neil")==[(2,)]
assert ns['find_user'](conn,'Missing')==[]
assert html.escape('<example>')=='&lt;example&gt;'
print('Displayed parameterised SQLite query: three assertions passed; HTML text escaping example passed. No security certification.')
assert len(D.p.slides)==12
for s in D.p.slides:
    for sh in s.shapes:
        try:flat(sh)
        except AttributeError:pass
out=Path(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name('Cybersecurity-and-Privacy.pptx'))
D.save(out)
print(out,len(D.p.slides),sum(len(s.shapes) for s in D.p.slides))
