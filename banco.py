import sqlite3
import os
import sys

if getattr(sys, "frozen", False):
    # Executando como .exe
    BASE_DIR = os.path.dirname(sys.executable)
else:
    # Executando pelo Python
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))

DB_NAME = os.path.join(BASE_DIR, "revisores.db")


def conectar():
    return sqlite3.connect(DB_NAME)


def criar_banco():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS posses(
            gabinete INTEGER PRIMARY KEY,
            juiz TEXT NOT NULL,
            data_posse TEXT NOT NULL
        )
    """)

    conn.commit()
    conn.close()


def cadastrar_posse(gabinete, juiz, data):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO posses (gabinete, juiz, data_posse)
        VALUES (?, ?, ?)
        ON CONFLICT(gabinete)
        DO UPDATE SET
            juiz = excluded.juiz,
            data_posse = excluded.data_posse;
    """, (gabinete, juiz, data))

    conn.commit()
    conn.close()


def obter_juizes_atuais():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT gabinete,
               juiz,
               data_posse
        FROM posses
        ORDER BY date(data_posse)
    """)

    dados = cursor.fetchall()

    conn.close()

    return dados


def limpar_banco():
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM posses")

    conn.commit()
    conn.close()


def excluir_posse(gabinete):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        DELETE FROM posses
        WHERE gabinete = ?
    """, (gabinete,))

    conn.commit()
    conn.close()

def buscar_por_gabinete(gabinete):
    conn = conectar()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT gabinete, juiz, data_posse
        FROM posses
        WHERE gabinete = ?
    """, (gabinete,))

    dado = cursor.fetchone()

    conn.close()
    return dado

