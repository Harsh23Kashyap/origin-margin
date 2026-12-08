from pathlib import Path
import json,struct,subprocess
ROOT=Path(__file__).resolve().parents[1]
subprocess.run(['node','--check',str(ROOT/'site/app.js')],check=True)
index=json.loads((ROOT/'site/data/index.json').read_text());assert len(index)==480 and {r['id']for r in index}==set(range(1,481))
for key,n in [('centered32',10),('raw64',192),('reversal32',37)]:assert sum(r[key]>0 for r in index)==n
values=set()
def walk(v):
 if isinstance(v,dict):
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
 elif isinstance(v,str)and(v.startswith(('0x','-0x'))and 'p'in v):values.add(v)
for p in (ROOT/'results/cases').glob('*.json'):
 assert p.read_bytes()==(ROOT/'site/data/cases'/p.name).read_bytes();walk(json.loads(p.read_text()))
fixtures={s:struct.pack('!d',float.fromhex(s)).hex()for s in values}
s=(ROOT/'site/app.js').read_text();decode=s[s.index('function decode('):s.index('function readable(')]
check=decode+'''\nconst fs=require('fs'),fixtures=JSON.parse(fs.readFileSync(0,'utf8'));for(const[s,expected]of Object.entries(fixtures)){const b=Buffer.alloc(8);b.writeDoubleBE(decode(s));if(b.toString('hex')!==expected)throw Error(s);}console.log('Verified every distinct saved float hex decoder bit pattern: '+Object.keys(fixtures).length);'''
subprocess.run(['node','-e',check],input=json.dumps(fixtures),text=True,check=True)
assert (ROOT/'results/summary.json').read_bytes()==(ROOT/'site/data/summary.json').read_bytes()
print('All480case IDs, filter counts and saved site bytes passed.')
