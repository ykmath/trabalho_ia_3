# Análise do Consumo de Energia Elétrica Residencial utilizando Support Vector Machine (SVM)

> **Trabalho Acadêmico**  
> **Disciplina:** Inteligência Artificial  
> **Curso:** Engenharia de Computação — Universidade Federal de Mato Grosso (UFMT)  
> **Docente:** Dr. Gustavo Post Sabin  

---

## 📌 Apresentação do Repositório

Este repositório contém o trabalho desenvolvido para a disciplina de **Inteligência Artificial**, cujo objetivo é explorar a aplicação de algoritmos de **Support Vector Machine (SVM)** na análise do consumo de energia elétrica residencial.

A base de dados utilizada é a **RECS 2020** (*Residential Energy Consumption Survey*), publicada pela *U.S. Energy Information Administration* (EIA).

O projeto busca estudar o funcionamento do SVM, explorando conceitos como hiperplanos, margens de separação e vetores de suporte, além de investigar sua aplicação sobre características dos domicílios e seus respectivos padrões de consumo energético.

---

## 📊 Base de Dados

A base RECS 2020 originalmente possui 18.496 domicílios e 799 variáveis.

Para o desenvolvimento do projeto, foram selecionadas 16 colunas, com remoção de registros contendo `-2` (não se aplica) e tratamento de outliers de consumo pelo critério IQR.

Após o pré-processamento, foram obtidos **17.179 domicílios** e **16 variáveis** (15 preditoras e a variável-alvo `kwh`).

### Variáveis utilizadas

| Grupo | Variáveis |
| :--- | :--- |
| Consumo (alvo) | `kwh` |
| Moradores | `moradores` |
| Clima | `graus_dia_frio_f`, `graus_dia_calor_f`, `temp_inverno_dia_c`, `temp_inverno_noite_c` |
| Imóvel | `total_comodos`, `area_casa_m2` |
| Quantidade de aparelhos | `ventiladores_teto`, `tvs`, `geladeiras`, `freezers`, `microondas` |
| Possui aparelho (1 sim, 0 não) | `lava_louca`, `maquina_lavar`, `secadora` |

A fonte original dos dados e os detalhes do conjunto utilizado estão documentados no diretório `dados/`. A base já pré-processada (`dados/dados_pre_processado.csv`) está versionada no repositório, portanto não é necessário refazer o pré-processamento para executar os scripts.

---

## 🎯 Objetivos

- Estudar os fundamentos matemáticos do algoritmo Support Vector Machine.
- Compreender a construção de hiperplanos e margens de separação.
- Investigar a influência dos vetores de suporte na definição dos modelos.
- Aplicar o algoritmo à base de dados RECS 2020.
- Analisar o comportamento do modelo diante das características dos domicílios.
- Avaliar o desempenho utilizando métricas adequadas à abordagem adotada.

---

## 👥 Integrantes do Grupo

| Nome Completo | RGA |
| :--- | :--- |
| **Carlos Daniel Santana Cunha** | *202421901003* |
| **Luciano Tadeu Simões Simplicio Junior** | *202421901044* |
| **Matheus Mesquita Yukishita** | *202421901048* |

---

## 📁 Estrutura do Projeto

```text
trabalho_ia_3/
├── dados/
│   ├── recs2020_public_v7.csv   # Microdados originais da RECS 2020 (EIA)
│   ├── dados_pre_processado.csv # Base usada pelos scripts (17.179 linhas)
│   ├── resultados_svr.csv       # Previsões real × previsto (gerado por svm.py)
│   ├── colunas.csv              # Dicionário das variáveis utilizadas
│   └── link.md                  # Link para a fonte original dos dados
├── scripts/
│   ├── svm.py                   # Treino e avaliação do SVR
│   └── graficos.py              # Geração das figuras do relatório
├── relatorio/
│   ├── main.tex                 # Documento principal (LaTeX)
│   ├── sessoes/                 # Capítulos do relatório
│   ├── figuras/                 # Figuras usadas no relatório
│   └── references.bib           # Referências bibliográficas
├── requirements.txt
└── README.md
```

---

## ⚙️ Como Executar

### Pré-requisitos

- [Python 3](https://www.python.org/downloads/) (com `pip`)
- Distribuição LaTeX com `latexmk` (apenas para compilar o relatório)

### 1. Clonar o repositório e instalar as dependências

```bash
git clone <url-do-repositorio>
cd trabalho_ia_3

python -m venv .venv
# Windows (PowerShell):
.venv\Scripts\Activate.ps1
# Linux/macOS:
source .venv/bin/activate

pip install -r requirements.txt
```

### 2. Treinar e avaliar o modelo SVR

```bash
python scripts/svm.py
```

O script treina o SVR com a base `dados/dados_pre_processado.csv`, imprime as métricas de treino e teste (R², MAE, MSE, RMSE) e os hiperparâmetros, e salva as previsões em `dados/resultados_svr.csv`.

Para executar também a validação cruzada (5 partições), altere no final do arquivo:

```python
r = treinar_modelo(validar=True)
```

### 3. Gerar os gráficos do relatório

```bash
python scripts/graficos.py
```

O script treina novamente a regressão linear (baseline do T2) e o SVR, e gera as figuras em `relatorio/figuras/`:

| Arquivo | Conteúdo |
| :--- | :--- |
| `svr_01_comparacao_metricas.png` | Comparação das métricas entre regressão linear e SVR |
| `svr_02_real_vs_previsto.png` | Valores reais × previstos no conjunto de teste |
| `svr_03_residuos.png` | Distribuição dos resíduos |
| `svr_04_vetores_suporte.png` | Vetores de suporte e tubo de tolerância `f(x) ± ε` |

> Os scripts usam caminhos relativos à própria localização, então podem ser executados a partir da raiz do projeto.

### 4. Compilar o relatório

```bash
cd relatorio
latexmk -pdf main.tex
```

O PDF é gerado em `relatorio/pdf/main.pdf` (definido em `relatorio/latexmkrc`). Também é possível compilar pelo VS Code com a extensão LaTeX Workshop, já configurada em `relatorio/.vscode/`.

---

## 🚀 Tecnologias Utilizadas

- **Linguagem:** [Python](https://www.python.org/)
- **Manipulação de dados:** [pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Aprendizado de máquina:** [scikit-learn](https://scikit-learn.org/)
- **Visualização:** [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
- **Relatório:** [LaTeX](https://www.latex-project.org/) (`latexmk`)
- **Controle de Versão:** Git & GitHub

---

## 📚 Fonte dos Dados

**Residential Energy Consumption Survey (RECS) 2020**

Publicado pela *U.S. Energy Information Administration (EIA)*.

Os dados originais podem ser encontrados no site oficial da [EIA](https://www.eia.gov/consumption/residential/data/2020/).