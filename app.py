import os
import pyodbc
from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    # Az Azure App Service a "SQLAZURECONNSTR_" előtaggal teszi elérhetővé a Connection Stringet
    conn_str = os.environ.get("SQLAZURECONNSTR_DefaultConnection")
    
    if not conn_str:
        return "Hiba: Nem található a DefaultConnection beállítás!"

    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        cursor.execute("SELECT Id, Nev, Ar FROM Termekek")
        sorok = cursor.fetchall()
        
        html = "<h2>Termékek az Azure SQL adatbázisból:</h2><ul>"
        for sor in sorok:
            html += f"<li>{sor.Id}. <b>{sor.Nev}</b> – {sor.Ar} Ft</li>"
        html += "</ul>"
        return html
    except Exception as e:
        return f"Adatbázis hiba: {str(e)}"

if __name__ == "__main__":
    app.run()
