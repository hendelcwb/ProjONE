from model.customer import Customer
from dao.customer_dao import CustomerDAO
from service.validators import validar_cpf, validar_email, buscar_cep

# 1. Testa as validações
cpf_teste = "52998224725"  # CPF válido para teste
print("CPF válido?", validar_cpf(cpf_teste))
print("Email válido?", validar_email("hendel@teste.com"))

# 2. Testa o ViaCEP - busca endereço de Londrina
dados_cep = buscar_cep("86010-000")
print("Dados CEP:", dados_cep)

# 3. Cria o cliente usando os dados do CEP
cliente = Customer(
    nome="Hendel Teste",
    cpf=cpf_teste,
    cep="86010-000",
    logradouro=dados_cep['logradouro'],
    numero="123",
    complemento="Apto 1",
    bairro=dados_cep['bairro'],
    cidade=dados_cep['localidade'],
    uf=dados_cep['uf'],
    telefone_fixo="4333333333",
    celular="43999999999",
    email="hendel@teste.com"
)

# 4. Salva no banco
dao = CustomerDAO()
dao.adicionar(cliente)
print(f" Cliente inserido com ID: {cliente.id}")