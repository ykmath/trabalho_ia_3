# trabalho_ia_3# Comparação entre Regressão Linear Múltipla e SVM na Previsão do Consumo de Energia Elétrica Residencial

> **Trabalho Acadêmico**  
> **Disciplina:** Inteligência Artificial  
> **Curso:** Engenharia de Computação — Universidade Federal de Mato Grosso (UFMT)  
> **Docente:** Dr. Gustavo Post Sabin  

---

## 📌 Apresentação do Repositório

Este repositório contém os trabalhos desenvolvidos para a disciplina de **Inteligência Artificial**, cujo objetivo é explorar e comparar diferentes algoritmos de aprendizado de máquina aplicados à análise do consumo de energia elétrica residencial.

O projeto utiliza a base de dados **RECS 2020** (*Residential Energy Consumption Survey*), publicada pela *U.S. Energy Information Administration* (EIA).

Inicialmente, foi desenvolvido um modelo de **regressão linear múltipla**, responsável por prever o consumo anual de energia elétrica residencial (kWh) a partir de características dos domicílios.

Atualmente, estamos desenvolvendo uma segunda abordagem utilizando **Support Vector Machine (SVM)**, com o propósito de estudar seu funcionamento, explorar a construção de hiperplanos e comparar seu desempenho com o modelo de regressão linear desenvolvido anteriormente.

A utilização da mesma base de dados permitirá avaliar as diferenças entre as abordagens, considerando suas características, resultados e limitações.

### Modelos desenvolvidos

- **Regressão Linear Múltipla:** modelo desenvolvido anteriormente, utilizado como referência para a comparação.
- **Support Vector Machine (SVM):** modelo em desenvolvimento, que permitirá explorar técnicas de classificação e/ou regressão baseadas em máquinas de vetores de suporte.

---

## 📊 Base de Dados

A base utilizada é a **RECS 2020**, que originalmente possui 18.496 domicílios e 799 variáveis.

Para o primeiro projeto, foram selecionadas 16 colunas, com remoção de registros contendo `-2` (não se aplica) e tratamento de outliers de consumo pelo critério IQR.

Após o pré-processamento, foram obtidos **17.179 domicílios** e **16 variáveis** (15 preditoras e a variável-alvo `kwh`).

A intenção é reutilizar essa base nos experimentos com SVM, mantendo uma referência comum para a análise comparativa.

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

## 📈 Resultados da Regressão Linear

Os resultados abaixo correspondem ao primeiro modelo desenvolvido e servirão como referência para a comparação com o SVM.

| Métrica | Valor |
| :--- | :--- |
| R² (teste) | 0,3625 |
| MAE | 3.421,56 kWh |
| RMSE | 4.412,00 kWh |
| R² validação cruzada (5 folds) | 0,3523 ± 0,0053 |

O modelo apresentou capacidade de explicação de aproximadamente **36% da variabilidade do consumo energético**.

Os resultados do SVM serão adicionados posteriormente, permitindo uma comparação entre os algoritmos utilizando métricas de avaliação compatíveis.

---

## 👥 Integrantes do Grupo

| Nome Completo | RGA |
| :--- | :--- |
| **Carlos Daniel Santana Cunha** | *202421901003* |
| **Luciano Tadeu Simões Simplicio Junior** | *202421901044* |
| **Matheus Mesquita Yukishita** | *202421901048* |

---

## 📁 Estrutura do Projeto

A estrutura de diretórios ainda está em desenvolvimento, pois estamos organizando os arquivos para acomodar os dois modelos e suas respectivas análises.

A organização atual contempla os dados, scripts, gráficos e relatório do projeto de regressão linear. Os diretórios e arquivos referentes ao SVM serão incorporados conforme o desenvolvimento da segunda etapa.

---

## 🚀 Tecnologias Utilizadas

- **Linguagem:** [Python](https://www.python.org/)
- **Manipulação de dados:** [pandas](https://pandas.pydata.org/), [NumPy](https://numpy.org/)
- **Aprendizado de máquina:** [scikit-learn](https://scikit-learn.org/)
- **Visualização:** [Matplotlib](https://matplotlib.org/), [Seaborn](https://seaborn.pydata.org/)
- **Notebook:** [Jupyter](https://jupyter.org/)
- **Linguagem de Documentação:** [LaTeX](https://www.latex-project.org/) (Modelo abnTeX2 / FAENG UFMT)
- **Controle de Versão:** Git & GitHub

---

## 🎯 Objetivo Final

Ao final do desenvolvimento, espera-se apresentar uma análise comparativa entre a regressão linear múltipla e o SVM, destacando:

- As diferenças entre os fundamentos matemáticos dos algoritmos.
- O comportamento dos modelos diante da mesma base de dados.
- A influência dos parâmetros e do pré-processamento nos resultados.
- A comparação das métricas de desempenho.
- As vantagens, limitações e possíveis aplicações de cada abordagem.