# Planejador de Mega-Sena e Lotofácil

Abra index.html no navegador e alterne entre os jogos no topo. Os dados são estáticos. Cada aba mantém sua lista enquanto a página estiver aberta.

## Lotofácil

A base lotofacil.csv vem de https://loteriascaixa-api.herokuapp.com/api/lotofacil até 29/12/2026. Os 3.246 primeiros resultados coincidem com os conjuntos em https://raw.githubusercontent.com/guilhermeasn/loteria.json/master/data/lotofacil.json. As dezenas dos 15 concursos da Independência e do 3866 foram conferidas na API da Caixa.

O gerador ponderado usa as 15 edições especiais. A soma fica entre 186 e 204, com 7 a 9 pares. Os limites são as medianas de cada metade sem a mediana geral. A chance de 15 acertos com N jogos distintos é N / 3.268.760. Verifique o preço antes de usar.

Para recalcular lf.json, execute python estudo_lf.py com NumPy 2 e SciPy. O terceiro campo das estratégias conta jogos com pelo menos 11 acertos. A correção de Bonferroni considera 18 testes por modalidade. Para reconstruir index.html com ambas as abas após recalcular qualquer estudo, execute python construir.py. O arquivo base.html contém o modelo da Mega-Sena que montar.py atualiza.

## Mega da Virada

Planejador de apostas simples que funciona no navegador, sem instalação ou envio de dados.

1. Baixe e abra o arquivo `index.html`.
2. Informe o orçamento e confira o preço da aposta simples na Caixa.
3. Clique em **Gerar jogos** e baixe a lista em TXT se quiser guardá-la.

Cada lista contém até 10.000 jogos distintos. Uma nova geração substitui a lista anterior e pode repetir jogos de outras listas.

Para um único sorteio, a probabilidade de acertar a sena com N jogos simples diferentes é N / 50.063.860. O programa não prevê resultados nem registra apostas.

Uso exclusivo para maiores de 18 anos. Jogue com responsabilidade.

## Modo estatístico

O arquivo inclui os 17 concursos da Mega da Virada de 2009 a 2025, com links para a API da Caixa. A base é fixa. Cada dezena disponível recebe peso igual a 1 mais o número de aparições. A seleção ocorre sem reposição dentro do jogo. O gerador mantém somas de 166 a 208 e 3 ou 4 dezenas pares, limites dados pelo primeiro e terceiro quartis de cada medida. Esses filtros reproduzem características passadas e não aumentam a probabilidade de acerto.

## Estudo retrospectivo

A base estática historico.csv veio de https://loteriascaixa-api.herokuapp.com/api/megasena. Os primeiros 2.797 conjuntos de dezenas coincidem com https://raw.githubusercontent.com/guilhermeasn/loteria.json/master/data/megasena.json. As 17 Viradas coincidem com os resultados da Caixa incorporados à página. Não houve auditoria individual de todos os concursos na Caixa.

Para reproduzir, use Python com NumPy 2 e SciPy. Execute `python analise.py` e depois `python montar.py`. O JSON contém medidas e valores p brutos na ordem do painel. Nos três modelos, o terceiro campo é a contagem de jogos com quatro ou mais acertos. A repetição média usa teste bilateral. Para entropia usamos a cauda inferior e para os demais testes a superior. A correção por 18 comparações ocorre na página. As simulações têm incerteza amostral, especialmente perto do limiar. O estudo é exploratório.

## Cinco sugestões

Cada aba calcula cinco jogos distintos ao abrir. A seleção classifica dez métodos pela média de acertos desde o concurso 501 até o início da validação, excluindo os últimos 500 sorteios. A validação usa os 500 finais com atualização cronológica. Em cada etapa, apenas concursos anteriores entram nas previsões. A comparação aleatória usa uma semente fixa. Cada jogo indica a estratégia usada. A classificação histórica não altera a chance matemática.

Ao abrir, as duas abas consultam a Caixa automaticamente. O botão permite repetir a consulta. Os concursos novos e a última verificação bem-sucedida ficam no armazenamento local do navegador, por modalidade. Se a consulta falhar, o programa mantém os dados disponíveis. Limpar os dados do site, trocar de navegador ou mover o arquivo pode remover o acesso ao histórico salvo. O estudo geral continua fixo. Para reconstruir o arquivo offline execute python construir.py.

## Instalar Meus Jogos

Hospede index.html, sw.js, manifest.webmanifest e os três PNGs juntos em uma pasta HTTPS. Acesse a pasta pelo navegador, aguarde “Disponível offline” e toque em Instalar app. No Safari do iPhone use Compartilhar e Adicionar à Tela de Início. A abertura direta do arquivo HTML não instala o PWA. A consulta à Caixa exige internet. Se apagar os dados do navegador, visite novamente o site online antes de usar offline.
