# 🏦 Financial Risk Analysis: Identifying the "Bad Payer" Identikit

### 🎯 Obiettivo del Progetto
L'obiettivo di questa analisi è identificare le caratteristiche demografiche e finanziarie che distinguono i clienti affidabili da quelli a rischio di insolvenza (**Default**). Utilizzando il dataset "German Credit Risk", ho analizzato 1.000 record per costruire un profilo comportamentale dei debitori.

---

### 📊 Analisi e Insight Chiave

L'analisi ha rivelato quattro segnali premonitori (Red Flags) principali:

1.  **Età e Stabilità:** Esiste una correlazione negativa tra età e rischio. I clienti più giovani (20-30 anni) mostrano un tasso di default significativamente più alto rispetto ai profili senior.
2.  **Esposizione Temporale:** La durata del prestito è un fattore critico. I prestiti che superano i **24 mesi** vedono un incremento progressivo del rischio di mancato pagamento.
3.  **Finalità del Credito:** I prestiti erogati per scopi "immateriali" o speculativi (es. *Education*, *Business*) risultano statisticamente più rischiosi rispetto a quelli per beni tangibili (es. *Radio/TV*, *Auto*).
4.  **Housing:** La proprietà immobiliare funge da indicatore di stabilità; chi vive in affitto o in alloggi gratuiti presenta una vulnerabilità finanziaria maggiore.

`![Dashboard Risultati](./analisi_rischio_credito.png)`
---

### 🛠️ Tech Stack & Metodologia
* **Python 3.x**: Linguaggio principale per l'analisi.
* **Pandas**: Pulizia dei dati e manipolazione di tabelle (gestione dei valori nulli e rinomina colonne).
* **Seaborn & Matplotlib**: Creazione di visualizzazioni avanzate (KDE Plots, Box Plots e Bar Plots).
* **Data Cleaning**: Gestione di nomi di colonne incoerenti e mappatura di valori categorici/numerici.

---

### 📁 Struttura del Repository
* `defaulter_profile.py`: Script Python principale per l'elaborazione dei dati e generazione grafici.
* `german_credit_risk.csv`: Dataset utilizzato per l'analisi.
* `analisi_rischio_credito.png`: Esportazione finale dei grafici di sintesi.

---

### 🚀 Come replicare l'analisi
1. Clona il repository:
   ```bash
   git clone [https://github.com/TUO-USERNAME/Financial-Risk-Analysis.git](https://github.com/TUO-USERNAME/Financial-Risk-Analysis.git)