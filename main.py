#Code by MetaPython
#Projeto: DbProjOne 
#Equipe: DEV
#Data: 16/12/2026
from connection import conectar
def testar():
    try:
        conn = conectar()
        #cursor = conn.cursor()
        cursor = conn.cursor(dictionary=True)

        cursor.execute("SELECT * FROM tbCustomerOne")
        resultados = cursor.fetchall()

        print("Conectou!")
        print(f"Encontrou {len(resultados)} registros em tbCustomerOne")
        for linha in resultados:
            print(linha)

        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Erro: {e}")

if __name__ == "__main__":
    testar()