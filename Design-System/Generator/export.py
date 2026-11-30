"""Export PPTX to PDF using a local LibreOffice installation."""
import argparse, shutil, subprocess
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('pptx');p.add_argument('--outdir',default='.');a=p.parse_args()
exe=shutil.which('libreoffice') or shutil.which('soffice')
if not exe: raise SystemExit('Install LibreOffice and add soffice to PATH.')
source=Path(a.pptx).resolve(); out=Path(a.outdir).resolve();out.mkdir(parents=True,exist_ok=True)
subprocess.run([exe,'--headless','--convert-to','pdf','--outdir',str(out),str(source)],check=True)
if not (out/(source.stem+'.pdf')).is_file(): raise SystemExit('PDF was not produced')
