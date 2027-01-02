
# dao/customer_inf_dao.py - foto de perfil + informacoes adicionais (1-para-1)
from connection import conectar

class CustomerInfDAO:
    def buscar(self, id_cliente):
        """Devolve dict com foto_perfil (bytes), foto_mime e adic_info, ou None."""
        conexao = conectar()
        try:
            cursor = conexao.cursor(dictionary=True)
            cursor.execute(
                "SELECT id, foto_perfil, foto_mime, adic_info "
                "FROM tbcustomerone_inf WHERE id = %s", (id_cliente,))
            return cursor.fetchone()
        finally:
            conexao.close()

    def salvar(self, id_cliente, foto_bytes=None, foto_mime=None, adic_info=None):
        """Insere ou atualiza (upsert). Foto None mantem a foto atual."""
        conexao = conectar()
        try:
            cursor = conexao.cursor()
            cursor.execute("""
                INSERT INTO tbcustomerone_inf (id, foto_perfil, foto_mime, adic_info)
                VALUES (%s, %s, %s, %s)
                ON DUPLICATE KEY UPDATE
                    foto_perfil = COALESCE(VALUES(foto_perfil), foto_perfil),
                    foto_mime   = COALESCE(VALUES(foto_mime), foto_mime),
                    adic_info   = VALUES(adic_info)
            """, (id_cliente, foto_bytes, foto_mime, adic_info))
            conexao.commit()
        finally:
            conexao.close()

