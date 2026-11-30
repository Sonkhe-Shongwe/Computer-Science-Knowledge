"""Editable, widescreen technical reference components. Units: inches."""
import json
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.xmlchemy import OxmlElement
T=json.loads((Path(__file__).resolve().parents[1]/'Design-Tokens/tokens.json').read_text())
C=T['colour']; F=T['font']; I=Inches
W=T['canvas']['width']; H=T['canvas']['height']; M=T['margin']

def rgb(c): return RGBColor.from_string(C.get(c,c))
def txt(s,x,y,w,h,value,size=20,color='ink',bold=False,align='left',font=None):
    b=s.shapes.add_textbox(I(x),I(y),I(w),I(h)); tf=b.text_frame
    tf.clear(); tf.word_wrap=True
    tf.margin_left=tf.margin_right=tf.margin_top=tf.margin_bottom=0
    for i,line in enumerate(str(value).split('\n')):
        p=tf.paragraphs[0] if i==0 else tf.add_paragraph(); p.text=line
        p.font.name=font or F['body']; p.font.size=Pt(size); p.font.bold=bold; p.font.color.rgb=rgb(color)
        p.alignment={'left':PP_ALIGN.LEFT,'center':PP_ALIGN.CENTER,'right':PP_ALIGN.RIGHT}[align]
        p.space_after=Pt(0); p.space_before=Pt(0); p.line_spacing=1.04
    return b

def flat(shape):
    for e in shape._element.xpath('.//a:effectRef'): e.set('idx','0')
    sp=shape._element.spPr
    for e in sp.xpath('./a:effectLst|./a:effectDag'): sp.remove(e)
    sp.append(OxmlElement('a:effectLst'))
    return shape

def rect(s,x,y,w,h,fill='white',stroke=None,r=0):
    a=s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE if r else MSO_SHAPE.RECTANGLE,I(x),I(y),I(w),I(h))
    if r: a.adjustments[0]=0.08
    a.fill.solid(); a.fill.fore_color.rgb=rgb(fill)
    if stroke: a.line.color.rgb=rgb(stroke); a.line.width=Pt(1)
    else: a.line.fill.background()
    return flat(a)

def line(s,x1,y1,x2,y2,color='line',arrow=False,dashed=False):
    a=s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT,I(x1),I(y1),I(x2),I(y2)); a.line.color.rgb=rgb(color); a.line.width=Pt(1.6)
    ln=a._element.spPr.get_or_add_ln()
    if dashed:
        e=OxmlElement('a:prstDash'); e.set('val','dash'); ln.append(e)
    if arrow:
        e=OxmlElement('a:tailEnd'); e.set('type','triangle'); ln.append(e)
    return flat(a)

def node(s,x,y,w,h,title,detail='',accent='blue'):
    fill={'blue':'blueTint','teal':'tealTint','amber':'amberTint','ink':'ink'}[accent]
    rect(s,x,y,w,h,fill,accent,1)
    dark=accent=='ink'; txt(s,x+.12,y+.16,w-.24,.34,title,19,'white' if dark else accent,True,'center')
    if detail: txt(s,x+.12,y+.55,w-.24,h-.58,detail,15,'white' if dark else 'ink',False,'center')

def note(s,x,y,w,label,body,accent='blue',size=19):
    txt(s,x,y,w,.25,label.upper(),13,accent,True)
    txt(s,x,y+.34,w,.86,body,size)

def banner(s,label,body,accent='teal'):
    rect(s,M,6.23,W-2*M,.63,{'teal':'tealTint','blue':'blueTint','amber':'amberTint'}[accent])
    txt(s,M+.16,6.39,1.55,.28,label.upper(),12,accent,True)
    txt(s,M+1.78,6.35,W-2*M-1.96,.38,body,17)

class Deck:
    def __init__(self,reference='FRAMEWORK / RC2',series='CS KNOWLEDGE'):
        self.p=Presentation(); self.p.slide_width=I(W); self.p.slide_height=I(H); self.reference=reference; self.series=series
    def page(self,layout,title,subtitle):
        s=self.p.slides.add_slide(self.p.slide_layouts[6]); s.background.fill.solid(); s.background.fill.fore_color.rgb=rgb('paper')
        txt(s,M,.25,8,.22,self.series+'   /   '+layout.upper(),11,'blue',True)
        txt(s,10.2,.25,2.48,.22,self.reference,11,'muted',False,'right')
        line(s,M,.59,W-M,.59,'line'); rect(s,M,.56,.68,.055,'blue')
        txt(s,M,.79,W-2*M,.61,title,36,'ink',True)
        txt(s,M,1.49,W-2*M,.50,subtitle,19,'muted')
        line(s,M,7.05,W-M,7.05,'line'); txt(s,M,7.15,8,.18,'ENGINEERING REFERENCE SERIES',10,'muted',True)
        txt(s,11.1,7.13,1.58,.21,f'{len(self.p.slides):02d}',12,'muted',False,'right')
        return s
    def save(self,path):
        if not 1<=len(self.p.slides)<=20: raise ValueError('Slide count must be 1–20')
        self.p.save(path)

def anatomy(d,title,subtitle,left,root,interface,children,insight):
    s=d.page('01 / Concept anatomy',title,subtitle)
    for i,(label,body) in enumerate(left): note(s,M,2.22+i*1.31,4.0,label,body,'amber' if i==2 else 'blue',19)
    line(s,5.03,2.15,5.03,5.90)
    node(s,5.38,2.37,2.45,1.05,*root,'ink'); node(s,9.44,2.37,3.0,1.05,*interface,'blue')
    line(s,7.83,2.90,9.44,2.90,'muted',True); txt(s,7.86,2.54,1.51,.25,'delegates',14,'muted',False,'center')
    centers=[6.53,9.02,11.51]; line(s,10.94,3.42,10.94,4.02,'muted'); line(s,centers[0],4.02,centers[-1],4.02,'muted')
    for i,(a,b) in enumerate(children):
        line(s,centers[i],4.02,centers[i],4.55,'muted',True); node(s,centers[i]-1.1,4.55,2.2,1.13,a,b,'teal')
    txt(s,5.40,3.58,4.7,.26,'Available implementations (conceptual)',14,'muted')
    banner(s,'Interview',insight); return s

def comparison(d,title,subtitle,headers,rows,insight):
    s=d.page('02 / Technical comparison',title,subtitle); xs=[M,3.43,8.08]; ws=[2.56,4.53,4.60]
    for i,v in enumerate(headers):
        rect(s,xs[i],2.18,ws[i],.56,['ink','blue','teal'][i]); txt(s,xs[i]+.14,2.31,ws[i]-.28,.31,v,20,'white',True)
    for j,row in enumerate(rows):
        y=2.84+j*.77
        for i,v in enumerate(row):
            rect(s,xs[i],y,ws[i],.68,'white' if j%2==0 else 'blueTint'); txt(s,xs[i]+.13,y+.11,ws[i]-.26,.53,v,18,'ink',i==0)
    banner(s,'Decision',insight);return s

def process(d,title,subtitle,steps,details,insight):
    s=d.page('03 / Process and lifecycle',title,subtitle); n=len(steps); gap=.31; w=(W-2*M-gap*(n-1))/n
    for i,(label,body) in enumerate(steps):
        x=M+i*(w+gap); txt(s,x,2.28,w,.53,f'{i+1:02}',31,'blue',True); node(s,x,2.94,w,1.5,label,body,'teal' if i==n-1 else 'blue')
        if i<n-1: line(s,x+w,3.69,x+w+gap,3.69,'muted',True)
    for i,(a,b) in enumerate(details): note(s,M+i*6.15,4.82,5.82,a,b,'blue',19)
    banner(s,'Remember',insight);return s

def architecture(d,title,subtitle,core,branches,insight):
    s=d.page('04 / Architecture map',title,subtitle)
    for i,(a,b) in enumerate(core):
        x=M+i*3.15; node(s,x,2.48,2.65,1.18,a,b,'ink' if i==0 else 'blue')
        if i<len(core)-1: line(s,x+2.65,3.07,x+3.15,3.07,'muted',True)
    for i,(a,b,source,caption) in enumerate(branches):
        x=M+source*3.15; line(s,x+1.325,3.66,x+1.325,3.82,'muted'); txt(s,x+.08,3.88,2.49,.28,caption,13,'muted',False,'center'); line(s,x+1.325,4.22,x+1.325,4.48,'muted',True); node(s,x,4.48,2.65,1.18,a,b,'teal')
    banner(s,'Trade-off',insight,'amber');return s

def implementation(d,title,subtitle,code,notes,insight):
    s=d.page('05 / Code and implementation',title,subtitle)
    rect(s,M,2.17,7.12,3.76,'ink',None,1); txt(s,M+.24,2.39,6.64,.27,'PYTHON  /  SQLITE',13,'93C5FD',True)
    txt(s,M+.24,2.91,6.64,2.75,code,19,'white',False,font=F['code'])
    for i,(a,b) in enumerate(notes): note(s,8.12,2.26+i*1.22,4.51,a,b,'amber' if i==2 else 'blue',18)
    banner(s,'Interview',insight);return s

def decision(d,title,subtitle,headers,rows,insight):
    s=d.page('06 / Decision reference',title,subtitle); xs=[M,3.80,7.90]; ws=[3.00,3.95,4.77]
    for i,v in enumerate(headers):
        txt(s,xs[i]+.10,2.20,ws[i]-.2,.4,v.upper(),15,'blue',True)
    for j,row in enumerate(rows):
        y=2.68+j*.84; line(s,M,y,W-M,y)
        for i,v in enumerate(row):txt(s,xs[i]+.10,y+.12,ws[i]-.20,.63,v,19,'ink',i==0)
    banner(s,'Principle',insight);return s
