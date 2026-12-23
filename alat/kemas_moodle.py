"""Gabung senarai modul Moodle ke moodle.json.
Guna: python3 alat/kemas_moodle.py senarai.json [YYYY-MM-DD]
senarai.json: {"tcs":[["resource",123,"Tajuk"],...],"dsa":[...],"ai":[...]}
"""
import json,sys,datetime,os,re
F=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','moodle.json')
def gabung(lama,baru,hari):
    if set(baru)!={'tcs','dsa','ai'}: raise SystemExit('Senarai mesti ada tcs, dsa dan ai')
    ada={x['id']:x for x in lama['item']}; tambah=[]
    for k in ('tcs','dsa','ai'):
        n=sum(x['k']==k for x in lama['item'])
        if len(baru[k])<n*0.6: raise SystemExit(f'{k}: hanya {len(baru[k])} modul, sebelum ini {n}. Mungkin halaman tidak dimuat. Tiada perubahan dibuat.')
        for j,i,t in baru[k]:
            i=int(i); t=' '.join(str(t).split())[:90]
            if not re.fullmatch(r'[a-z]+',j) or not t: continue
            if i not in ada:
                x=dict(id=i,k=k,j=j,t=t,b=hari); lama['item'].append(x); ada[i]=x; tambah.append(x)
    lama['disemak']=hari
    return tambah
if __name__=='__main__':
    d=json.load(open(F,encoding='utf-8')); b=json.load(open(sys.argv[1],encoding='utf-8'))
    h=sys.argv[2] if len(sys.argv)>2 else str((datetime.datetime.now(datetime.timezone.utc)+datetime.timedelta(hours=8)).date())
    t=gabung(d,b,h); json.dump(d,open(F,'w',encoding='utf-8'),ensure_ascii=False,indent=0)
    print(f'BAHARU: {len(t)}'); [print(f"- {x['k'].upper()} | {x['j']} | {x['t']} | https://odlsystem.utm.my/26271/mod/{x['j']}/view.php?id={x['id']}") for x in t]
