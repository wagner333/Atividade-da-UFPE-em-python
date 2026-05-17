import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
url_dinos = "https://raw.githubusercontent.com/TailUFPB/processo2fase/master/2026.2/data/dino_dataset.csv"
df = pd.read_csv(url_dinos)
df['weight_kg'] = pd.to_numeric(df['weight_kg'], errors='coerce')
df = df[df['height_m'] >= 0]
print("\nPrimeiras linhas:")
print(df.head())
print("\nInformações gerais:")
print(df.info())
print("\nValores nulos:")
print(df.isnull().sum())
print("\nEstatísticas numéricas:")
print(df[['length_m', 'weight_kg', 'height_m']].describe())
print("\nDados categóricos:")
print(df.describe(include=['object', 'string']))

sns.set_style("whitegrid")

plt.figure(figsize=(8,5))
sns.histplot(df['height_m'], bins=30)
plt.title('Distribuição das Alturas')
plt.xlabel('Altura (m)')
plt.ylabel('Quantidade')
plt.show()
plt.figure(figsize=(8,5))
sns.histplot(df['weight_kg'].dropna(), bins=30)
plt.title('Distribuição dos Pesos')
plt.xlabel('Peso (kg)')
plt.ylabel('Quantidade')
plt.show()

# Top dietas
plt.figure(figsize=(10,5))
df['diet'].value_counts().head(10).plot(kind='bar')
plt.title('Dietas mais comuns')
plt.xlabel('Tipo de dieta')
plt.ylabel('Quantidade')
plt.xticks(rotation=45)
plt.show()

# Correlação
plt.figure(figsize=(6,4))
sns.heatmap(
    df[['length_m', 'weight_kg', 'height_m']].corr(),
    annot=True
)
plt.title('Correlação entre medidas')
plt.show()

print("Verificando valores faltantes:")
print(df.isnull().sum())

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

df.boxplot(column='length_m', by='diet', ax=axes[0,0])
axes[0,0].set_title('Comprimento por Tipo de Dieta')
axes[0,0].set_xlabel('Dieta')
axes[0,0].set_ylabel('Comprimento (metros)')

df.boxplot(column='weight_kg', by='geological_period', ax=axes[0,1])
axes[0,1].set_title('Peso por Período Geológico')
axes[0,1].set_xlabel('Período')
axes[0,1].set_ylabel('Peso (kg)')
axes[0,1].tick_params(axis='x', rotation=45)

scatter = axes[1,0].scatter(df['length_m'], df['height_m'], c=pd.Categorical(df['diet']).codes, alpha=0.6)
axes[1,0].set_title('Relação entre Altura e Comprimento')
axes[1,0].set_xlabel('Comprimento (m)')
axes[1,0].set_ylabel('Altura (m)')

df['lived_in'].value_counts().head(8).plot(kind='bar', ax=axes[1,1])
axes[1,1].set_title('Quantidade de Espécies por Região')
axes[1,1].set_xlabel('Região')
axes[1,1].set_ylabel('Número de Espécies')
axes[1,1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

plt.figure(figsize=(10,6))
sns.violinplot(data=df, x='diet', y='intelligence_level')
plt.title('Distribuição da Inteligência por Tipo de Dieta')
plt.show()

print("\nPossíveis problemas identificados:")
print("- Valores ausentes em diversas colunas")
print("- Possíveis outliers em peso e comprimento")
print("- Inconsistências na escrita das categorias")
print("- Dados numéricos com valores zero ou negativos")


df_clean = df.copy()

print(f"Registros antes da limpeza: {len(df_clean)}")
df_clean = df_clean.drop_duplicates()
print(f"Registros após remover duplicatas: {len(df_clean)}")

print("\nTratando valores ausentes:")
for col in ['length_m', 'weight_kg', 'height_m', 'intelligence_level']:
    if df_clean[col].isnull().any():
        mediana = df_clean[col].median()
        df_clean[col].fillna(mediana, inplace=True)
        print(f"{col}: preenchido com mediana {mediana:.2f}")

for col in ['meaning', 'diet', 'locomotion', 'geological_period', 'lived_in', 'behavior_notes', 'fossil_location', 'notable_features']:
    if col in df_clean.columns and df_clean[col].isnull().any():
        df_clean[col].fillna('Desconhecido', inplace=True)
        print(f"{col}: preenchido com 'Desconhecido'")

print("\nPadronizando categorias:")
df_clean['diet'] = df_clean['diet'].str.strip().str.capitalize()
df_clean.loc[~df_clean['diet'].isin(['Carnívoro', 'Herbívoro', 'Onívoro']), 'diet'] = 'Desconhecido'

df_clean['locomotion'] = df_clean['locomotion'].str.strip().str.capitalize()

print("\nTratando outliers:")
for col in ['length_m', 'weight_kg', 'height_m']:
    Q1 = df_clean[col].quantile(0.25)
    Q3 = df_clean[col].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR
    
    outliers = df_clean[(df_clean[col] < limite_inferior) | (df_clean[col] > limite_superior)]
    if len(outliers) > 0:
        mediana = df_clean[col].median()
        df_clean.loc[(df_clean[col] < limite_inferior) | (df_clean[col] > limite_superior), col] = mediana
        print(f"{col}: {len(outliers)} outliers substituídos pela mediana")

for col in ['length_m', 'weight_kg', 'height_m']:
    df_clean.loc[df_clean[col] <= 0, col] = df_clean[col].median()

print(f"\nDataset após limpeza: {len(df_clean)} registros, {len(df_clean.columns)} colunas")
print("\nNovas estatísticas:")
print(df_clean[['length_m', 'weight_kg', 'height_m', 'intelligence_level']].describe())


def classificar_tamanho(comprimento):
    if comprimento < 3:
        return 'Pequeno'
    elif comprimento < 10:
        return 'Médio'
    elif comprimento < 20:
        return 'Grande'
    else:
        return 'Gigante'

df_clean['categoria_tamanho'] = df_clean['length_m'].apply(classificar_tamanho)

def classificar_peso(peso):
    if peso < 100:
        return 'Leve'
    elif peso < 1000:
        return 'Médio'
    elif peso < 5000:
        return 'Pesado'
    else:
        return 'Muito Pesado'

df_clean['categoria_peso'] = df_clean['weight_kg'].apply(classificar_peso)

df_clean['indice_robustez'] = df_clean['weight_kg'] / (df_clean['length_m'] ** 2 * df_clean['height_m'] + 0.001)

df_clean['e_gigante'] = ((df_clean['length_m'] > 15) | (df_clean['weight_kg'] > 5000)).astype(int)

df_clean['proporcao_altura_comprimento'] = df_clean['height_m'] / (df_clean['length_m'] + 0.001)

def classificar_inteligencia(nivel):
    try:
        nivel = float(nivel)
    except (ValueError, TypeError): #isso aqui foi para os valores numeros n serem lidos como desconhecidos
        return 'Desconhecido'
    if nivel < 0.3:
        return 'Baixa'
    elif nivel < 0.6:
        return 'Média'
    else:
        return 'Alta'

df_clean['categoria_inteligencia'] = df_clean['intelligence_level'].apply(classificar_inteligencia)

df_clean['first_discovered'] = pd.to_numeric(df_clean['first_discovered'], errors='coerce')
df_clean['decada_descoberta'] = (df_clean['first_discovered'] // 10) * 10

print("Novas características criadas:")
print("- categoria_tamanho (Pequeno, Médio, Grande, Gigante)")
print("- categoria_peso (Leve, Médio, Pesado, Muito Pesado)")
print("- indice_robustez (medida de robustez corporal)")
print("- e_gigante (indica se é um dinossauro gigante)")
print("- proporcao_altura_comprimento (formato corporal)")
print("- categoria_inteligencia (Baixa, Média, Alta)")
print("- decada_descoberta (agrupamento por década)")

print("\nExemplo dos dados enriquecidos:")
colunas_exemplo = ['scientific_name', 'length_m', 'categoria_tamanho', 'weight_kg', 'categoria_peso', 'e_gigante']
print(df_clean[colunas_exemplo].head(10))

print("=" * 60)
print("ANÁLISE POR TIPO DE DIETA")
print("=" * 60)

df_clean['intelligence_level'] = pd.to_numeric(df_clean['intelligence_level'], errors='coerce')

analise_dieta = df_clean.groupby('diet').agg({
    'length_m': ['mean', 'median'],
    'weight_kg': ['mean', 'median'],
    'height_m': ['mean', 'median'],
    'intelligence_level': ['mean', 'median']
}).round(2)
print(analise_dieta)

print("\n" + "=" * 60)
print("ANÁLISE POR PERÍODO GEOLÓGICO")
print("=" * 60)

analise_periodo = df_clean.groupby('geological_period').agg({
    'length_m': 'mean',
    'weight_kg': 'mean',
    'intelligence_level': 'mean'
}).round(2).sort_values('length_m', ascending=False)
print(analise_periodo)

print("\n" + "=" * 60)
print("RELAÇÃO ENTRE PERÍODO E DIETA")
print("=" * 60)

tabela_periodo_dieta = pd.pivot_table(df_clean, 
                                      values='scientific_name',
                                      index='geological_period',
                                      columns='diet',
                                      aggfunc='count',
                                      fill_value=0)
print(tabela_periodo_dieta)

print("\n" + "=" * 60)
print("ANÁLISE POR TIPO DE LOCOMOÇÃO")
print("=" * 60)

analise_locomocao = df_clean.groupby('locomotion').agg({
    'length_m': 'mean',
    'weight_kg': 'mean',
    'height_m': 'mean'
}).round(2)
print(analise_locomocao)

print("\n" + "=" * 60)
print("DINOSSAUROS GIGANTES POR PERÍODO")
print("=" * 60)

proporcao_gigantes = df_clean.groupby('geological_period')['e_gigante'].mean().round(3) * 100
print(proporcao_gigantes)

print("\n" + "=" * 60)
print("ÍNDICE DE ROBUSTEZ POR DIETA")
print("=" * 60)

robustez_dieta = df_clean.groupby('diet')['indice_robustez'].mean().round(2)
print(robustez_dieta)

print("\n" + "=" * 60)
print("EVOLUÇÃO TEMPORAL DAS DESCOBERTAS")
print("=" * 60)

evolucao_decadas = df_clean.groupby('decada_descoberta').agg({
    'length_m': 'mean',
    'weight_kg': 'mean'
}).round(2).dropna()
print(evolucao_decadas)

fig, axes = plt.subplots(2, 2, figsize=(14, 10))

tamanho_dieta = df_clean.groupby('diet')['length_m'].mean().sort_values()
axes[0,0].bar(tamanho_dieta.index, tamanho_dieta.values, color='steelblue')
axes[0,0].set_title('Comprimento Médio por Tipo de Dieta')
axes[0,0].set_xlabel('Dieta')
axes[0,0].set_ylabel('Comprimento (metros)')

peso_periodo = df_clean.groupby('geological_period')['weight_kg'].mean().sort_values()
axes[0,1].bar(peso_periodo.index, peso_periodo.values, color='coral')
axes[0,1].set_title('Peso Médio por Período Geológico')
axes[0,1].set_xlabel('Período')
axes[0,1].set_ylabel('Peso (kg)')
axes[0,1].tick_params(axis='x', rotation=45)

inteligencia_dieta = df_clean.groupby('diet')['intelligence_level'].mean().sort_values()
axes[1,0].bar(inteligencia_dieta.index, inteligencia_dieta.values, color='seagreen')
axes[1,0].set_title('Nível de Inteligência por Dieta')
axes[1,0].set_xlabel('Dieta')
axes[1,0].set_ylabel('Inteligência')

gigantes_periodo = df_clean.groupby('geological_period')['e_gigante'].mean() * 100
axes[1,1].bar(gigantes_periodo.index, gigantes_periodo.values, color='gold')
axes[1,1].set_title('Porcentagem de Dinossauros Gigantes por Período')
axes[1,1].set_xlabel('Período')
axes[1,1].set_ylabel('Percentual (%)')
axes[1,1].tick_params(axis='x', rotation=45)

plt.tight_layout()
plt.show()

print("\n" + "=" * 60)
print("CONCLUSÕES PRINCIPAIS")
print("=" * 60)
print(f"1. Dieta com maior comprimento médio: {tamanho_dieta.index[-1]} ({tamanho_dieta.values[-1]:.1f} metros)")
print(f"2. Período com maior peso médio: {peso_periodo.index[-1]} ({peso_periodo.values[-1]:.0f} kg)")
print(f"3. Dieta mais inteligente: {inteligencia_dieta.index[-1]} (nível {inteligencia_dieta.values[-1]:.2f})")
print(f"4. Período com mais gigantes: {gigantes_periodo.idxmax()} ({gigantes_periodo.max():.1f}%)")
print(f"5. Dieta mais robusta: {robustez_dieta.idxmax()} (índice {robustez_dieta.max():.2f})")