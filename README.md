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

A fonte original dos dados e os detalhes do conjunto utilizado estão documentados no diretório `dados/`.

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

A estrutura de diretórios ainda está em desenvolvimento e poderá sofrer alterações conforme a implementação dos modelos, organização dos experimentos e geração dos resultados.

Atualmente, o projeto contempla os diretórios de dados, scripts, gráficos e documentação, que serão reorganizados conforme necessário.

---

## 🚀 Tecnologias Utilizadas

- **Linguagem:** [Python](https://www.python.org/)
- **Manipulação de dados:** [pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Aprendizado de máquina:** [scikit-learn](https://scikit-learn.org/)
- **Visualização:** [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
- **Notebook:** [Jupyter](https://jupyter.org/)
- **Controle de Versão:** Git & GitHub

---

## 📚 Fonte dos Dados

**Residential Energy Consumption Survey (RECS) 2020**

Publicado pela *U.S. Energy Information Administration (EIA)*.

Os dados originais podem ser encontrados no site oficial da [EIA](https://www.eia.gov/consumption/residential/data/2020/).