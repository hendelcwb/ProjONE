# ProjONE Web - Flask reaproveitando dao/ e service/ existentes
# Rode da pasta raiz do ProjONE:  python web/app.py
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify, render_template, request
from model.customer import Customer
from dao.customer_dao import CustomerDAO
from service.validators import validar_cpf, validar_email

app = Flask(__name__)
dao = CustomerDAO()

def somente_digitos(texto):
    return "".join(c for c in (texto or "") if c.isdigit())

def montar_cliente(dados):
    return Customer(
        nome=dados.get("nome",""), cpf=somente_digitos(dados.get("cpf")),
        cep=somente_digitos(dados.get("cep")), logradouro=dados.get("logradouro",""),
        numero=dados.get("numero",""), complemento=dados.get("complemento",""),
        bairro=dados.get("bairro",""), cidade=dados.get("cidade",""),
        uf=(dados.get("uf","") or "").upper()[:2],
        telefone_fixo=somente_digitos(dados.get("telefone_fixo")),
        celular=somente_digitos(dados.get("celular")),
        email=dados.get("email",""))

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/clientes", methods=["GET"])
def listar():
    return jsonify(dao.listar())

@app.route("/api/clientes/<int:id_cliente>", methods=["GET"])
def buscar(id_cliente):
    dados = dao.buscar_por_id(id_cliente)
    return (jsonify(dados), 200) if dados else (jsonify({"erro":"nao encontrado"}), 404)

@app.route("/api/clientes", methods=["POST"])
def gravar():
    dados = request.get_json(force=True)
    cliente = montar_cliente(dados)
    if not validar_cpf(cliente.cpf):
        return jsonify({"erro": "CPF invalido!"}), 400
    if not validar_email(cliente.email):
        return jsonify({"erro": "E-mail invalido!"}), 400
    if dados.get("id"):
        cliente.id = int(dados["id"])
        dao.atualizar(cliente)
        return jsonify({"mensagem": "Cliente atualizado!", "id": cliente.id})
    dao.adicionar(cliente)
    return jsonify({"mensagem": "Cliente adicionado!", "id": cliente.id})

@app.route("/api/clientes/<int:id_cliente>", methods=["DELETE"])
def excluir(id_cliente):
    dao.excluir(id_cliente)
    return jsonify({"mensagem": "Cliente excluido!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
