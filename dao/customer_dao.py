from connection import conectar

class CustomerDAO:
    def adicionar(self, c):
        conn = conectar()
        cur = conn.cursor()
        cur.execute("""
            INSERT INTO tbCustomerOne
            (nome, cpf, cep, logradouro, numero, complemento, bairro, cidade, uf, telefone_fixo, celular, email)
            VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)
        """, (c.nome, c.cpf, c.cep, c.logradouro, c.numero, c.complemento,
              c.bairro, c.cidade, c.uf, c.telefone_fixo, c.celular, c.email))
        conn.commit()
        c.id = cur.lastrowid
        cur.close()
        conn.close()
        return c

    def listar(self):
        conn = conectar()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM tbCustomerOne WHERE ativo=1 ORDER BY nome")
        dados = cur.fetchall()
        cur.close()
        conn.close()
        return dados

    def atualizar(self, c):
        conn = conectar()
        cur = conn.cursor()
        cur.execute("""
            UPDATE tbCustomerOne SET nome=%s, cpf=%s, cep=%s, logradouro=%s,
            numero=%s, complemento=%s, bairro=%s, cidade=%s, uf=%s,
            telefone_fixo=%s, celular=%s, email=%s WHERE id=%s
        """, (c.nome, c.cpf, c.cep, c.logradouro, c.numero, c.complemento,
              c.bairro, c.cidade, c.uf, c.telefone_fixo, c.celular, c.email, c.id))
        conn.commit()
        cur.close()
        conn.close()

    def excluir(self, id):
        # Exclusão lógica
        conn = conectar()
        cur = conn.cursor()
        cur.execute("UPDATE tbCustomerOne SET ativo=0 WHERE id=%s", (id,))
        conn.commit()
        cur.close()
        conn.close()

    def buscar_por_id(self, id):
        conn = conectar()
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM tbCustomerOne WHERE id=%s", (id,))
        dados = cur.fetchone()
        cur.close()
        conn.close()
        return dados        