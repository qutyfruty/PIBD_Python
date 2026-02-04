from flask import Flask, render_template, request, redirect, url_for, flash
from database import Database 
# actiune_Student.jsp (o pagină vizibilă) a fost înlocuit de def actiune_student(): 
# (o funcție logică invizibilă în app.py). De aceea nu mai e nevoie de un fișier actiune_Student.html.

app = Flask(__name__)
# este necesară pentru a afișa mesaje de eroare (flash)
app.secret_key = 'cheie_secreta_foarte_complicata' 

# --- RUTA PRINCIPALĂ ---
@app.route("/")
def index():
    return render_template("index.html")

# =================================================================
# --- RUTE PENTRU STUDENTI ---
# =================================================================

@app.route("/tabela_studenti")
def tabela_studenti():
    db = Database()
    studenti = [] # Inițializează ca listă goală
    if db.connect():
        studenti = db.vedeTabela("studenti")
        db.disconnect()
    else:
        flash(f"Eroare de conectare: {db.error}", "error") # Trimite eroare
        
    return render_template("tabela_studenti.html", studenti=studenti)

@app.route("/studenti/actiune", methods=["POST"])
def actiune_student():
    actiune = request.form.get('actiune')
    pks = request.form.getlist('primarykey') # Ia TOATE checkbox-urile bifate

    if not pks:
        flash("Eroare: Nu ati selectat nicio linie!", "error")
        return redirect(url_for('tabela_studenti'))

    if actiune == "Modifica Linia Marcata":
        if len(pks) != 1:
            flash("Eroare: Pentru modificare, selectati exact o singura linie.", "error")
            return redirect(url_for('tabela_studenti'))
        
        # Trimite la formularul de modificare, cu ID-ul primei linii selectate
        return redirect(url_for('modifica_student', id=pks[0]))

    elif actiune == "Sterge Liniile Marcate":
        db = Database()
        if db.connect():
            db.stergeDateTabela(pks, "studenti", "IdStudent")
            db.disconnect()
            flash("Studentul/Studentii a(u) fost sters(i) cu succes.", "success")
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
        return redirect(url_for('tabela_studenti'))

@app.route("/studenti/nou", methods=["GET", "POST"])
def nou_student():
    if request.method == "POST":
        # CAZUL 2: Formularul a fost trimis
        nume = request.form.get('nume')
        prenume = request.form.get('prenume')
        specializare = request.form.get('specializare')
        
        db = Database()
        if db.connect():
            db.adaugaStudent(nume, prenume, specializare)
            db.disconnect()
            flash(f"Studentul {nume} {prenume} a fost adaugat.", "success")
            return redirect(url_for('tabela_studenti')) # Trimite înapoi la tabel
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
            return redirect(url_for('nou_student'))
            
    else:
        # CAZUL 1: Afișează formularul gol
        return render_template("nou_student.html")

@app.route("/studenti/modifica/<int:id>", methods=["GET", "POST"])
def modifica_student(id):
    if request.method == "POST":
        # CAZUL 2: Formularul de MODIFICARE a fost trimis
        id_student = request.form.get('IdStudent') # Din câmpul readonly
        nume = request.form.get('nume')
        prenume = request.form.get('prenume')
        specializare = request.form.get('specializare')
        
        campuri = ["nume", "prenume", "specializare"]
        valori = [nume, prenume, specializare]
        
        db = Database()
        if db.connect():
            db.modificaTabela("studenti", "IdStudent", id_student, campuri, valori)
            db.disconnect()
            flash(f"Studentul {nume} {prenume} a fost modificat.", "success")
            return redirect(url_for('tabela_studenti'))
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
            return redirect(url_for('modifica_student', id=id))
            
    else:
        # CAZUL 1: Afișează formularul PRE-COMPLETAT
        db = Database()
        student = None
        if db.connect():
            student = db.intoarceLinieDupaId("studenti", "IdStudent", id)
            db.disconnect()
        
        if student:
            return render_template("modifica_student.html", student=student)
        else:
            flash("Studentul nu a fost găsit.", "error")
            return redirect(url_for('tabela_studenti'))

# =================================================================
# --- RUTE PENTRU CURSURI ---
# =================================================================

@app.route("/tabela_cursuri")
def tabela_cursuri():
    db = Database()
    cursuri = []
    if db.connect():
        cursuri = db.vedeTabela("cursuri")
        db.disconnect()
    else:
        flash(f"Eroare de conectare: {db.error}", "error")
        
    return render_template("tabela_cursuri.html", cursuri=cursuri)

@app.route("/cursuri/actiune", methods=["POST"])
def actiune_curs():
    actiune = request.form.get('actiune')
    pks = request.form.getlist('primarykey')

    if not pks:
        flash("Nu ati selectat nicio linie!", "error")
        return redirect(url_for('tabela_cursuri'))

    if actiune == "Modifica Linia Marcata":
        if len(pks) != 1:
            flash("Pentru modificare, selectati exact o singura linie.", "error")
            return redirect(url_for('tabela_cursuri'))
        return redirect(url_for('modifica_curs', id=pks[0]))

    elif actiune == "Sterge Liniile Marcate":
        db = Database()
        if db.connect():
            db.stergeDateTabela(pks, "cursuri", "IdCurs")
            db.disconnect()
            flash("Cursul/Cursurile a(u) fost sters(e) cu succes.", "success")
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
        return redirect(url_for('tabela_cursuri'))

@app.route("/cursuri/nou", methods=["GET", "POST"])
def nou_curs():
    if request.method == "POST":
        denumire = request.form.get('denumire')
        sala = request.form.get('sala')
        anul = request.form.get('anul')
        semestrul = request.form.get('semestrul')
        
        db = Database()
        if db.connect():
            db.adaugaCurs(denumire, sala, anul, semestrul)
            db.disconnect()
            flash(f"Cursul {denumire} a fost adaugat.", "success")
            return redirect(url_for('tabela_cursuri'))
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
            return redirect(url_for('nou_curs'))
    else:
        return render_template("nou_curs.html")

@app.route("/cursuri/modifica/<int:id>", methods=["GET", "POST"])
def modifica_curs(id):
    if request.method == "POST":
        id_curs = request.form.get('IdCurs')
        denumire = request.form.get('denumire')
        sala = request.form.get('sala')
        anul = request.form.get('anul')
        semestrul = request.form.get('semestrul')
        
        campuri = ["denumire", "sala", "anul", "semestrul"]
        valori = [denumire, sala, anul, semestrul]
        
        db = Database()
        if db.connect():
            db.modificaTabela("cursuri", "IdCurs", id_curs, campuri, valori)
            db.disconnect()
            flash(f"Cursul {denumire} a fost modificat.", "success")
            return redirect(url_for('tabela_cursuri'))
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
            return redirect(url_for('modifica_curs', id=id))
    else:
        db = Database()
        curs = None
        if db.connect():
            curs = db.intoarceLinieDupaId("cursuri", "IdCurs", id)
            db.disconnect()
        
        if curs:
            return render_template("modifica_curs.html", curs=curs)
        else:
            flash("Cursul nu a fost găsit.", "error")
            return redirect(url_for('tabela_cursuri'))

# =================================================================
# --- RUTE PENTRU NOTE ---
# =================================================================

@app.route("/tabela_note")
def tabela_note():
    db = Database()
    note = []
    if db.connect():
        note = db.vedeNote()
        db.disconnect()
    else:
        flash(f"Eroare de conectare: {db.error}", "error")
        
    return render_template("tabela_note.html", note=note)

@app.route("/note/actiune", methods=["POST"])
def actiune_note():
    actiune = request.form.get('actiune')
    pks = request.form.getlist('primarykey')

    if not pks:
        flash("Nu ati selectat nicio linie!", "error")
        return redirect(url_for('tabela_note'))

    if actiune == "Modifica Linia Marcata":
        if len(pks) != 1:
            flash("Pentru modificare, selectati exact o singura linie.", "error")
            return redirect(url_for('tabela_note'))
        return redirect(url_for('modifica_nota', id=pks[0]))

    elif actiune == "Sterge Liniile Marcate":
        db = Database()
        if db.connect():
            db.stergeDateTabela(pks, "note", "IdNota")
            db.disconnect()
            flash("Nota/Notele a(u) fost stearsa(e) cu succes.", "success")
        else:
            flash(f"Eroare de conectare: {db.error}", "error")
        return redirect(url_for('tabela_note'))

@app.route("/note/nou", methods=["GET", "POST"])
def nou_nota():
    db = Database() # Avem nevoie de conexiune în ambele cazuri (GET și POST)
    if not db.connect():
        flash(f"Eroare de conectare: {db.error}", "error")
        return redirect(url_for('index'))

    if request.method == "POST":
        id_student = request.form.get('IdStudent')
        id_curs = request.form.get('IdCurs')
        nota = request.form.get('nota')
        datanota = request.form.get('datanota')
        
        db.adaugaNota(id_curs, id_student, nota, datanota)
        db.disconnect()
        flash(f"Nota a fost adaugata.", "success")
        return redirect(url_for('tabela_note'))
        
    else:
        # CAZUL 1 (GET): Trebuie să trimitem listele pentru dropdown-uri
        studenti = db.vedeTabela("studenti")
        cursuri = db.vedeTabela("cursuri")
        db.disconnect()
        return render_template("nou_nota.html", studenti=studenti, cursuri=cursuri)

@app.route("/note/modifica/<int:id>", methods=["GET", "POST"])
def modifica_nota(id):
    db = Database()
    if not db.connect():
        flash(f"Eroare de conectare: {db.error}", "error")
        return redirect(url_for('tabela_note'))

    if request.method == "POST":
        id_nota = request.form.get('IdNota')
        id_student = request.form.get('IdStudent')
        id_curs = request.form.get('IdCurs')
        nota_val = request.form.get('nota') 
        datanota = request.form.get('datanota')
        
        campuri = ["IdStudent", "IdCurs", "nota", "datanota"]
        valori = [id_student, id_curs, nota_val, datanota]
        
        db.modificaTabela("note", "IdNota", id_nota, campuri, valori)
        db.disconnect()
        flash(f"Nota {id_nota} a fost modificata.", "success")
        return redirect(url_for('tabela_note'))
        
    else:
        # CAZUL 1 (GET): Trimitem nota curentă + listele pentru dropdown-uri
        nota_curenta = db.intoarceLinieDupaId("note", "IdNota", id)
        studenti = db.vedeTabela("studenti")
        cursuri = db.vedeTabela("cursuri")
        db.disconnect()
        
        if nota_curenta:
            return render_template("modifica_nota.html", nota_curenta=nota_curenta, studenti=studenti, cursuri=cursuri)
        else:
            flash("Nota nu a fost găsită.", "error")
            return redirect(url_for('tabela_note'))

# --- Pornirea serverului ---
if __name__ == "__main__":
    app.run(debug=True) # debug=True repornește automat la orice modificare