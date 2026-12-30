from pathlib import Path
import json,re,html
read=lambda f:Path(f).read_text()
mega=read('base.html').replace('5vh auto','0 auto')
rows=read('lotofacil.csv').splitlines()
ids=json.loads(re.search(r'ids=np.array\((\[.*?\])',read('estudo_lf.py'))[1])
special=[[i,rows[i].split(',')[1],list(map(int,rows[i].split(',')[2:]))] for i in ids]
lf=re.sub('const editions=.*','const editions='+json.dumps(special),mega)
lf=re.sub('const study=.*','const study='+read('lf.json'),lf)
for a,b in [
('Mega da Virada','Lotofácil da Independência'),('da Virada','da Independência'),('Na Virada','Na Independência'),('megasena','lotofacil'),
('2.599','3.366'),('3.099','3.866'),('3099','3866'),('15/12/2026','29/12/2026'),('17 edições','15 edições'),('2009 a 2025','2012 a 2026'),('2009+i','2012+i'),
(' A edição de 2025 foi sorteada em 01/01/2026.',''),('0,600 dezena','9,000 dezenas'),('relação a 0,6','relação a 9'),('seis','quinze'),('60 dezenas','25 dezenas'),('Array(61)','Array(26)'),('length:60','length:25'),('Uint32Array(6)','Uint32Array(15)'),('60+6*','25+15*'),('size<6','size<15'),('4294967280','4294967275'),('x%60','x%25'),('6-evens','15-evens'),('6,00','3,50'),('50063860','3268760'),('50.063.860','3.268.760'),('de sena','de 15 acertos'),('a sena','os 15 números'),('meus-jogos','lotofacil'),
('</style>\n<main>', 'article{display:grid;grid-template-columns:repeat(5,auto);gap:6px}header{background:linear-gradient(120deg,#42185e,#812b91)}span{background:#f2dffc;color:#571869}button{background:#722386}</style>\n<main>'),
('<p id="scope"></p>','<p id="scope"></p><p id="finding"></p>'),
(' const fmt=',""" document.querySelector('#finding').textContent=k?'A amostra especial é pequena. Nenhum teste passou o limite de significância ajustado.':'As frequências foram mais desiguais que o esperado. Qui-quadrado e entropia medem esse mesmo efeito. Nenhuma estratégia demonstrou vantagem preditiva.'
 const fmt="""),
('sorted[4],sorted[12]','sorted[3],sorted[11]')]:
 lf=lf.replace(a,b)
lf=lf.replace('25º a 75º percentil','quartis das metades inferior e superior')
def recent(src,game,file,maxnum,size):
 data=[]
 for row in read(file).splitlines()[:0:-1]:
  i,d,*nums=row.split(',')
  data.append([int(i),d,list(map(int,nums))])
 assert len(data)>=1000
 card=read('sugestao.html').replace('CONFIG',json.dumps([game,maxnum,size,data]))
 return src.replace('</header>','</header>'+card)
mega=recent(mega,'megasena','historico.csv',60,6)
lf=recent(lf,'lotofacil','lotofacil.csv',25,15)
page="""<!doctype html><html lang="pt-BR"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Mega-Sena e Lotofácil</title>
<style>body{margin:0;height:100vh;height:100dvh;display:flex;flex-direction:column;background:#eff4ef}
nav{display:flex;gap:6px;width:min(92%,690px);margin:12px auto}
button{flex:1;border:0;border-radius:14px;padding:14px 4px;font: bold 16px system-ui;background:white;color:#324a45;cursor:pointer}
button[aria-pressed=true]{background:#096248;color:white}button+button[aria-pressed=true]{background:#722386}
iframe{border:0;width:100%;flex:1;min-height:0}</style>
<nav aria-label="Escolha o jogo"><button aria-pressed="true">Mega-Sena</button><button aria-pressed="false">Lotofácil</button></nav>"""
for name,src in [('Mega-Sena',mega),('Lotofácil',lf)]:
 page+=f'<iframe title="{name}" {"hidden" if name=="Lotofácil" else ""} srcdoc="{html.escape(src)}"></iframe>'
page+='''<script>
const tabs=document.querySelectorAll('nav button'),views=document.querySelectorAll('iframe')
tabs.forEach((tab,i)=>tab.onclick=()=>tabs.forEach((b,j)=>{
 b.setAttribute('aria-pressed',String(i===j))
 views[j].hidden=i!==j
}))
</script></html>'''
page=page.replace('<nav aria-label',read('pwa.html')+'<nav aria-label',1)
Path('index.html').write_text(page)
