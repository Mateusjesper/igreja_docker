import psycopg2
import os
import time

print("-----------------------------------")
print(" SISTEMA DA IGREJA INICIANDO ")
print("-----------------------------------")

time.sleep(10)

conexao = psycopg2.connect(
    host=os.getenv("DB_HOST"),
    database=os.getenv("DB_NAME"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD")
)

cursor = conexao.cursor()

print("Conectado ao PostgreSQL!")

cursor.execute("""
CREATE TABLE IF NOT EXISTS membros (
    id SERIAL PRIMARY KEY,
    nome VARCHAR(100),
    ministerio VARCHAR(100)
)
""")

print("Tabela membros criada!")

cursor.execute("""
INSERT INTO membros (nome, ministerio)
VALUES
('Mateus Pereira', 'Comunicação'),
('Gabriel Nascimento', 'Louvor'),
('Bruno Guilhen', 'Intercessão')
""")

conexao.commit()

print("Membros cadastrados!")

cursor.execute("SELECT * FROM membros")

dados = cursor.fetchall()

print("--------------------------------")
print(" MEMBROS DA IGREJA ")
print("--------------------------------")

for membro in dados:
    print(membro)

cursor.close()
conexao.close()

print("-----------------------------------")
print(" SISTEMA FINALIZADO ")
print("-----------------------------------")

while True:
    time.sleep(60)
