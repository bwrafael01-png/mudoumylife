# Mega da Virada

Planejador de apostas simples que funciona no navegador, sem instalação ou envio de dados.

1. Baixe e abra o arquivo `index.html`.
2. Informe o orçamento e confira o preço da aposta simples na Caixa.
3. Clique em **Gerar jogos** e baixe a lista em TXT se quiser guardá-la.

Cada lista contém até 10.000 jogos distintos. Uma nova geração substitui a lista anterior e pode repetir jogos de outras listas.

Para um único sorteio, a probabilidade de acertar a sena com N jogos simples diferentes é N / 50.063.860. O programa não prevê resultados nem registra apostas.

Uso exclusivo para maiores de 18 anos. Jogue com responsabilidade.

## Modo estatístico

O arquivo inclui os 17 concursos da Mega da Virada de 2009 a 2025, com links para a API da Caixa. A base é fixa. Cada dezena disponível recebe peso igual a 1 mais o número de aparições. A seleção ocorre sem reposição dentro do jogo. O gerador mantém somas de 166 a 208 e 3 ou 4 dezenas pares, limites dados pelo primeiro e terceiro quartis de cada medida. Esses filtros reproduzem características passadas e não aumentam a probabilidade de acerto.
