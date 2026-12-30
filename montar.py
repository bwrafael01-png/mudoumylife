from pathlib import Path
p=Path('index.html')
h=p.read_text()
block=Path('painel.html').read_text().replace('RESULTS',Path('resultados.json').read_text())
p.write_text(h.split('</header>')[0]+'</header>'+block+'<section><form>'+h.split('<section><form>')[1])
