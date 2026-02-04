import mysql.connector

class Database:
    
    def __init__(self):
        self.con = None
        self.cursor = None
        self.error = ""

    def connect(self, db="facultate"):
        try:
            self.con = mysql.connector.connect(
                user='root', # trebuie schimbat
                password='parolaptbazadedate',# trebuie schimbat
                host='localhost', # trebuie schimbat
                database=db
            )
            # dictionary=True dă rezultatele ca {'nume': 'Gigel'}, nu ca ('Gigel',)
            self.cursor = self.con.cursor(dictionary=True)
            return True
        except mysql.connector.Error as err:
            self.error = f"Eroare Conexiune: {err}"
            return False

    def disconnect(self):
        try:
            if self.cursor:
                self.cursor.close()
            if self.con:
                self.con.close()
        except mysql.connector.Error as err:
            self.error = f"Eroare Deconectare: {err}"

    def adaugaStudent(self, Nume, Prenume, Specializare):
        query = "INSERT INTO studenti (nume, prenume, specializare) VALUES (%s, %s, %s)"
        data = (Nume, Prenume, Specializare)
        try:
            self.cursor.execute(query, data)
            self.con.commit() # Important: Salvează modificările
        except mysql.connector.Error as err:
            self.error = f"Eroare adaugare student: {err}"
            self.con.rollback()

    def adaugaCurs(self, Denumire, Sala, Anul, Semestrul):
        query = "INSERT INTO cursuri (denumire, sala, anul, semestrul) VALUES (%s, %s, %s, %s)"
        data = (Denumire, Sala, Anul, Semestrul)
        try:
            self.cursor.execute(query, data)
            self.con.commit()
        except mysql.connector.Error as err:
            self.error = f"Eroare adaugare curs: {err}"
            self.con.rollback()

    def adaugaNota(self, IdCurs, IdStudent, Nota, DataNota):
        query = "INSERT INTO note (IdCurs, IdStudent, nota, datanota) VALUES (%s, %s, %s, %s)"
        data = (IdCurs, IdStudent, Nota, DataNota)
        try:
            self.cursor.execute(query, data)
            self.con.commit()
        except mysql.connector.Error as err:
            self.error = f"Eroare adaugare nota: {err}"
            self.con.rollback()

    def vedeTabela(self, tabel):
        try:
            self.cursor.execute(f"SELECT * FROM `{tabel}`") 
            return self.cursor.fetchall() # Returnează toate rândurile
        except mysql.connector.Error as err:
            self.error = f"Eroare vedeTabela: {err}"
            return []

    def vedeNote(self):
        query = """
            SELECT s.nume, s.prenume, c.denumire, n.nota, n.IdNota, n.datanota 
            FROM studenti s, cursuri c, note n 
            WHERE s.IdStudent = n.IdStudent AND c.IdCurs = n.IdCurs
            -- Sortează alfabetic după Numele și Prenumele studentului,
            -- apoi după denumirea cursului.
            ORDER BY s.nume ASC, s.prenume ASC, c.denumire ASC
        """
        try:
            self.cursor.execute(query)
            return self.cursor.fetchall()
        except mysql.connector.Error as err:
            self.error = f"Eroare vedeNote: {err}"
            return []

    def stergeDateTabela(self, primaryKeys, tabela, dupaID):
        try:
            format_strings = ','.join(['%s'] * len(primaryKeys))
            query = f"DELETE FROM `{tabela}` WHERE `{dupaID}` IN ({format_strings})"
            
            self.cursor.execute(query, tuple(primaryKeys))
            self.con.commit()
        except mysql.connector.Error as err:
            self.error = f"Eroare stergere: {err}"
            self.con.rollback()

    def modificaTabela(self, tabela, IDTabela, ID, campuri, valori):
        set_clause = ", ".join([f"`{camp}` = %s" for camp in campuri])
        
        query = f"UPDATE `{tabela}` SET {set_clause} WHERE `{IDTabela}` = %s"
        
        # Adaugă ID-ul la sfârșitul listei de valori
        data = list(valori)
        data.append(ID)
        
        try:
            self.cursor.execute(query, tuple(data))
            self.con.commit()
        except mysql.connector.Error as err:
            self.error = f"Eroare modificare: {err}"
            self.con.rollback()

    def intoarceLinieDupaId(self, tabela, denumireId, ID):
        query = f"SELECT * FROM `{tabela}` WHERE `{denumireId}` = %s"
        try:
            self.cursor.execute(query, (ID,)) # (ID,) este un tuplu cu un singur element
            return self.cursor.fetchone() # Returnează un singur rând
        except mysql.connector.Error as err:
            self.error = f"Eroare intoarceLinie: {err}"
            return None

    def intoarceNotaId(self, ID):
        query = """
            SELECT s.nume, s.prenume, s.specializare, c.denumire, c.sala, 
                   c.anul, c.semestrul, n.IdNota, n.IdCurs, n.IdStudent, n.nota, n.datanota 
            FROM studenti s, cursuri c, note n 
            WHERE s.IdStudent = n.IdStudent AND c.IdCurs = n.IdCurs AND n.IdNota = %s
        """
        try:
            self.cursor.execute(query, (ID,))
            return self.cursor.fetchone()
        except mysql.connector.Error as err:
            self.error = f"Eroare intoarceNotaId: {err}"
            return None