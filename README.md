# 💰 Dashboard de Análise Financeira

[![Streamlit App](https://streamlit.io)](https://streamlit.app)
![Python](https://shields.io)
![Pandas](https://shields.io)
![Plotly](https://shields.io)

Aplicação web interativa para controle de orçamento pessoal e análise de fluxo de caixa, permitindo visualizar receitas, despesas, saldo líquido e distribuição de gastos por categoria em tempo real.

🔗 **Acesse o aplicativo online:** [Dashboard de Análise Financeira](https://streamlit.app)

---

## ✨ Funcionalidades

- **Base de Demonstração Automática:** Gera um histórico financeiro realista de 6 meses para testes imediatos sem necessidade de arquivos externos.
- **Importação de Planilhas:** Suporte para upload de extratos próprios nos formatos `.csv` e `.xlsx`.
- **Lançamentos Manuais em Tempo Real:** Formulário integrado na barra lateral para adicionar novas receitas ou despesas e atualizar os gráficos instantaneamente.
- **Filtros Dinâmicos:** Segmentação interativa por período (`Mês/Ano`) e por `Categoria`.
- **Indicadores e Visualizações (KPIs & Gráficos):**
  - Cartões com Receitas Totais, Despesas Totais, Saldo Líquido e Taxa de Poupança (`%`).
  - Gráfico de barras agrupadas comparando a evolução mensal de receitas e despesas.
  - Gráfico de rosca (*donut chart*) com a proporção de despesas por categoria.
- **Exportação de Dados:** Download da tabela filtrada em formato `.csv`.

---

## 📋 Formato Esperado para Planilhas Próprias

Caso deseje importar seu próprio arquivo `.csv` ou `.xlsx`, utilize as seguintes colunas:

| Coluna | Descrição | Exemplo |
| :--- | :--- | :--- |
| `Data` | Data da transação | `2026-11-25` |
| `Descrição` | Detalhe do lançamento | `Supermercado` |
| `Categoria` | Grupo do gasto ou receita | `Alimentação` |
| `Tipo` | Classificação (`Receita` ou `Despesa`) | `Despesa` |
| `Valor` | Valor numérico da operação | `245.90` |

---

## 🛠️ Tecnologias Utilizadas

- **[Python](https://python.org)** — Linguagem principal
- **[Streamlit](https://streamlit.io)** — Criação da interface web interativa e hospedagem
- **[Pandas](https://pydata.org)** — Manipulação, limpeza e agregação de dados
- **[Plotly](https://plotly.com)** — Gráficos interativos e responsivos
- **[OpenPyXL](https://readthedocs.io)** — Leitura de arquivos Excel (`.xlsx`)

---

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com
   cd finance-dashboard-streamlit
   ```

2. **Crie e ative um ambiente virtual (opcional):**
   ```bash
   python -m venv venv
   # No Windows:
   venv\Scripts\activate
   # No Linux/macOS:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Execute a aplicação:**
   ```bash
   streamlit run app.py
   ```

---

## 📂 Estrutura do Projeto

```text
finance-dashboard-streamlit/
├── app.py              # Interface principal, filtros, KPIs e gráficos Plotly
├── utils.py            # Geração de base de exemplo e leitura de arquivos CSV/Excel
├── requirements.txt    # Dependências do projeto
└── README.md           # Documentação do repositório
```

---

## 👩‍💻 Autora

Desenvolvido por **Lorelayne Martins** — [GitHub](https://github.com)
