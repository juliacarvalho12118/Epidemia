"""Autômato celular que simula a propagação de uma epidemia."""

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch

# ---------------- PARÂMETROS (altere aqui) ----------------
TAMANHO = 100            # a grade tem TAMANHO x TAMANHO pessoas
TAXA_VACINACAO = 0.30    # fração vacinada no início (0 a 1)
PROB_CONTAGIO = 0.06     # chance de cada vizinho infectado transmitir, por passo
DURACAO_DOENCA = 10      # passos que uma pessoa fica infectada
MORTALIDADE = 0.03       # chance de morrer ao fim da doença
INFECTADOS_INICIAIS = 10
PASSOS = 300             # duração da simulação
REPETICOES = 10          # simulações por cenário na comparação
SEMENTE = 42             # mesma semente = mesmo resultado

# ---------------- ESTADOS ----------------
SAUDAVEL, INFECTADA, RECUPERADA, VACINADA, MORTA = 0, 1, 2, 3, 4
NOMES = ["Saudável", "Infectada", "Recuperada", "Vacinada", "Morta"]
CORES = ["#dddddd", "#d62728", "#2ca02c", "#1f77b4", "#000000"]


def criar_grade(taxa_vacinacao, sorteio):
    """Cria a população inicial e o contador de dias de doença."""
    grade = np.full((TAMANHO, TAMANHO), SAUDAVEL)

    # Vacina uma parte das pessoas
    grade[sorteio.random(grade.shape) < taxa_vacinacao] = VACINADA

    # Infecta algumas pessoas que não foram vacinadas
    linhas, colunas = np.where(grade == SAUDAVEL)
    quantidade = min(INFECTADOS_INICIAIS, len(linhas))
    escolhidas = sorteio.choice(len(linhas), quantidade, replace=False)
    grade[linhas[escolhidas], colunas[escolhidas]] = INFECTADA

    dias = np.zeros(grade.shape, dtype=int)
    return grade, dias


def contar_vizinhos_infectados(grade):
    """Conta, para cada célula, quantos dos 8 vizinhos estão infectados."""
    # Borda de zeros em volta da grade: quem está na beirada tem menos vizinhos
    infectados = np.pad((grade == INFECTADA).astype(int), 1)

    total = np.zeros(grade.shape, dtype=int)
    for dl in (-1, 0, 1):          # deslocamento de linha
        for dc in (-1, 0, 1):      # deslocamento de coluna
            if dl == 0 and dc == 0:
                continue           # a própria célula não é vizinha
            total += infectados[1 + dl:1 + dl + TAMANHO, 1 + dc:1 + dc + TAMANHO]
    return total


def atualizar(grade, dias, sorteio):
    """Calcula o próximo passo. Todas as células mudam ao mesmo tempo."""
    nova = grade.copy()            # lemos de 'grade' e escrevemos em 'nova'
    novos_dias = dias.copy()

    # Contágio: com n vizinhos infectados, a chance de escapar de todos
    # é (1 - p) elevado a n. A chance de se infectar é o complemento.
    vizinhos = contar_vizinhos_infectados(grade)
    chance = 1 - (1 - PROB_CONTAGIO) ** vizinhos
    contagiadas = (grade == SAUDAVEL) & (sorteio.random(grade.shape) < chance)
    nova[contagiadas] = INFECTADA

    # Quem já estava infectado avança um dia
    novos_dias[grade == INFECTADA] += 1

    # Fim da doença: recupera ou morre
    terminou = (grade == INFECTADA) & (novos_dias >= DURACAO_DOENCA)
    morre = terminou & (sorteio.random(grade.shape) < MORTALIDADE)
    nova[terminou] = RECUPERADA
    nova[morre] = MORTA

    return nova, novos_dias


def simular(taxa_vacinacao, semente):
    """Roda uma simulação e devolve as grades e a contagem de cada estado."""
    sorteio = np.random.default_rng(semente)
    grade, dias = criar_grade(taxa_vacinacao, sorteio)
    grades = [grade]
    for _ in range(PASSOS):
        grade, dias = atualizar(grade, dias, sorteio)
        grades.append(grade)

    contagens = np.array([[np.sum(g == e) for e in range(5)] for g in grades])
    return grades, contagens


def animar(grades):
    """Mostra a epidemia se espalhando."""
    figura, eixo = plt.subplots(figsize=(8, 6))
    imagem = eixo.imshow(grades[0], cmap=ListedColormap(CORES), vmin=0, vmax=4)
    legenda = [Patch(color=c, label=n) for c, n in zip(CORES, NOMES)]
    eixo.legend(handles=legenda, loc="upper left", bbox_to_anchor=(1.02, 1))
    eixo.set_xticks([])
    eixo.set_yticks([])

    def desenhar(passo):
        imagem.set_data(grades[passo])
        eixo.set_title(f"Passo {passo} - vacinação {TAXA_VACINACAO:.0%}")
        return [imagem]

    # A variável precisa ser guardada, senão a animação não roda
    animacao = FuncAnimation(figura, desenhar, frames=len(grades),
                             interval=80, repeat=False)
    figura.tight_layout()
    plt.show()


def grafico_evolucao(contagens):
    """Gráfico de quantas pessoas há em cada estado ao longo do tempo."""
    plt.figure(figsize=(9, 5))
    for estado in range(5):
        cor = "gray" if estado == SAUDAVEL else CORES[estado]
        plt.plot(contagens[:, estado], color=cor, label=NOMES[estado])
    plt.title(f"Evolução da epidemia - vacinação {TAXA_VACINACAO:.0%}")
    plt.xlabel("Passo")
    plt.ylabel("Pessoas")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()


def comparar_cenarios():
    """Compara 0%, 30% e 70% de vacinação (média de várias simulações)."""
    plt.figure(figsize=(9, 5))
    print(f"\nMédia de {REPETICOES} simulações por cenário:")
    for taxa in (0.0, 0.3, 0.7):
        resultados = np.array([simular(taxa, SEMENTE + i)[1]
                               for i in range(REPETICOES)])
        media = resultados.mean(axis=0)
        atingidas = media[-1, [INFECTADA, RECUPERADA, MORTA]].sum()
        print(f"Vacinação {taxa:>4.0%}: pico de infectados = "
              f"{resultados[:, :, INFECTADA].max(axis=1).mean():6.0f} | "
              f"total que adoeceu = {atingidas:6.0f} | "
              f"mortes = {media[-1, MORTA]:5.0f}")
        plt.plot(media[:, INFECTADA], label=f"Vacinação {taxa:.0%}")

    plt.title("Infectados em cada cenário")
    plt.xlabel("Passo")
    plt.ylabel("Pessoas infectadas")
    plt.legend()
    plt.grid(alpha=0.3)
    plt.show()


if __name__ == "__main__":
    grades, contagens = simular(TAXA_VACINACAO, SEMENTE)
    animar(grades)
    grafico_evolucao(contagens)
    comparar_cenarios()