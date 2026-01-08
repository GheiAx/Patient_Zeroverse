# ⚕️💊 Patient Zeroverse

Patient Zeroverse è un gestionale sanitario sviluppato in **Python** utilizzando **FastAPI**, **SQLite** e **Jinja2**, che consente la gestione completa (CRUD) di **pazienti**, **dottori** e **malattie**, mantenendo relazioni coerenti tra le entità e una visualizzazione strutturata dei dati clinici.

L’applicazione è accessibile tramite browser e utilizza un’interfaccia web semplice con modifica inline dei dati.

---

## 🎯 Obiettivo del progetto

Il progetto è stato realizzato a scopo **didattico**, con l’obiettivo di:
- applicare FastAPI in un contesto reale
- gestire database relazionali
- implementare operazioni CRUD complete
- separare backend, database e frontend
- simulare un gestionale sanitario realistico

---

## 🧬 Funzionalità

### Pazienti
- Creazione, visualizzazione, modifica ed eliminazione
- Associazione a un dottore e a una malattia
- Modifica inline con flusso **Edit → Annulla → Salva**
- Una sola riga modificabile alla volta

### Dottori
- CRUD completo
- Modifica inline
- Eliminazione bloccata se associati a pazienti

### Malattie
- CRUD completo
- Modifica inline
- Eliminazione bloccata se associate a pazienti

---

## 🛠️ Tecnologie utilizzate

- Python 
- FastAPI
- Uvicorn
- SQLite
- Jinja2
- HTML e CSS
- JavaScript (vanilla)

---

## 📂 Struttura del progetto
patient-zeroverse/
│
├── main.py
├── database.py
├── patient_zeroverse.db
│
├── templates/
│ └── index.html


## Avvio
Aprire il terminare ed accedere alla cartella con: cd percorso (Windows)
Crea e attiva un ambiente virtuale: 
bash = python -m venv venv   Windows = venv\Scripts\activate
Avvia con: uvicorn main:app 
Successivamente andare a: http://127.0.0.1:8000

Presentazione: https://1drv.ms/p/c/e933a63896cba868/IQDj4GHsRILcQJfgaciG00BuARJORTwg9f_LilRURA2y_eg?e=yCMLPz
