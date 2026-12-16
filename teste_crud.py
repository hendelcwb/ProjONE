from dao.customer_dao import CustomerDAO

dao = CustomerDAO()

print("--- LISTAR ---")
for c in dao.listar():
    print(c)

print("\n--- ATUALIZAR nome ---")
# Pega o primeiro cliente e muda o nome
cliente = dao.listar()[0]
print(f"Antes: {cliente['nome']}")
# Para atualizar precisamos do objeto Customer, vamos fazer direto pelo DAO depois

print("\n--- EXCLUIR (lógico) ---")
# dao.excluir(1)
# print("Excluído! Ativo = 0")
# print("Listando de novo, tem que aparecer 0:")
# print(dao.listar())