import re
import requests

def validar_cpf(cpf):
    cpf = re.sub(r'\D', '', cpf)
    if len(cpf) != 11 or cpf == cpf[0] * 11:
        return False
    for i in [9, 10]:
        soma = sum(int(cpf[j]) * ((i+1)-j) for j in range(i))
        dig = (soma * 10 % 11) % 10
        if dig != int(cpf[i]):
            return False
    return True

def validar_email(email):
    return re.match(r'^[\w\.-]+@[\w\.-]+\.\w+$', email) is not None

def buscar_cep(cep):
    cep = re.sub(r'\D', '', cep)
    if len(cep) != 8:
        return None
    r = requests.get(f"https://viacep.com.br/ws/{cep}/json/")
    if r.status_code == 200:
        dados = r.json()
        if "erro" not in dados:
            return dados
    return None