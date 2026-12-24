# Autômato celular: propagação de uma epidemia

## Como executar
1. Instale o Python 3.
2. No terminal: `pip install numpy matplotlib`
3. Na pasta do projeto: `python epidemia.py`

Aparecem três janelas, uma de cada vez (feche uma para ver a próxima): a animação,
o gráfico de evolução e a comparação entre cenários. A comparação leva alguns segundos.

## O que é um autômato celular
É um modelo formado por uma grade de células. Cada célula tem um estado, e a cada passo
todas mudam ao mesmo tempo, seguindo regras que dependem do próprio estado e dos vizinhos.
Aqui cada célula é uma pessoa e a vizinhança são as 8 células ao redor (vizinhança de Moore).
Como há sorteios, é um autômato celular probabilístico.

## Regras
| Estado atual | O que acontece |
|---|---|
| Saudável | Cada vizinho infectado pode transmitir com probabilidade p. Com n vizinhos infectados, a chance de infecção é 1 - (1 - p)^n |
| Infectada | Depois de um número fixo de passos, recupera-se ou morre |
| Recuperada | Imune, não muda |
| Vacinada | Imune, não muda |
| Morta | Não muda |

## Parâmetros
Ficam no início de `epidemia.py`: vacinação (30%), probabilidade de contágio (0,06),
duração (10 passos), mortalidade (3%), passos (300) e repetições (10).

## Limitações
- As pessoas não se movem e só têm contato com os vizinhos.
- A vacina é 100% eficaz e a imunidade não acaba.
- Todos têm o mesmo risco (não há idade nem outras diferenças).
- Não há isolamento, máscaras ou tratamento.
- Os valores são ilustrativos e não representam uma doença real.

## Prompt IA
Crie um projeto completo de autômato celular em Python que simule a propagação de uma epidemia.

Regras:
- Grade 2D de 100x100, em que cada célula é uma pessoa.
- Estados: saudável, infectada, recuperada, vacinada e morta.
- A cada passo, uma pessoa saudável pode ser infectada por cada um dos 8 vizinhos infectados, com probabilidade configurável.
- Após um número configurável de passos, a infectada se recupera ou morre, conforme a taxa de mortalidade.
- Recuperadas e vacinadas são imunes.
- Todas as células são atualizadas ao mesmo tempo.

Funcionalidades:
- Animação da grade, com uma cor para cada estado e legenda.
- Gráfico da quantidade de pessoas em cada estado ao longo do tempo.
- Parâmetros fáceis de alterar no início do código: taxa de vacinação, probabilidade de contágio, duração da doença e mortalidade.
- Comparação entre cenários com 0%, 30% e 70% de vacinação.

Entregue:
- Código simples, organizado em funções e comentado em português, usando apenas numpy e matplotlib.
- Instruções para instalar e executar.
- Um README explicando as regras, o conceito de autômato celular e as limitações do modelo.

Escreva um artigo científico em português sobre o projeto anexo: um autômato celular probabilístico, em Python, que simula a propagação de uma epidemia e compara taxas de vacinação.

Estrutura: título, resumo e abstract com palavras-chave, introdução, fundamentação teórica (autômatos celulares, vizinhança de Moore e modelos epidemiológicos), metodologia, resultados, discussão, limitações, conclusão e referências.

Metodologia (confira no código): grade 100x100, 8 vizinhos, bordas não conectadas, atualização simultânea, probabilidade de contágio 0,06 por vizinho, doença com duração de 10 passos, mortalidade de 3%, 10 infectados iniciais, 300 passos e média de 10 simulações por cenário.

Resultados (pico de infectados / total que adoeceu / mortes):
- 0% de vacinação: 1313 / 9898 / 294
- 30% de vacinação: 363 / 5451 / 159
- 70% de vacinação: 25 / 48 / 1

Regras:
- Linguagem formal e simples, entre 4 e 6 páginas.
- Não invente dados nem referências. Cite apenas obras que existam, com autor, ano e link ou DOI para eu conferir.
- Deixe claro que os valores são ilustrativos e não representam uma doença real.
- Indique onde inserir o gráfico de evolução e o de comparação, com legendas.
- Use um formato científico padrão: título, autores, resumo, seções numeradas, figuras e tabelas com legendas e referências no final.