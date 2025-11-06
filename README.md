# Análise Inteligente de Candidatos com Machine Learning

### Projeto aplicado – Pós-Graduação XP Educação - Data Science

**Autor:** Francisco Hugo da Silva Júnior

---

## Descrição do Projeto

Este projeto tem como objetivo desenvolver uma solução de **apoio à decisão em processos seletivos**, aplicando **Machine Learning** para **classificar e priorizar candidatos** com base em múltiplos critérios como desempenho em testes, escolaridade, experiência profissional e pretensão salarial.

A solução gera **pontuações de prioridade personalizadas por cargo**, permitindo que recrutadores visualizem rapidamente os perfis mais aderentes às vagas, com insights apresentados em **dashboards interativos no Power BI**.

---

## Arquitetura Geral

```mermaid
flowchart TB
 subgraph Dados["Dados"]
    direction LR
        A1[("Banco de Dados<br>MySQL Bruto")]
  end
 subgraph s1["Preparação"]
    direction LR
        B2["Dataset Tratado<br>(.parquet)"]
        B1["Notebook 01:<br>Preparação de Dados"]
  end
 subgraph Modelagem["Modelagem"]
    direction LR
        C2["Artefatos do Modelo<br>(.pkl)"]
        C1["Notebook 02:<br>Treinamento do Modelo"]
  end
 subgraph s2["Predição"]
    direction LR
        D2[("Tabela de Predições<br>MySQL BI")]
        D1["Notebook 03:<br>Predição e Exportação"]
  end
 subgraph s3["Visualização"]
    direction LR
        E2["Dashboards"]
        E1["Power BI"]
  end
    B1 --> B2
    C1 --> C2
    D1 --> D2
    E1 --> E2
    A1 -- Dados brutos --> B1
    B2 -- Dataset tratado --> C1
    C2 -- Carrega artefatos --> D1
    A1 -- Dados para predição --> D1
    D1 -- Exporta resultados --> D2
    D2 -- Conecta --> E1
```

---

## Estrutura do Projeto

O projeto foi dividido em três etapas principais, cada uma com entregas incrementais:

### 1. Preparação dos Dados

Notebook: [`01_data_preparation.ipynb`](project/notebooks/01_data_preparation.ipynb)

- Coleta e consolidação dos dados a partir do banco MySQL.
- Tratamento de valores nulos, duplicados e inconsistentes.
- Criação de variáveis derivadas, como `experience_count`.
- Normalização de escalas de notas (`score_cg`, `score_pt`, `score_rl`).

### 2. Treinamento e Predição

Notebooks:

- [`02_model_training.ipynb`](project/notebooks/02_model_training.ipynb) – Treinamento e avaliação do modelo.
- [`03_predict_and_export.ipynb`](project/notebooks/03_predict_and_export.ipynb) – Predição e exportação dos resultados.

Etapas:

- Seleção das variáveis mais relevantes.
- Treinamento supervisionado com **Regressão Logística**.
- Implementação de **pesos personalizados por cargo** para cálculo de prioridade.
- Avaliação com métricas: **F1-score**, **ROC AUC**.
- Exportação do modelo (`priority_model.pkl`) e resultados para o banco MySQL.

### 3. Visualização e Análise

Ferramenta: **Power BI Desktop**

- Conexão direta ao banco MySQL.
- Criação de dashboards interativos com filtros e KPIs.
- Separação entre visão geral e visão de candidatos prioritários.

---

## Dashboard Analítico

- **Visão Geral com KPIs:** Apresenta os principais indicadores do processo seletivo, incluindo:
  - Total de **candidatos** (gerais e prioritários).
  - Número de **cargos** analisados.
  - **Taxa de priorização** geral.
  - **Média de notas** dos candidatos.
- **Filtros Dinâmicos:** Permite a segmentação dos dados por:
  - `Cargo`
  - `Formação`
  - `Pretensão Salarial`
  - `Período de cadastro`
  - `Nível de Prioridade`
- **Tabela de Candidatos Interativa:**
  - Lista detalhada dos candidatos com suas informações e notas.
  - Classificação de **Prioridade** (Alta, Média, Baixa) com sinalização visual por cores.
  - **Link direto** para o perfil completo de cada candidato no sistema.

![Dashboard no Power BI](docs/images/powerbi-dashboard-2.png)

---

## Tecnologias Utilizadas

- **Linguagem:** Python 3
- **Bibliotecas principais:** Pandas, Scikit-Learn, Joblib, SQLAlchemy
- **Banco de Dados:** MySQL
- **Ferramentas de visualização:** Power BI
- **Ambiente:** Jupyter Notebook

---

## Resultados Obtidos

- **Performance do Modelo:** O modelo de Regressão Logística alcançou alta performance no conjunto de teste, com **94,67% de Acurácia**, **98,51% de ROC AUC** e **F1-Score de 90,78%**.
- **Principais Fatores de Prioridade:** A análise do modelo revelou que as notas de **Conhecimentos Gerais (`score_cg`)**, **Português (`score_pt`)** e **Raciocínio Lógico (`score_rl`)** são os três fatores de maior impacto positivo para um candidato ser considerado prioritário.
- **Otimização do Processo de Triagem:** Ao automatizar a classificação inicial, o modelo permite que a equipe de RH direcione seus esforços para os candidatos com maior potencial, tornando o processo de seleção mais ágil e eficiente.
- **Disponibilidade dos Dados:** As predições de prioridade para todos os candidatos foram exportadas para uma tabela dedicada no banco de dados, pronta para ser utilizada em **dashboards e ferramentas de BI**.

---

## Próximos Passos

O projeto poderá evoluir com a adoção de algoritmos mais robustos (como **Random Forest** e **XGBoost**) e práticas de **MLOps**, utilizando **MLflow** e **Airflow** para automação de pipelines e monitoramento em nuvem.

Além disso, será explorada a integração via **API REST**, permitindo consultas em tempo real e maior integração com plataformas de RH, e a expansão dos **dashboards analíticos** com novos indicadores e análises comparativas.
