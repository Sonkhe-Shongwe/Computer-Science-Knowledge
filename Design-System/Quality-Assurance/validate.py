"""Structural checks for an editable deck and its exported PDF; visual review is separate."""
import argparse, hashlib, json, zipfile
from pathlib import Path
import fitz
from pptx import Presentation

def verify(pptx,pdf):
    p=Presentation(pptx); doc=fitz.open(pdf); errors=[]
    with zipfile.ZipFile(pptx) as z:
        if z.testzip(): errors.append('Corrupt PPTX ZIP member')
    if not 1<=len(p.slides)<=20: errors.append('Slide count outside standard')
    if len(p.slides)!=len(doc): errors.append('PDF page count mismatch')
    if abs(p.slide_width/p.slide_height-16/9)>0.001: errors.append('Not 16:9')
    for i,s in enumerate(p.slides,1):
        for a in s.shapes:
            if min(a.left,a.top)<-100 or a.left+a.width>p.slide_width+100 or a.top+a.height>p.slide_height+100:
                errors.append(f'Slide {i}: object exceeds canvas')
        if i<=len(doc) and not doc[i-1].get_text().strip(): errors.append(f'Page {i}: no extractable text')
    return {'pptx_slides':len(p.slides),'pdf_pages':len(doc),'native_shapes':sum(len(s.shapes) for s in p.slides),'sha256':{Path(f).suffix[1:]:hashlib.sha256(Path(f).read_bytes()).hexdigest() for f in (pptx,pdf)},'errors':errors,'pass':not errors}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('pptx');ap.add_argument('pdf');a=ap.parse_args();r=verify(a.pptx,a.pdf);print(json.dumps(r,indent=2));raise SystemExit(not r['pass'])
