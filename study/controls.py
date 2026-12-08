"""Analytic component fixtures, rounding boundaries and malformed fixture rejection."""
from pathlib import Path
from fractions import Fraction as F
import copy,json
from run import numeric,validate,Float
from check import rounded,parsed
ROOT=Path(__file__).resolve().parents[1]
def tokens(items):return[{'feature_id':str(i),'offset':i,'weight':str(v)}for i,v in items]
fixtures=[([(1,2)],[],0),([(1,2)],[(1,3)],6),([(1,-2)],[(1,3)],-6),([(1,2)],[(1,-3)],-6),([(1,-2)],[(1,-3)],6),([(1,2)],[(2,3)],0),([(1,1),(2,-2)],[(1,3),(2,1)],1),([(1,-1),(2,1)],[(2,-2),(3,1)],-2)]
for q,d,target in fixtures:
 for method in ['raw','centered','factored','sparse']:
  for bits in [32,64]:
   r=numeric(tokens(q),tokens(d),method,bits,0);assert r['supported']and parsed(r['score'])==target,(q,d,method,bits,r)
rounding=[(F(1)+F(1,2**24),32,F(1)),(F(1)+F(3,2**24),32,F(1)+F(1,2**22)),(F(1,2**150),32,F(0)),(F(3,2**150),32,F(1,2**148)),((F(2)-F(1,2**24))*2**127,32,'+inf'),(F(1)+F(1,2**53),64,F(1)),(F(1)+F(3,2**53),64,F(1)+F(1,2**51)),(-F(1,2**1075),64,F(0))]
for value,bits,expected in rounding:
 assert rounded(value,bits)==expected
 from run import hx
 assert parsed(hx(Float(bits).cast(value)))==expected
base=json.loads((ROOT/'inputs/cases.json').read_text())[0];invalid=[]
def bad(fn):r=copy.deepcopy(base);fn(r);invalid.append(r)
bad(lambda r:r.update(id=True));bad(lambda r:r.update(gap=0));bad(lambda r:r.update(query_profile=8));bad(lambda r:r.update(weight_profile=2));bad(lambda r:r.update(origin_decimal='00'));bad(lambda r:r.update(query=[]));bad(lambda r:r['query'][0].update(feature_id='99'));bad(lambda r:r['query'].append(copy.deepcopy(r['query'][0])));bad(lambda r:r['query'][0].update(weight='0'));bad(lambda r:r['query'][0].update(weight='1/3'));bad(lambda r:r['query'][0].update(weight=1.0));bad(lambda r:r['documents'].pop())
for r in invalid:
 try:validate(r)
 except ValueError:pass
 else:raise AssertionError('Malformed fixture accepted')
report={'analytic_pairs':len(fixtures),'analytic_numeric_checks':len(fixtures)*8,'rounding_boundaries':len(rounding),'invalid_fixtures_rejected':len(invalid)};(ROOT/'analysis').mkdir(exist_ok=True);(ROOT/'analysis/controls.json').write_text(json.dumps(report,indent=2)+'\n');print(report)
