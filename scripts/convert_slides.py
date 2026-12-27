import fitz,glob,re, pathlib,json,subprocess,concurrent.futures,os,sys,hashlib
from PIL import Image
root=pathlib.Path(__file__).resolve().parents[1]
source=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else root/"source"
(root/"docs/assets/slides").mkdir(parents=True,exist_ok=True)
jobs=[]
for f in glob.glob(str(source/'*.pdf')):
 n=int(re.search(r'Lecture (\d+)',f).group(1))
 d=fitz.open(f)
 for i,p in enumerate(d):
  jobs.append((f,n,i))
def extract(j):
 f,n,i=j
 with fitz.open(f) as d:
  p=d[i]; t=p.get_text().strip(); pix=p.get_pixmap(matrix=fitz.Matrix(1.25,1.25),alpha=False)
  im=Image.frombytes("RGB",(pix.width,pix.height),pix.samples)
  out=root/f'docs/assets/slides/{n:02d}-{i+1:02d}.webp'; im.save(out,quality=79,method=2)
  mode='text'
  if len(t)<80:
   mode='ocr'
   try:
    import io
    buf=io.BytesIO(); im.save(buf,format='PNG')
    r=subprocess.run(['tesseract','stdin','stdout','--psm','11'],input=buf.getvalue(),capture_output=True,timeout=25,env={**os.environ,'OMP_THREAD_LIMIT':'1'})
    t=r.stdout.decode(errors='replace').strip()
   except Exception: mode='visual review'
  return dict(lecture=n,page=i+1,text=t,mode=mode,image=out.name)
if not jobs: raise SystemExit('No matching lecture PDFs; supply the private source directory.')
with concurrent.futures.ThreadPoolExecutor(max_workers=7) as e:
 records=list(e.map(extract,jobs))
(root/'metadata/slide-inventory.json').write_text(json.dumps([{'lecture':r['lecture'],'slide':r['page'],'extraction':r['mode'],'image':r['image'],'extracted_text':r['text']} for r in sorted(records,key=lambda a:(a['lecture'],a['page']))],ensure_ascii=False,indent=2))
