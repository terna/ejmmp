"""Generate a self-contained field guide without executing the notebook."""
import argparse, ast, hashlib, json, re, textwrap
from pathlib import Path
from datetime import datetime
from zoneinfo import ZoneInfo
import yaml
base=Path(__file__).resolve().parent
model_dir = base.parent
ap=argparse.ArgumentParser(description=__doc__)
ap.add_argument('notebook',nargs='?',type=Path,default=model_dir/'modelEU27_annotated.ipynb')
ap.add_argument('config',nargs='?',type=Path,default=model_dir/'modelEU27.yaml')
ap.add_argument('--out',type=Path,default=model_dir/'docs/index.html')
args=ap.parse_args()
def read(p):return p.read_text(encoding='utf8')
nb=json.loads(read(args.notebook))
cards=json.loads(read(base/'cards.json'))
config=yaml.safe_load(read(args.config))
symbols={}
for line in read(base/'symbols.txt').splitlines():
 if not line:continue
 if line.startswith('# '):section=line[2:];continue
 name,definition=line.split('|',1)
 if name in symbols:raise ValueError(name)
 symbols[name]=[section,definition]
for line in read(base/'equations.txt').splitlines():
 if line.startswith('@'):
  entry=cards[line[1:]]
  entry['math']=[]
 elif line:entry['math'].append(line)
for key,entry in cards.items():
 if not entry.get('math'):raise ValueError('Missing equations for '+key)
found=set()
events=[]
excluded=[]
for i,cell in enumerate(nb['cells'],1):
 if cell['cell_type']!='code':continue
 src=''.join(cell['source'])
 stack=[]
 for j,line in enumerate(src.splitlines(),1):
  m=re.fullmatch(r'\s*# @(DOC|END) ([\w-]+)\s*',line)
  if m:
   tag,k=m.groups()
   if tag=='DOC':
    if k in found or k not in cards:raise ValueError(f'Duplicate or unknown ID {k}')
    found.add(k);stack.append((k,j+1,[],[]))
   else:
    if not stack or stack[-1][0]!=k:raise ValueError(f'Bad end at {i}:{j}')
    key,start,lines,nums=stack.pop()
    body='\n'.join(lines).rstrip()
    d=cards[k]
    d.update(cell=i,start=start,end=j-1,lines=lines,nums=nums,
             review=hashlib.sha256(body.encode()).hexdigest()!=d['baseline'])
    d['names']=re.findall(r'^\s*(?:class|def)\s+(\w+)',body,re.M)
    d['defs']=list(dict.fromkeys(re.findall(r'^\s*def\s+(\w+)',body,re.M)))
    d['names']=list(dict.fromkeys(d['names']))
    if any(x not in cards for x in d['refs']):raise ValueError(k)
   continue
  for k,_,ls,ns in stack:ls.append(line);ns.append(j)
  if re.match(r'\s*def ',line) and not stack:excluded.append(line.strip().split('(')[0])
  call=re.search(r'\.(Barrier|allgather|gather|reduce|Reduce|Split_type|Allocate_shared|Free)\(',line)
  if call and not line.lstrip().startswith('#'):
   events.append([stack[-1][0] if stack else '',i,j,call[1],line.strip()])
 if stack:raise ValueError(f'Unclosed marker in cell {i}')
if set(cards)!=found:raise ValueError('Missing markers: '+str(set(cards)-found))
payload=json.dumps(dict(symbols=symbols,cards=cards,events=events,config=config,name=args.notebook.name),ensure_ascii=False).replace('<',r'\u003c')
args.out.parent.mkdir(parents=True,exist_ok=True)
now = datetime.now(ZoneInfo('Europe/Rome')).replace(microsecond=0)
stamp = now.strftime('%Y-%m-%d %H:%M:%S %Z')
template = read(base/'template.html').replace('{{ISO}}', now.isoformat()).replace('{{STAMP}}', stamp)
from buildMaps import build_maps
page = template.replace('/*PAYLOAD*/', payload).replace('<!--EXPLORE-->', build_maps(cards))
args.out.write_text(page, encoding='utf8')
print('Atlas generated', stamp)
print(len(found),'cards. Outside markers:',excluded,'Review:',[k for k in cards if cards[k]['review']])
