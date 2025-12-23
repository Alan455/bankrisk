import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

# ==========================================
# 1. CARICAMENTO DATI
# ==========================================
script_dir = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(script_dir, 'german_credit_risk.csv')

print(f"📂 Apro il file: {file_path}")

if os.path.exists(file_path):
    df = pd.read_csv(file_path)
    print(f"✅ Dati caricati: {df.shape[0]} righe.")
else:
    print(f"❌ File non trovato.")
    exit()

# ==========================================
# 2. RINOMINA COLONNE (La correzione specifica per te)
# ==========================================
# Questa mappa collega i nomi del TUO file (sinistra) ai nomi che vuole il CODICE (destra)
rename_map = {
    'credit_risk': 'Risk',
    'status': 'Checking account',
    'amount': 'Credit amount',
    'savings': 'Saving accounts',
    'duration': 'Duration',
    'age': 'Age',
    'housing': 'Housing',
    'purpose': 'Purpose'
}

df.rename(columns=rename_map, inplace=True)
print("✅ Colonne rinominate correttamente.")

# ==========================================
# 3. DATA CLEANING & TRADUZIONE VALORI
# ==========================================
# Controllo se la colonna Risk è fatta di numeri (0/1) e la traduco in parole
# Di solito in questo dataset: 0 = bad, 1 = good (o viceversa, controlliamo)
unique_vals = df['Risk'].unique()
print(f"Valori trovati in Risk: {unique_vals}")

if 0 in unique_vals or 1 in unique_vals:
    # Mappatura standard per questo dataset specifico (South German Credit)
    # 0 = Bad, 1 = Good
    df['Risk'] = df['Risk'].map({0: 'bad', 1: 'good'})
    print("🔄 Ho convertito Risk da numeri (0/1) a testo (bad/good).")

# Pulizia nulli
df['Saving accounts'] = df['Saving accounts'].fillna('unknown')
df['Checking account'] = df['Checking account'].fillna('unknown')

# ==========================================
# 4. L'IDENTIKIT DEL CATTIVO PAGATORE
# ==========================================
bad_payers = df[df['Risk'] == 'bad']
good_payers = df[df['Risk'] == 'good']

print(f"\n--- NUMERI CHIAVE ---")
print(f"Cattivi Pagatori: {len(bad_payers)}")
print(f"Buoni Pagatori:   {len(good_payers)}")

confronto = df.groupby('Risk')[['Age', 'Credit amount', 'Duration']].mean()
print("\n--- CONFRONTO MEDIE ---")
print(confronto.round(1))

# ==========================================
# 5. VISUALIZZAZIONE
# ==========================================
plt.figure(figsize=(14, 8))
sns.set_theme(style="whitegrid")

# Grafico 1: Età
plt.subplot(2, 2, 1)
sns.kdeplot(data=df, x='Age', hue='Risk', fill=True, palette={'good': 'green', 'bad': 'red'}, alpha=0.3)
plt.title('Distribuzione Età (Chi rischia di più?)')

# Grafico 2: Durata
plt.subplot(2, 2, 2)
sns.boxplot(data=df, x='Risk', y='Duration', palette={'good': 'green', 'bad': 'red'})
plt.title('Durata del Prestito (Mesi)')

# Grafico 3: Scopo
plt.subplot(2, 2, 3)
if 'Purpose' in df.columns:
    # Calcoliamo la % di 'bad' sul totale di ogni categoria
    total_by_purpose = df.groupby('Purpose').size()
    bad_by_purpose = df[df['Risk']=='bad'].groupby('Purpose').size()
    
    # Gestiamo eventuali categorie che hanno 0 bad payers
    risk_pct = (bad_by_purpose / total_by_purpose * 100).fillna(0).sort_values(ascending=False)
    
    sns.barplot(x=risk_pct.index, y=risk_pct.values, palette="Reds_r")
    plt.xticks(rotation=45, ha='right')
    plt.title('% Default per Scopo')
    plt.ylabel('% di Default')

# Grafico 4: Casa
plt.subplot(2, 2, 4)
if 'Housing' in df.columns:
    housing_risk = pd.crosstab(df['Housing'], df['Risk'], normalize='index') * 100
    # Se per caso manca la colonna 'bad' dopo la crosstab (raro), la gestiamo
    if 'bad' in housing_risk.columns:
        sns.barplot(x=housing_risk.index, y=housing_risk['bad'], palette="magma")
    else:
        sns.barplot(x=housing_risk.index, y=[0]*len(housing_risk), palette="magma")
    plt.title('Rischio per Abitazione')
    plt.ylabel('% Default')

plt.tight_layout()
print("\n📊 Grafici Generati! Controlla la finestra.")
plt.show()