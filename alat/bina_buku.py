"""Bina buku/b1.json hingga b5.json daripada buku/sumber/*.md, kemudian kemas kini versi simpanan dalam sw.js.
Guna: pip install markdown pygments, kemudian python3 alat/bina_buku.py
Jawapan dalam "Answer key" dipindahkan ke hujung bab masing-masing sebagai butang "Tunjuk jawapan".
"""
import glob,hashlib,json,os,re
import markdown
A=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..')
def html(s):
    s=re.sub(r'```latex\n.*?```','`similarity(a, b) = (a · b) / (|a| × |b|)`',s,flags=re.S)
    h=markdown.markdown(s,extensions=['tables','fenced_code','codehilite','sane_lists'],extension_configs={'codehilite':{'guess_lang':False}})
    h=h.replace('<a href="http','<a target="_blank" rel="noopener" href="http')
    return h.replace('<table>','<div class="tb" tabindex="0"><table>').replace('</table>','</table></div>')
def jawab(s): return '<details class="jw"><summary>Tunjuk jawapan</summary>'+html(s)+'</details>'
for f in sorted(glob.glob(os.path.join(A,'buku/sumber/*.md'))):
    n=os.path.basename(f)[0]; s=open(f,encoding='utf-8').read()
    tajuk=re.match(r'# (.*)',s).group(1).split(':')[0]
    bah=[(m.group(1),m.group(2).strip()) for m in re.finditer(r'^## (.*?)\n(.*?)(?=^## |\Z)',re.sub(r'(```.*?```)',lambda m:m.group(1).replace('\n#','\n\0'),s,flags=re.S),re.S|re.M)]
    bah=[(t,b.replace('\0','#')) for t,b in bah]; d=dict(bah); kunci=d['Answer key']
    kuiz=kunci.split('### Final quiz')[1]; ex=dict(re.findall(r'\*\*Chapter (\d+)\*\*\n(.*?)(?=\*\*Chapter|\Z)',kunci.split('### Final quiz')[0],re.S))
    out=[]
    for t,b in bah:
        if t=='Answer key': continue
        m=re.match(r'Chapter (\d+): (.*)',t); h=html(b)
        if m and m.group(1) in ex: h+=jawab(ex.pop(m.group(1)))
        if t=='Final quiz':
            k,_,akhir=kuiz.strip().rpartition('\n\n'); akhir=akhir if not re.match(r'\d+\. ',akhir) else ''
            h+=jawab(k if akhir else kuiz)+(html(akhir) if akhir else '')
        out.append({'n':m.group(1) if m else '','t':m.group(2) if m else t,'h':h})
    assert not ex,(f,ex)
    json.dump({'t':tajuk,'b':out},open(os.path.join(A,f'buku/b{n}.json'),'w',encoding='utf-8'),ensure_ascii=False,separators=(',',':'))
    print(n,tajuk,len(out),'bahagian')
p=os.path.join(A,'sw.js'); sw=open(p,encoding='utf-8').read(); H=hashlib.sha1()
for g in ['index.html','buku/index.html']+[f'buku/b{i}.json' for i in range(1,6)]: H.update(open(os.path.join(A,g),'rb').read())
H.update(re.sub(r"V='kelas-\w+'",'',sw).encode())
open(p,'w',encoding='utf-8').write(re.sub(r"V='kelas-\w+'",f"V='kelas-{H.hexdigest()[:8]}'",sw,count=1))
