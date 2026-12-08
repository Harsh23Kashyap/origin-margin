"""Independent rational arithmetic and explicit nearest-even binary rounding.

Does not import the producer, struct or NumPy. Signed-zero distinctions are
retained by the producer but are not semantic endpoints of this checker.
"""
from pathlib import Path
from fractions import Fraction as F
import copy,json,math,sys,time
ROOT=Path(__file__).resolve().parents[1]
METHODS=[n+str(p)for n in ['raw','centered','factored','sparse']for p in [32,64]]
def neg(x):return '-inf'if x=='+inf'else '+inf'if x=='-inf'else 'nan'if x=='nan'else -x
def sign(x):return -1 if x=='-inf'or isinstance(x,F)and x<0 else 1
def rounded(value,bits):
 if isinstance(value,str):return value
 if not value:return F(0)
 precision,emin,emax=(24,-126,127)if bits==32 else(53,-1022,1023);negative=value<0;v=abs(value);n,d=v.numerator,v.denominator;e=n.bit_length()-d.bit_length()
 if(e>=0 and n<d<<e)or(e<0 and n<<(-e)<d):e-=1
 if e>emax:return '-inf'if negative else '+inf'
 exponent=max(e,emin);shift=precision-1-exponent
 q,r=divmod(n<<shift,d)if shift>=0 else divmod(n,d<<(-shift));denominator=d if shift>=0 else d<<(-shift)
 if r*2>denominator or r*2==denominator and q%2:q+=1
 if exponent==emax and q>=1<<precision:return '-inf'if negative else '+inf'
 scale=exponent-precision+1;result=F(q<<scale)if scale>=0 else F(q,1<<(-scale));return -result if negative else result
def arithmetic(a,b,op,bits):
 if op=='sub':return arithmetic(a,neg(b),'add',bits)
 if a=='nan'or b=='nan':return 'nan'
 if isinstance(a,str)or isinstance(b,str):
  if op=='add':
   if isinstance(a,str)and isinstance(b,str):return a if a==b else 'nan'
   return a if isinstance(a,str)else b
  if a==0 or b==0:return 'nan'
  return '-inf'if sign(a)*sign(b)<0 else '+inf'
 return rounded(a+b if op=='add'else a*b,bits)
def parsed(s):
 if s in ['nan','+inf','-inf']:return s
 x=float.fromhex(s);assert math.isfinite(x)and x.hex()==s;return F(*x.as_integer_ratio())
def equals(observed,wanted):assert parsed(observed)==wanted,(observed,str(wanted))
def model(q,ts,name,bits,origin):
 cv=lambda v:rounded(F(v),bits)
 add=lambda a,b:arithmetic(a,b,'add',bits)
 sub=lambda a,b:arithmetic(a,b,'sub',bits)
 mul=lambda a,b:arithmetic(a,b,'mul',bits)
 row_results=[];total=F(0);supported=True;encoded=None
 if name in ['raw','centered']:
  shift=origin if name=='centered'else 0;qs=[];ds=[[F(0)]*3]
  for t in q:
   x=cv(int(t['feature_id'])-shift);a=cv(abs(F(t['weight'])));qs.append([a,mul(a,x),mul(a,mul(x,x))])
  for t in ts:
   x=cv(int(t['feature_id'])-shift);b=cv(abs(F(t['weight'])));c=add(b,F(1));ds.append([sub(b,mul(c,mul(x,x))),mul(mul(F(2),c),x),neg(c)])
  encoded={'query':qs,'document':ds}
 for j,t in enumerate(q):
  if name=='sparse':
   matches=[u for u in ts if int(u['feature_id'])==int(t['feature_id'])];contribution=mul(cv(t['weight']),cv(matches[0]['weight']))if matches else F(0);total=add(total,contribution);row_results.append({'matched_id':matches[0]['feature_id']if matches else None,'contribution':contribution});continue
  if name in ['raw','centered']:values=[add(add(mul(qs[j][0],d[0]),mul(qs[j][1],d[1])),mul(qs[j][2],d[2]))for d in ds]
  else:
   values=[F(0)]
   for d in ts:
    delta=cv(int(t['feature_id'])-int(d['feature_id']));b=cv(abs(F(d['weight'])));values.append(mul(cv(abs(F(t['weight']))),sub(b,mul(add(b,F(1)),mul(delta,delta)))))
  if any(isinstance(v,str)for v in values):supported=False;row_results.append({'values':values,'selected':None,'selected_id':None,'selected_sign':None,'contribution':None,'unsupported':True});continue
  best=max(range(len(values)),key=lambda i:values[i]);dsign=1 if best==0 else sign(F(ts[best-1]['weight']));contribution=mul(mul(F(sign(F(t['weight']))),F(dsign)),values[best]);bad=isinstance(contribution,str);total=add(total,contribution);supported=supported and not bad;row_results.append({'values':values,'selected':best,'selected_id':None if best==0 else ts[best-1]['feature_id'],'selected_sign':dsign,'contribution':contribution,'unsupported':bad})
 return row_results,encoded,None if not supported or isinstance(total,str)else total,total

def verify_record(rec,row):
 assert rec['input']==row and rec['exact_expanded_construction_matches']is True
 target=[]
 for d in row['documents']:
  # Independent nested exact-key joins; no producer dictionaries/classes.
  v=sum((F(q['weight'])*F(t['weight'])for q in row['query']for t in d['tokens']if int(q['feature_id'])==int(t['feature_id'])),F(0));target.append(v)
  # Factored exact polynomial separately verifies the routing theorem in this cohort.
  total=F(0)
  for q in row['query']:
   choices=[(F(0),1)]
   for t in d['tokens']:
    a,b=abs(F(q['weight'])),abs(F(t['weight']));delta=int(q['feature_id'])-int(t['feature_id']);choices.append((a*(b-(b+1)*delta*delta),sign(F(t['weight']))))
   mag,s=max(choices,key=lambda x:x[0]);total+=sign(F(q['weight']))*s*mag
  assert total==v
 assert rec['exact_scores']==[str(v)for v in target]
 for method in METHODS:
  name,bits=method[:-2],int(method[-2:]);docs=rec['methods'][method]['documents'];assert len(docs)==16;observed=[]
  for d,entry,expected in zip(row['documents'],docs,target):
   rows,encoded,value,accumulator=model(row['query'],d['tokens'],name,bits,int(row['origin_decimal']));assert entry['document_id']==d['document_id']and entry['exact_score']==str(expected);assert len(entry['rows'])==len(row['query'])
   for q,actual,wanted in zip(row['query'],entry['rows'],rows):
    assert actual['query_id']==q['feature_id']
    if name=='sparse':assert actual['matched_id']==wanted['matched_id'];equals(actual['contribution'],wanted['contribution']);continue
    assert len(actual['candidate_values'])==len(wanted['values'])
    for a,b in zip(actual['candidate_values'],wanted['values']):equals(a,b)
    assert actual['selected_candidate']==wanted['selected']and actual['selected_id']==wanted['selected_id']and actual['selected_sign']==wanted['selected_sign']and actual['unsupported']==wanted['unsupported']
    if wanted['contribution']is None:assert actual['contribution']is None
    else:equals(actual['contribution'],wanted['contribution'])
   if encoded is None:assert entry['encoded']is None
   else:
    assert entry['encoded'].keys()==encoded.keys()
    for key in encoded:
     assert len(entry['encoded'][key])==len(encoded[key])
     for a,b in zip(entry['encoded'][key],encoded[key]):
      assert len(a)==len(b)==3
      for aa,bb in zip(a,b):equals(aa,bb)
   equals(entry['accumulator'],accumulator);assert entry['supported']==(value is not None)
   if value is None:assert entry['score']is None and entry['score_decimal']is None and entry['error']is None and entry['absolute_error']is None
   else:
    equals(entry['score'],value);assert F(entry['score_decimal'])==F(format(float.fromhex(entry['score']),'.17g'));assert entry['error']==str(value-expected)and entry['absolute_error']==str(abs(value-expected))
   assert entry['score_mismatch']==(value is None or value!=expected);observed.append(value)
  failures=[];splits=[];strict=tied=0
  for a in range(16):
   for b in range(a+1,16):
    if target[a]==target[b]:
     tied+=1
     if observed[a]is not None and observed[b]is not None and observed[a]!=observed[b]:splits.append([a,b])
    else:
     strict+=1;hi,lo=(a,b)if target[a]>target[b]else(b,a)
     if observed[hi]is None or observed[lo]is None:failures.append([hi,lo,'unsupported'])
     elif observed[hi]<=observed[lo]:failures.append([hi,lo,'tie'if observed[hi]==observed[lo]else'reversal'])
  r=rec['methods'][method]['ranking'];assert r=={'target_strict_pairs':strict,'failures':failures,'failure_count':len(failures),'reversals':sum(x[2]=='reversal'for x in failures),'collapsed_ties':sum(x[2]=='tie'for x in failures),'unsupported_pairs':sum(x[2]=='unsupported'for x in failures),'target_tied_pairs':tied,'spurious_tie_splits':splits}

def verify_summary(s,records):
 assert s['contexts']==480 and s['documents_per_context']==16 and s['scores_per_method']==7680
 for m in METHODS:
  groups=[r['methods'][m]for r in records];docs=[d for g in groups for d in g['documents']];ranks=[g['ranking']for g in groups];z=s['methods'][m]
  for key,val in [('score_mismatches',sum(d['score_mismatch']for d in docs)),('unsupported_scores',sum(not d['supported']for d in docs)),('maximum_finite_absolute_error',str(max(F(d['absolute_error'])for d in docs if d['absolute_error']is not None))),('contexts_with_ranking_failure',sum(r['failure_count']>0 for r in ranks)),('spurious_tie_splits',sum(len(r['spurious_tie_splits'])for r in ranks))]:assert z[key]==val,(m,key)
  for key,field in [('target_strict_pairs','target_strict_pairs'),('ranking_failures','failure_count'),('reversals','reversals'),('collapsed_ties','collapsed_ties'),('unsupported_pairs','unsupported_pairs'),('target_tied_pairs','target_tied_pairs')]:assert z[key]==sum(r[field]for r in ranks),(m,key)
  for param,key in [('origin_decimal','by_origin'),('gap','by_gap'),('query_profile','by_query_profile'),('weight_profile','by_weight_profile')]:
   assert set(z[key])=={str(r['input'][param])for r in records}
   for value,group in z[key].items():
    rs=[r['methods'][m]for r in records if str(r['input'][param])==value];assert group=={'contexts':len(rs),'score_mismatches':sum(d['score_mismatch']for g in rs for d in g['documents']),'unsupported_scores':sum(not d['supported']for g in rs for d in g['documents']),'ranking_failures':sum(g['ranking']['failure_count']for g in rs),'target_strict_pairs':sum(g['ranking']['target_strict_pairs']for g in rs)}
 for bits in [32,64]:
  pairs=[(r['methods'][f'centered{bits}'],r['methods'][f'raw{bits}'])for r in records]
  for endpoint in ['ranking','score_mismatch_counts']:
   vals=[a['ranking']['failure_count']-b['ranking']['failure_count']if endpoint=='ranking'else sum(d['score_mismatch']for d in a['documents'])-sum(d['score_mismatch']for d in b['documents'])for a,b in pairs];assert s['centered_vs_raw'][str(bits)][endpoint]=={'improved':sum(v<0 for v in vals),'equal':sum(v==0 for v in vals),'worsened':sum(v>0 for v in vals)}
def main(folder):
 started=time.perf_counter();inputs=json.loads((ROOT/'inputs/cases.json').read_text());assert len(inputs)==480;records=[]
 for row in inputs:
  rec=json.loads((folder/'cases'/f"{row['id']:04d}.json").read_text());verify_record(rec,row);records.append(rec)
 summary=json.loads((folder/'summary.json').read_text());verify_summary(summary,records)
 base=records[0];mutants=[]
 def mutant(name,fn):
  r=copy.deepcopy(base);fn(r);mutants.append((name,r))
 mutant('input-identity',lambda r:r['input'].update(origin_decimal='99'))
 mutant('dtype-candidate',lambda r:r['methods']['raw32']['documents'][1]['rows'][0]['candidate_values'].__setitem__(1,'0x1.0000000000000p+8'))
 mutant('argmax',lambda r:r['methods']['centered64']['documents'][1]['rows'][0].update(selected_candidate=0))
 mutant('selected-sign',lambda r:r['methods']['centered64']['documents'][1]['rows'][0].update(selected_sign=99))
 mutant('signed-contribution',lambda r:r['methods']['factored64']['documents'][1]['rows'][0].update(contribution='0x1.0000000000000p+8'))
 mutant('score',lambda r:r['methods']['sparse32']['documents'][1].update(score='0x1.0000000000000p+8'))
 mutant('ranking',lambda r:r['methods']['sparse64']['ranking'].update(failure_count=99))
 mutant('denominator',lambda r:r['methods']['raw64']['ranking'].update(target_strict_pairs=999))
 rejected=[]
 for name,r in mutants:
  try:verify_record(r,inputs[0])
  except AssertionError:rejected.append(name)
  else:raise AssertionError('Undetected corruption: '+name)
 report={'contexts_checked':480,'document_scores_per_method':7680,'numeric_methods':8,'exact_constructions_checked':7680,'all_candidate_values_encoded_vectors_rows_scores_rankings_and_summary_groups_checked':True,'corruptions_rejected':rejected,'elapsed_seconds':time.perf_counter()-started,'independence':'Exact nested sparse joins, pairwise rational polynomial oracle and integer nearest-even IEEE rounding; no producer, struct, NumPy or native floating arithmetic for computed results. Float decoding/conversion only. Shared formulas and declared operation order. Signed-zero distinctions are excluded from numerical equality checks.'};(ROOT/'analysis').mkdir(exist_ok=True);(ROOT/'analysis'/(folder.name+'-independent.json')).write_text(json.dumps(report,indent=2)+'\n');print(json.dumps(report,indent=2))
if __name__=='__main__':main(Path(sys.argv[1])if len(sys.argv)>1 else ROOT/'results')
