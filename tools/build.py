from pathlib import Path
import json,shutil
ROOT=Path(__file__).resolve().parents[1];site=ROOT/'site';data=site/'data';data.mkdir(exist_ok=True);index=[]
for p in sorted((ROOT/'results/cases').glob('*.json')):
 r=json.loads(p.read_text());i=r['input'];index.append({k:i[k]for k in ['id','origin_decimal','gap','query_profile','weight_profile']}|{'centered32':r['methods']['centered32']['ranking']['failure_count'],'raw64':r['methods']['raw64']['ranking']['failure_count'],'reversal32':r['methods']['raw32']['ranking']['reversals']})
assert len(index)==480
(data/'index.json').write_text(json.dumps(index,separators=(',',':'))+'\n');shutil.copytree(ROOT/'results/cases',data/'cases',dirs_exist_ok=True);shutil.copyfile(ROOT/'results/summary.json',data/'summary.json')
for name in ['SOURCE_LEDGER.md','PROTOCOL.md','FINDINGS.md','SEAL.json','READING_NOTES.md']:shutil.copyfile(ROOT/name,site/name)
(site/'.nojekyll').touch();(site/'404.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Missing context · Origin Margin</title><body style="font:18px Trebuchet MS;max-width:40rem;margin:12vh auto;padding:24px;background:#132b39;color:#eef3f4"><h1>This context address is missing.</h1><p>Choose an actual saved numerical case.</p><a style="color:#f2cf78" href="/origin-margin/">Return to Origin Margin</a></body></html>');print('Built480savedcontexts')

summary=json.loads((ROOT/'results/summary.json').read_text());items=[('raw32','Raw · binary32'),('centered32','Centered · binary32'),('factored32','Factored · binary32'),('sparse32','Sparse · binary32'),('raw64','Raw · binary64'),('centered64','Centered · binary64'),('factored64','Factored · binary64'),('sparse64','Sparse · binary64')]
svg=['<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 720 390" role="img" aria-labelledby="title desc"><title id="title">Strict-ranking failures by method and dtype</title><desc id="desc">Across 37,980 exact strict comparisons: raw binary32 loses 24,728, centered binary32 loses 20; raw binary64 loses 14,103. Factored and sparse controls in both dtypes and centered binary64 lose zero. Positions are on a linear count scale.</desc><rect width="720" height="390" fill="#132b39"/><g font-family="Trebuchet MS,sans-serif" font-size="14" fill="#eef3f4">']
for tick in [0,19000,37980]:
 x=200+440*tick/37980;svg.append(f'<path d="M{x} 25V340" stroke="#708895" stroke-width="0.5"/><text x="{x}" y="360" text-anchor="middle">{tick:,}</text>')
for i,(key,label)in enumerate(items):
 y=45+i*38;n=summary['methods'][key]['ranking_failures'];width=440*n/37980;color='#f2cf78'if key.startswith('centered')else'#c0ccd1';svg.append(f'<text x="184" y="{y+5}" text-anchor="end">{label}</text><rect x="200" y="{y-8}" width="{width}" height="18" fill="{color}"/><text x="{210+width}" y="{y+5}">{n:,}</text>')
svg.append('<text x="200" y="385">Lost strict comparisons / 37,980</text></g></svg>');(site/'failure-chart.svg').write_text(''.join(svg))
