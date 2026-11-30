"""Y1-07: Development Tools, approved RC2 visual reference."""
import sys, subprocess, tempfile, os
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/"Design-System/Generator"))
from framework_rc2 import *
D=Deck("Y1-07 / DEV TOOLS","CS KNOWLEDGE / YEAR 01")
def page(layout,title,subtitle):return D.page(layout,title,subtitle)
def cue(s,body,kind="Principle"):banner(s,kind,body)
def block(s,x,y,w,label,body,accent="blue",size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.86,body,size)
def box(s,x,y,w,h,label,accent="blue",size=19):
    fill={"blue":"blueTint","teal":"tealTint","amber":"amberTint","ink":"ink"}[accent]
    rect(s,x,y,w,h,fill,accent if accent!="ink" else None,1)
    t=txt(s,x+.09,y+.05,w-.18,h-.10,label,size,"white" if accent=="ink" else accent,True,"center")
    t.text_frame.vertical_anchor=MSO_ANCHOR.MIDDLE
def code(s,x,y,w,h,body,lang="BASH",size=18):
    rect(s,x,y,w,h,"ink",None,1)
    txt(s,x+.23,y+.20,w-.46,.27,lang,13,"93C5FD",True)
    txt(s,x+.23,y+.65,w-.46,h-.83,body,size,"white",font=F["code"])
def table(s,headers,rows,xs,ws,step=.82,size=18):
    for x,w,h in zip(xs,ws,headers):txt(s,x,2.26,w-.14,.32,h,15,"blue",True)
    for i,row in enumerate(rows):
        y=2.88+i*step
        line(s,xs[0],y-.15,W-M,y-.15)
        for j,(x,w,v) in enumerate(zip(xs,ws,row)):txt(s,x,y,w-.16,step-.17,v,size,"ink" if j<len(row)-1 else "teal",j==0)

s=page("Concept anatomy","Terminal, shell and commands","A terminal provides an interface; a shell interprets commands.")
code(s,M,2.26,5.74,3.56,"pwd\nls -la\ncd src\nmkdir reports\ncp data.csv reports/")
block(s,6.89,2.32,5.78,"Paths","Absolute paths start at the root; relative paths start at the working directory.")
block(s,6.89,3.57,5.78,"Command structure","Command name, options and arguments; quote paths containing spaces.")
block(s,6.89,4.82,5.78,"Help","Use man, help or --help as supported by the tool.","teal",18)
cue(s,"Examples assume Bash on Linux; PowerShell and Windows paths differ.")

s=page("Technical comparison","Files, permissions and processes","Linux exposes files, access controls and running programs through system interfaces.")
table(s,["TASK","COMMAND EXAMPLE","MEANING"],[
("Inspect files","ls -l","List metadata and permissions"),
("Read / search","cat notes.txt; grep TODO notes.txt","Display or filter text"),
("Permissions","chmod u+x script.sh","Add execute permission for owner"),
("Processes","ps; kill -TERM PID","List; request process termination")],
[M,3.32,8.00],[2.52,4.48,4.67],step=.82)
cue(s,"Read, write and execute permissions apply differently to files and directories.")

s=page("Process and lifecycle","Streams, pipes and redirection","Programs can compose operations through standard input, output and error streams.")
for x,a,b,ac in [(M,"grep","Select ERROR lines","blue"),(4.85,"wc -l","Count lines","blue"),(9.05,"count.txt","Save result","teal")]:
    node(s,x,2.44,3.55,1.32,a,b,ac)
line(s,4.20,3.10,4.85,3.10,"muted",True);line(s,8.40,3.10,9.05,3.10,"muted",True)
code(s,M,4.14,12.02,1.64,"grep ERROR app.log | wc -l > count.txt",size=20)
cue(s,"The pipe connects stdout to stdin; > replaces a file, >> appends.")

s=page("Code and implementation","Shell scripts and exit status","A script automates repeatable commands and reports whether work succeeded.")
code(s,M,2.25,6.16,3.72,'#!/usr/bin/env bash\nif [ -f "$1" ]; then\n    wc -l < "$1"\nelse\n    echo "Missing file" >&2\n    exit 1\nfi',size=17)
block(s,7.18,2.34,5.49,"Inputs","$1 is the first argument. Quoting protects spaces and special characters.")
block(s,7.18,3.58,5.49,"Status","Zero normally means success; non-zero signals failure or another outcome.")
block(s,7.18,4.82,5.49,"Automation","Check failures explicitly; use pipefail when pipeline failures matter.","teal",18)
cue(s,"Run: bash count.sh notes.txt. Test missing inputs as well as valid ones.")

s=page("Process and lifecycle","Git: from edit to commit","Git tracks snapshots; committing locally is separate from publishing remotely.")
items=[("Working tree","Edit files"),("Index","Stage changes"),("Local history","Commit snapshot"),("Remote","Push commits")]
gap=.38;w=(W-2*M-gap*3)/4
for i,(a,b) in enumerate(items):
    x=M+i*(w+gap);node(s,x,2.48,w,1.42,a,b,"teal" if i==3 else "blue")
    if i<3:line(s,x+w,3.19,x+w+gap,3.19,"muted",True)
code(s,M,4.31,12.02,1.49,'git add app.py  &&  git commit -m "Fix validation"',lang="LOCAL COMMIT",size=19)
cue(s,"Inspect git status and git diff before staging; a push is a separate action.")

s=page("Architecture map","Branching and merging","A branch is a movable reference to a commit; a merge integrates histories.")
# Graph uses directed ancestry from older to newer for teaching.
for x,y,t,ac in [(1.13,3.22,"A","blue"),(3.25,3.22,"B","blue"),(5.45,3.22,"C","blue"),(8.05,3.22,"M","teal"),(5.45,4.65,"D","amber"),(10.55,3.22,"main","ink")]:
    box(s,x,y,1.30,.65,t,ac)
for a,b,c,d in [(2.43,3.545,3.25,3.545),(4.55,3.545,5.45,3.545),(6.75,3.545,8.05,3.545),(4.55,3.545,5.45,4.975),(6.75,4.975,8.05,3.545),(9.35,3.545,10.55,3.545)]:line(s,a,b,c,d,"muted",True)
txt(s,5.45,2.73,2.8,.30,"Main development",17,"blue",True)
txt(s,1.13,5.55,12,.40,"Feature commit D and main commit C are combined in merge commit M.",18,"muted")
txt(s,5.45,4.22,2.30,.30,"Feature branch",17,"amber",True)
cue(s,"A fast-forward merge moves a branch pointer without creating a merge commit.")

s=page("Decision reference","Collaborate without losing work","Keep local and remote histories aligned; review changes before publishing.")
table(s,["ACTION","COMMAND","WHAT IT DOES"],[
("Fetch","git fetch origin","Updates remote-tracking references"),
("Integrate","git merge origin/main","Merges into the current branch"),
("Resolve conflict","Edit files; git add; git commit","Records a resolved merge"),
("Undo shared change","git revert COMMIT","Creates a compensating commit")],
[M,3.53,8.25],[2.72,4.53,4.42],step=.84)
cue(s,"Avoid rewriting shared history; fetch and inspect divergent commits before acting.")

s=page("Code and implementation","Isolated environments and dependencies","An environment separates a project's runtime and installed packages from others.")
code(s,M,2.26,6.10,3.62,"python -m venv .venv\nsource .venv/bin/activate\npython -m pip install -r \\\n    requirements.txt\npython -m pip check",lang="PYTHON / LINUX",size=17)
block(s,7.16,2.34,5.51,"Isolation","Use a project environment; record the runtime version.")
block(s,7.16,3.57,5.51,"Dependencies","Declare required packages; pin tested versions or use a lockfile.")
block(s,7.16,4.80,5.51,"Reproduction","Pin transitive versions and record platform details where needed.","teal",18)
cue(s,"Do not commit virtual environments or secrets; commit dependency specifications.")

s=page("Process and lifecycle","Build tools and reproducibility","A build tool coordinates tasks and dependencies to produce usable outputs.")
items=[("Source","Code + config"),("Build","Compile / package"),("Test","Check behaviour"),("Artifact","Binary / package")]
gap=.38;w=(W-2*M-gap*3)/4
for i,(a,b) in enumerate(items):
    x=M+i*(w+gap);node(s,x,2.48,w,1.42,a,b,"teal" if i==3 else "blue")
    if i<3:line(s,x+w,3.19,x+w+gap,3.19,"muted",True)
block(s,M,4.48,5.75,"Tools","Make models target dependencies; CMake generates build configurations.")
block(s,6.89,4.48,5.78,"Repeatability","Record compiler, dependencies, commands and target platform.","teal")
cue(s,"A reproducible build needs controlled inputs; a passing build alone is insufficient.")

s=page("Decision reference","Documentation and project hygiene","A new contributor should be able to understand, run and verify the project.")
table(s,["FILE / PRACTICE","PURPOSE","GOOD HABIT"],[
("README","Purpose, setup and usage","Include a minimal working example"),
("Dependency files","Runtime and package versions","Record tested dependencies"),
(".gitignore","Exclude untracked generated files","Never rely on it to remove secrets"),
("Tests and history","Verify behaviour; explain changes","Use small, meaningful commits")],
[M,3.73,8.35],[2.92,4.44,4.32],step=.83)
cue(s,"Keep documentation close to code and update it when behaviour changes.")

s=page("Technical comparison","Licensing and reuse","A licence grants permissions subject to conditions; public visibility is not a licence.")
table(s,["LICENCE TYPE","GENERAL EFFECT","EXAMPLE"],[
("Permissive","Broad reuse with notice obligations","MIT"),
("Copyleft","Reciprocity on covered distribution","GPL-3.0"),
("No licence","Default copyright restrictions apply","Public but unlicensed repository")],
[M,3.66,8.57],[2.80,4.73,4.10],step=1.04)
cue(s,"Check dependency licences and required notices before distributing software.")

def self_test():
    with tempfile.TemporaryDirectory() as tmp:
        d=Path(tmp);(d/"app.log").write_text("INFO start\nERROR one\nERROR two\n")
        def run(*a):return subprocess.check_output(a,cwd=d,text=True).strip()
        run("bash","-o","pipefail","-c","grep ERROR app.log | wc -l > count.txt")
        assert (d/"count.txt").read_text().strip()=="2"
        script='if [ -f "$1" ]; then wc -l < "$1"; else echo "Missing file" >&2; exit 1; fi'
        assert run("bash","-c",script,"count.sh","app.log")=="3"
        assert subprocess.run(["bash","-c",script,"count.sh","absent"],cwd=d,capture_output=True).returncode==1
        run("git","init","-b","main");run("git","config","user.email","test@example.invalid");run("git","config","user.name","Example")
        run("git","add","app.log");run("git","commit","-m","Initial")
        run("git","switch","-c","feature");(d/"feature.txt").write_text("feature")
        run("git","add","feature.txt");run("git","commit","-m","Feature")
        run("git","switch","main");(d/"main.txt").write_text("main")
        run("git","add","main.txt");run("git","commit","-m","Main")
        run("git","merge","--no-edit","feature")
        assert (d/"feature.txt").exists() and (d/"main.txt").exists()
        assert len(run("git","rev-list","--parents","-n","1","HEAD").split())==3
if __name__=="__main__":
    self_test()
    D.save(sys.argv[1] if len(sys.argv)>1 else Path(__file__).with_name("Development-Tools.pptx"))
    print("Representative Bash pipeline, exit-status and Git merge tests passed;",len(D.p.slides),"slides")
