import psycopg2

try:
    conn = psycopg2.connect(
        host="localhost",
        port=5432,
        database="blipbloup",
        user="postgres",           
        password="new"  # mot de passe réel
    )
    cur = conn.cursor()
    cur.execute("SELECT 1;")
    print("Connexion OK :", cur.fetchone())  # doit afficher (1,)
    conn.close()
except Exception as e:
    print("Erreur de connexion :", e)
