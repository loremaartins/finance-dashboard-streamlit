import pandas as pd
import numpy as np
from datetime import datetime, timedelta

def generate_sample_data() -> pd.DataFrame:
    """Gera uma base de dados financeiros realista dos últimos 6 meses para demonstração."""
    np.random.seed(42)
    today = datetime.today()
    records = []

    categories_expense = {
        "Moradia": (1200, 1800),
        "Alimentação": (40, 180),
        "Transporte": (25, 120),
        "Lazer": (50, 250),
        "Assinaturas & Serviços": (30, 110),
        "Educação": (80, 300),
        "Saúde": (50, 220),
    }

    for month_offset in range(6):
        ref_date = today - timedelta(days=30 * month_offset)
        year, month = ref_date.year, ref_date.month

        # Receitas fixas e extras no mês
        records.append({
            "Data": datetime(year, month, 5).strftime("%Y-%m-%d"),
            "Descrição": "Salário Mensal",
            "Categoria": "Salário",
            "Tipo": "Receita",
            "Valor": 4800.00
        })
        if month_offset % 2 == 0:
            records.append({
                "Data": datetime(year, month, 18).strftime("%Y-%m-%d"),
                "Descrição": "Projeto Freelance",
                "Categoria": "Renda Extra",
                "Tipo": "Receita",
                "Valor": round(np.random.uniform(600, 1400), 2)
            })

        # Despesas variadas ao longo do mês
        records.append({
            "Data": datetime(year, month, 10).strftime("%Y-%m-%d"),
            "Descrição": "Aluguel e Condomínio",
            "Categoria": "Moradia",
            "Tipo": "Despesa",
            "Valor": 1550.00
        })

        for _ in range(18):
            cat = np.random.choice(list(categories_expense.keys())[1:])
            min_v, max_v = categories_expense[cat]
            day = int(np.random.randint(1, 28))
            records.append({
                "Data": datetime(year, month, day).strftime("%Y-%m-%d"),
                "Descrição": f"Gasto com {cat}",
                "Categoria": cat,
                "Tipo": "Despesa",
                "Valor": round(np.random.uniform(min_v, max_v), 2)
            })

    df = pd.DataFrame(records)
    df["Data"] = pd.to_datetime(df["Data"])
    return df.sort_values("Data", ascending=False).reset_index(drop=True)

def load_uploaded_file(uploaded_file) -> pd.DataFrame:
    """Lê arquivos CSV ou Excel enviados pelo usuário e padroniza as colunas."""
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_excel(uploaded_file)

    df["Data"] = pd.to_datetime(df["Data"])
    df["Valor"] = pd.to_numeric(df["Valor"], errors="coerce").fillna(0.0)
    return df.sort_values("Data", ascending=False).reset_index(drop=True)
