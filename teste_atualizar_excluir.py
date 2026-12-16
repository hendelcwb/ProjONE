from model.customer import Customer
from dao.customer_dao import CustomerDAO

dao = CustomerDAO()

print("--- 1. LISTAR ANTES ---")
for c in dao.listar():
    print(c)

# Pega o cliente que a gente inseriu (ID 1)
dados = dao.listar()[0]
print(f"\nVamos atualizar o ID {dados['id']} - Nome atual: {dados['nome']}")

# 2. ATUALIZAR
# O DAO precisa de um objeto Customer completo para atualizar
cliente_atualizado = Customer(
    id=dados['id'],
    nome="Hendel ATUALIZADO",
    cpf=dados['cpf'],
    cep=dados['cep'],
    logradouro=dados['logradouro'],
    numero=dados['numero'],
    complemento=dados['complemento'],
    bairro=dados['bairro'],
    cidade=dados['cidade'],
    uf=dados['uf'],
    telefone_fixo=dados['telefone_fixo'],
    celular="43988887777",  # Vamos mudar o celular também
    email="hendel.novo@teste.com" # E o email
)

dao.atualizar(cliente_atualizado)
print("✅ Atualizado!")

print("\n--- 2. LISTAR DEPOIS DE ATUALIZAR ---")
for c in dao.listar():
    print(c)

# 3. EXCLUIR (lógica - só muda ativo para 0, não apaga de verdade)
print(f"\nVamos excluir (lógico) o ID {dados['id']}")
dao.excluir(dados['id'])
print("✅ Excluído! (ativo = 0)")

print("\n--- 3. LISTAR DEPOIS DE EXCLUIR ---")
lista_final = dao.listar()
print(f"Encontrou {len(lista_final)} registros ativos")
for c in lista_final:
    print(c)

#print("\nSe apareceu 0 registros ativos, a exclusão lógica funcionou!")