from pathlib import Path
import json, subprocess, collections
def get(route):
    return json.loads(subprocess.check_output(['gh','api',route]))
repos = json.loads(subprocess.check_output(['gh','api','--paginate','--slurp','users/lowpoint01/repos?type=owner&per_page=100']))
public = [r for page in repos for r in page if not r['private']]
metrics = [(len(public),'Public repos'),(sum(r['stargazers_count'] for r in public),'Stars'),(sum(r['forks_count'] for r in public),'Forks')]
counts = collections.Counter()
for project in ['welopc.com','JARVIS-OS','yudun']:
    counts.update(get('repos/lowpoint01/'+project+'/languages'))
top = counts.most_common(4)
total = sum(counts.values())
top.append(('Other', total-sum(v for _,v in top)))
svg = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1000 232" width="1000" height="232">
<rect width="1000" height="232" rx="20" fill="#0b1426"/>
<g font-family="Verdana, sans-serif" fill="#f0f6ff">''']
for i,(value,label) in enumerate(metrics):
    x=40+320*i
    svg.append(f'<text font-size="38" font-weight="bold" x="{x}" y="67">{value}</text><text font-size="20" x="{x+92}" y="64" fill="#bccde3">{label}</text>')
svg.append('<text x="40" y="120" font-size="16" letter-spacing="2" fill="#a4b9d9">WelOPC + JARVIS-OS + Yudun   /   LANGUAGE BYTES</text>')
x=40
for i,((lang,value),color) in enumerate(zip(top,['#5adac6','#ffcc6a','#7baaff','#bd93ff','#92a2bc'])):
    frac=value/total
    w=frac*920
    svg.append(f'<rect x="{x:.2f}" y="140" width="{max(w-2,0):.2f}" height="12" rx="4" fill="{color}"/><text x="{[40,220,455,665,808][i]}" y="198" font-size="18" fill="{color}">{lang} {frac:.1%}</text>')
    x+=w
Path('assets/stats.svg').write_text(''.join(svg)+'</g></svg>\n', encoding='utf8',newline='\n')
