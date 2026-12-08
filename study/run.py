"""Literal Signed MaxSim component audit; every dtype operation rounds separately."""
from pathlib import Path
from fractions import Fraction
import argparse,hashlib,json,math,platform,struct,time
ROOT=Path(__file__).resolve().parents[1]
ORIGINS=[0,*[2**p for p in [4,8,12,16,24,32,48,53,60]]]
METHODS=[f'{name}{bits}'for name in ['raw','centered','factored','sparse']for bits in [32,64]]
def save(p,v):p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(v,sort_keys=True,separators=(',',':'),allow_nan=False)+'\n')
def hx(x):return 'nan'if math.isnan(x)else '+inf'if x==math.inf else '-inf'if x==-math.inf else x.hex()
def exact(x):return str(x)
def validate(row):
 for key,limit in [('id',range(1,481)),('gap',[1,16,256]),('query_profile',range(8)),('weight_profile',range(2))]:
  if type(row.get(key))is not int or row[key]not in limit:raise ValueError('Invalid '+key)
 o=row.get('origin_decimal')
 if not isinstance(o,str)or o not in list(map(str,ORIGINS)):raise ValueError('Invalid exact origin')
 if not isinstance(row.get('query'),list)or not 1<=len(row['query'])<=3:raise ValueError('Invalid query')
 docs=row.get('documents')
 if not isinstance(docs,list)or len(docs)!=16 or [d.get('document_id')for d in docs]!=list(range(16)):raise ValueError('Invalid document collection')
 for tokens in [row['query'],*[d.get('tokens')for d in docs]]:
  if not isinstance(tokens,list):raise ValueError('Invalid tokens')
  offsets=[]
  for t in tokens:
   off=t.get('offset');w=t.get('weight');fid=t.get('feature_id')
   if type(off)is not int or not 1<=off<=8 or fid!=str(int(o)+row['gap']*off):raise ValueError('Invalid exact feature ID')
   if not isinstance(w,str):raise ValueError('Weight must be an exact rational string')
   try:v=Fraction(w)
   except (ValueError,ZeroDivisionError):raise ValueError('Invalid rational weight')
   if str(v)!=w or v==0 or abs(v)>4 or v.denominator not in [1,2,4]:raise ValueError('Invalid dyadic weight')
   offsets.append(off)
  if offsets!=sorted(set(offsets)):raise ValueError('Duplicate or unordered feature')
class Float:
 def __init__(self,bits):self.bits=bits
 def cast(self,x):
  value=float(x)
  if self.bits==64:return value
  try:return struct.unpack('!f',struct.pack('!f',value))[0]
  except OverflowError:return math.copysign(math.inf,value)
 def add(self,a,b):return self.cast(a+b)
 def sub(self,a,b):return self.cast(a-b)
 def mul(self,a,b):return self.cast(a*b)
 def query(self,t,origin):
  x=self.cast(int(t['feature_id'])-origin);a=self.cast(abs(Fraction(t['weight'])));return[a,self.mul(a,x),self.mul(a,self.mul(x,x))]
 def document(self,t,origin):
  y=self.cast(int(t['feature_id'])-origin);b=self.cast(abs(Fraction(t['weight'])));c=self.add(b,1.0);return[self.sub(b,self.mul(c,self.mul(y,y))),self.mul(self.mul(2.0,c),y),-c]
 def dot(self,q,d):return self.add(self.add(self.mul(q[0],d[0]),self.mul(q[1],d[1])),self.mul(q[2],d[2]))
def sign(t):return -1 if Fraction(t['weight'])<0 else 1
def reference(query,tokens):
 d={t['feature_id']:Fraction(t['weight'])for t in tokens};return sum((Fraction(q['weight'])*d.get(q['feature_id'],0)for q in query),Fraction(0))
def exact_embedding(query,tokens):
 total=Fraction(0)
 for q in query:
  i=int(q['feature_id']);a=abs(Fraction(q['weight']));vector=[a,a*i,a*i*i];candidates=[(Fraction(0),1)]
  for d in tokens:
   j=int(d['feature_id']);b=abs(Fraction(d['weight']));c=b+1;coefs=[b-c*j*j,2*c*j,-c];candidates.append((sum(x*y for x,y in zip(vector,coefs)),sign(d)))
  magnitude,ds=max(candidates,key=lambda x:x[0]);total+=sign(q)*ds*magnitude
 return total
def numeric(query,tokens,name,bits,origin):
 f=Float(bits);rows=[];total=0.0;unsupported=False;encoded=None
 if name in ['raw','centered']:
  offset=origin if name=='centered'else 0;qv=[f.query(t,offset)for t in query];dv=[[0.0]*3,*[f.document(t,offset)for t in tokens]];encoded={'query':[[hx(v)for v in row]for row in qv],'document':[[hx(v)for v in row]for row in dv]}
 for qi,q in enumerate(query):
  if name=='sparse':
   match=next((d for d in tokens if d['feature_id']==q['feature_id']),None);value=f.mul(f.cast(Fraction(q['weight'])),f.cast(Fraction(match['weight'])))if match else 0.0;rows.append({'query_id':q['feature_id'],'matched_id':match['feature_id']if match else None,'contribution':hx(value)});total=f.add(total,value);continue
  if name in ['raw','centered']:values=[f.dot(qv[qi],d)for d in dv]
  else:
   a=f.cast(abs(Fraction(q['weight'])));values=[0.0]
   for d in tokens:
    delta=f.cast(int(q['feature_id'])-int(d['feature_id']));b=f.cast(abs(Fraction(d['weight'])));value=f.mul(a,f.sub(b,f.mul(f.add(b,1.0),f.mul(delta,delta))));values.append(value)
  row={'query_id':q['feature_id'],'candidate_values':[hx(v)for v in values]}
  if any(not math.isfinite(v)for v in values):row.update(selected_candidate=None,selected_id=None,selected_sign=None,contribution=None,unsupported=True);unsupported=True
  else:
   k=max(range(len(values)),key=values.__getitem__);ds=1 if k==0 else sign(tokens[k-1]);value=f.mul(f.mul(float(sign(q)),float(ds)),values[k]);row.update(selected_candidate=k,selected_id=None if k==0 else tokens[k-1]['feature_id'],selected_sign=ds,contribution=hx(value),unsupported=not math.isfinite(value));total=f.add(total,value);unsupported=unsupported or not math.isfinite(value)
  rows.append(row)
 if not math.isfinite(total):unsupported=True
 return {'rows':rows,'encoded':encoded,'score':None if unsupported else hx(total),'score_decimal':None if unsupported else format(total,'.17g'),'supported':not unsupported,'accumulator':hx(total)}
def ranking(documents,targets):
 strict=[];splits=[];denominator=0;exact_ties=0
 for a in range(16):
  for b in range(a+1,16):
   x,y=targets[a],targets[b];sa,sb=documents[a]['score'],documents[b]['score']
   if x==y:
    exact_ties+=1
    if sa is not None and sb is not None and float.fromhex(sa)!=float.fromhex(sb):splits.append([a,b])
   else:
    denominator+=1;hi,lo=(a,b)if x>y else(b,a);h,l=documents[hi]['score'],documents[lo]['score']
    if h is None or l is None:strict.append([hi,lo,'unsupported'])
    elif float.fromhex(h)==float.fromhex(l):strict.append([hi,lo,'tie'])
    elif float.fromhex(h)<float.fromhex(l):strict.append([hi,lo,'reversal'])
 return {'target_strict_pairs':denominator,'failures':strict,'failure_count':len(strict),'reversals':sum(r[2]=='reversal'for r in strict),'collapsed_ties':sum(r[2]=='tie'for r in strict),'unsupported_pairs':sum(r[2]=='unsupported'for r in strict),'target_tied_pairs':exact_ties,'spurious_tie_splits':splits}
def evaluate(row):
 validate(row);q=row['query'];targets=[reference(q,d['tokens'])for d in row['documents']];assert all(exact_embedding(q,d['tokens'])==v for d,v in zip(row['documents'],targets));result={'input':row,'exact_scores':[str(v)for v in targets],'exact_expanded_construction_matches':True,'methods':{}}
 for method in METHODS:
  name=method[:-2];bits=int(method[-2:]);docs=[]
  for d,target in zip(row['documents'],targets):
   numeric_result=numeric(q,d['tokens'],name,bits,int(row['origin_decimal']));score=numeric_result['score'];error=None if score is None else Fraction.from_float(float.fromhex(score))-target;numeric_result.update(document_id=d['document_id'],exact_score=str(target),score_mismatch=error is None or error!=0,error=None if error is None else str(error),absolute_error=None if error is None else str(abs(error)));docs.append(numeric_result)
  result['methods'][method]={'documents':docs,'ranking':ranking(docs,targets)}
 return result
def summarize(records):
 summary={'contexts':len(records),'documents_per_context':16,'scores_per_method':16*len(records),'methods':{},'centered_vs_raw':{}}
 for m in METHODS:
  docs=[d for r in records for d in r['methods'][m]['documents']];ranks=[r['methods'][m]['ranking']for r in records];errors=[Fraction(d['absolute_error'])for d in docs if d['absolute_error']is not None];summary['methods'][m]={'score_mismatches':sum(d['score_mismatch']for d in docs),'unsupported_scores':sum(not d['supported']for d in docs),'maximum_finite_absolute_error':str(max(errors,default=Fraction(0))),'target_strict_pairs':sum(r['target_strict_pairs']for r in ranks),'ranking_failures':sum(r['failure_count']for r in ranks),'reversals':sum(r['reversals']for r in ranks),'collapsed_ties':sum(r['collapsed_ties']for r in ranks),'unsupported_pairs':sum(r['unsupported_pairs']for r in ranks),'target_tied_pairs':sum(r['target_tied_pairs']for r in ranks),'spurious_tie_splits':sum(len(r['spurious_tie_splits'])for r in ranks),'contexts_with_ranking_failure':sum(r['failure_count']>0 for r in ranks),'by_origin':{},'by_gap':{},'by_query_profile':{},'by_weight_profile':{}}
  for param,key in [('origin_decimal','by_origin'),('gap','by_gap'),('query_profile','by_query_profile'),('weight_profile','by_weight_profile')]:
   for value in sorted({r['input'][param]for r in records},key=lambda x:int(x)):
    selected=[r['methods'][m]for r in records if r['input'][param]==value];summary['methods'][m][key][str(value)]={'contexts':len(selected),'score_mismatches':sum(d['score_mismatch']for s in selected for d in s['documents']),'unsupported_scores':sum(not d['supported']for s in selected for d in s['documents']),'ranking_failures':sum(s['ranking']['failure_count']for s in selected),'target_strict_pairs':sum(s['ranking']['target_strict_pairs']for s in selected)}
 for bits in [32,64]:
  diffs=[r['methods'][f'centered{bits}']['ranking']['failure_count']-r['methods'][f'raw{bits}']['ranking']['failure_count']for r in records];score_diffs=[sum(d['score_mismatch']for d in r['methods'][f'centered{bits}']['documents'])-sum(d['score_mismatch']for d in r['methods'][f'raw{bits}']['documents'])for r in records];summary['centered_vs_raw'][str(bits)]={'ranking':{'improved':sum(x<0 for x in diffs),'equal':sum(x==0 for x in diffs),'worsened':sum(x>0 for x in diffs)},'score_mismatch_counts':{'improved':sum(x<0 for x in score_diffs),'equal':sum(x==0 for x in score_diffs),'worsened':sum(x>0 for x in score_diffs)}}
 return summary
def main(out):
 start=time.perf_counter();seal=json.loads((ROOT/'SEAL.json').read_text())
 for name,digest in seal['files'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
 records=[]
 for row in json.loads((ROOT/'inputs/cases.json').read_text()):r=evaluate(row);records.append(r);save(out/'cases'/f"{row['id']:04d}.json",r)
 report=summarize(records);save(out/'summary.json',report);save(ROOT/'analysis'/(out.name+'-environment.json'),{'python':platform.python_version(),'platform':platform.platform(),'elapsed_seconds':time.perf_counter()-start,'arithmetic':'Explicitly rounded elementary operations, binary32 struct emulation and Python binary64, no FMA/BLAS/GPU.'});print(json.dumps({k:v for k,v in report.items()if k!='methods'},indent=2));print(json.dumps({m:{k:v for k,v in s.items()if not k.startswith('by_')}for m,s in report['methods'].items()},indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--out',type=Path,default=ROOT/'results');main(p.parse_args().out)
