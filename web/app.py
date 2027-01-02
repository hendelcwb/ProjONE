# ProjONE Web - Flask reaproveitando dao/ e service/ existentes
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, jsonify, render_template, request, Response
from model.customer import Customer
from dao.customer_dao import CustomerDAO
from dao.customer_inf_dao import CustomerInfDAO
from service.validators import validar_cpf, validar_email
from service.foto import preparar_foto

app = Flask(__name__)
dao = CustomerDAO()
dao_inf = CustomerInfDAO()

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

# --- Foto de perfil + informacoes adicionais ---
@app.route("/api/clientes/<int:id_cliente>/info", methods=["GET"])
def buscar_info(id_cliente):
    info = dao_inf.buscar(id_cliente)
    if not info:
        return jsonify({"adic_info": "", "tem_foto": False})
    return jsonify({"adic_info": info["adic_info"] or "",
                    "tem_foto": info["foto_perfil"] is not None})

@app.route("/api/clientes/<int:id_cliente>/foto", methods=["GET"])
def buscar_foto(id_cliente):
    info = dao_inf.buscar(id_cliente)
    if not info or not info["foto_perfil"]:
        return Response(status=404)
    return Response(info["foto_perfil"],
                    mimetype=info["foto_mime"] or "image/jpeg")

@app.route("/api/clientes/<int:id_cliente>/info", methods=["POST"])
def salvar_info(id_cliente):
    foto_bytes = foto_mime = None
    arquivo = request.files.get("foto")
    if arquivo and arquivo.filename:
        foto_bytes, foto_mime = preparar_foto(arquivo.read())
    dao_inf.salvar(id_cliente, foto_bytes, foto_mime,
                   request.form.get("adic_info", ""))
    return jsonify({"mensagem": "Foto e informacoes salvas!"})

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
