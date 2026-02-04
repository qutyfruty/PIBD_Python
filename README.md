# Aplicație Gestiune Studenți & Cursuri

Acest proiect reprezintă o aplicație web dezvoltată în **Python** și **Flask** pentru gestionarea unei baze de date relaționale. Proiectul a fost realizat ca rezolvare a Temei 8 pentru cursul de Programarea Interfețelor pentru Baze de Date.

Aplicația gestionează entitățile **Studenți** și **Cursuri**, rezolvând asocierea de tip **M:N** dintre acestea prin intermediul tabelei de **Note**.

## Tehnologii Utilizate

* **Backend:** Python 3, Flask (Micro-framework)
* **Database:** MySQL, mysql-connector-python
* **Frontend:** HTML5, Jinja2 Templating
* **Styling:** Pico.css (Framework CSS minimalist)
* **Arhitectură:** Model-View-Controller (MVC)

## Funcționalități Principale

Aplicația implementează operațiuni **CRUD** complete (Create, Read, Update, Delete):

* ✅ **Vizualizare:** Tabele dinamice pentru studenți, cursuri și catalogul de note.
* ✅ **Adăugare:** Formulare pentru introducerea datelor noi.
* ✅ **Modificare:** Editarea datelor existente (cu pre-completarea câmpurilor).
* ✅ **Ștergere:** Posibilitatea de a șterge una sau mai multe înregistrări simultan (checkbox selection).
* ✅ **Relații M:N:** Gestionarea notelor care leagă un Student de un Curs.

## Structura Proiectului

```text
PIBD_PYTHON/
├── templates/              # Șabloane HTML (Jinja2)
│   ├── index.html          # Pagina principală
│   ├── layout.html         # Șablonul de bază (Master page)
│   ├── tabela_note.html    # Vizualizare note
│   ├── nou_nota.html       # Adăugare notă
│   └── ... (alte fișiere HTML)
├── app.py                  # Controller (Serverul Web Flask)
├── database.py             # Model (Interacțiunea cu MySQL)
├── facultate.sql           # Script pentru crearea bazei de date
└── README.md               # Documentație
```