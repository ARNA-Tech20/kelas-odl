"""Tambah modul Moodle baharu ke moodle.json.
Guna: python3 alat/kemas_moodle.py hasil.json
hasil.json: {"n":{"tcs":43,"dsa":27,"ai":27},"baru":[["ai","resource",123,"Tajuk"],...]}
n ialah bilangan modul yang dilihat di Moodle. Jika terlalu sedikit, halaman mungkin gagal dimuat dan tiada perubahan dibuat.
"""
import json,sys,datetime,os,re
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','moodle.json')
d=json.load(open(F,encoding='utf-8')); b=json.load(open(sys.argv[1],encoding='utf-8'))
hari=str((datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=8)).date())
for k in ('tcs','dsa','ai'):
    n=sum(x['k']==k for x in d['item'])
    if b['n'].get(k,0)<n*0.6: raise SystemExit(f"GAGAL: {k} hanya {b['n'].get(k,0)} modul, sepatutnya sekitar {n}. Tiada perubahan dibuat.")
ada={x['id'] for x in d['item']}; t=[]
for k,j,i,s in b['baru']:
    s=' '.join(str(s).split())[:90]; i=int(i)
    if k in ('tcs','dsa','ai') and re.fullmatch(r'[a-z]+',j) and s and i not in ada:
        x=dict(id=i,k=k,j=j,t=s,b=hari); d['item'].append(x); ada.add(i); t.append(x)
d['disemak']=hari
json.dump(d,open(F,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
print('BAHARU:',len(t))
for x in t: print(f"- {x['k'].upper()} | {x['j']} | {x['t']} | https://odlsystem.utm.my/26271/mod/{x['j']}/view.php?id={x['id']}")
