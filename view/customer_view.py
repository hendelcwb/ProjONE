# Code by MetaPython
# Projeto: DbProjOne - Cadastro de Clientes
# Equipe: DEV
#
# Tela no padrao visual.
# Organizacao: __init__ so chama os blocos; cada bloco cuida de uma parte.
#   _criar_campos()   -> rotulos e campos de digitacao
#   _criar_botoes()   -> Gravar / Excluir / Limpar / Fechar
#   _criar_grade()    -> tabela de clientes
#   _ligar_atalhos()  -> Alt+letra, estilo & do VB

import tkinter as tk
from tkinter import ttk, messagebox

from model.customer import Customer
from dao.customer_dao import CustomerDAO
from service.validators import validar_cpf, validar_email, buscar_cep

# ---------------------------------------------------------------- constantes
FONTE = ("Segoe UI", 10)
COR_FUNDO = "#F0F0F0"
COR_ROTULO = "#C00000"      # vermelho dos rotulos
COR_BOTAO = "#DCE6F1"

# (nome interno, rotulo na tela, largura do campo)
CAMPOS = [
    ("Id",            "ID",            18),
    ("Nome",          "Nome",          62),
    ("CPF",           "CPF",           28),
    ("CEP",           "CEP",           18),
    ("Logradouro",    "Logradouro",    62),
    ("Numero",        "Número",        18),
    ("Complemento",   "Complemento",   62),
    ("Bairro",        "Bairro",        48),
    ("Cidade",        "Cidade",        48),
    ("UF",            "UF",            10),
    ("Telefone Fixo", "Telefone Fixo", 28),
    ("Celular",       "Celular",       28),
    ("Email",         "E-mail",        62),
]

# campo da tela -> coluna no banco
MAPA_BANCO = {
    "Id": "id", "Nome": "nome", "CPF": "cpf", "CEP": "cep",
    "Logradouro": "logradouro", "Numero": "numero",
    "Complemento": "complemento", "Bairro": "bairro",
    "Cidade": "cidade", "UF": "uf",
    "Telefone Fixo": "telefone_fixo", "Celular": "celular",
    "Email": "email",
}


class CustomerView:
    def __init__(self, root):
        self.dao = CustomerDAO()
        self.root = root
        self.entries = {}

        root.title("ProjOne - Cadastro de Clientes - Code by MetaPython")
        root.geometry("1028x605")
        root.configure(bg=COR_FUNDO)

        self._criar_campos()
        self._criar_botoes()
        self._criar_grade()
        self._ligar_atalhos()

        self.carregar_lista()
        self.entries["Nome"].focus_set()
        
        #Comando para determinar tamanho da tela (geometry)
        #self.root.update_idletasks()
        #messagebox.showinfo("Tamanho pedido",
        #    f"{self.root.winfo_reqwidth()} x {self.root.winfo_reqheight()}")
    # ------------------------------------------------------------ montagem
    def _criar_campos(self):
        for linha, (nome, rotulo, largura) in enumerate(CAMPOS):
            tk.Label(self.root, text=rotulo, fg=COR_ROTULO, bg=COR_FUNDO,
                     font=FONTE).grid(row=linha, column=0, sticky="e",
                                      padx=(10, 6), pady=3)
            if nome == "CEP":
                self.entries[nome] = self._criar_campo_cep(linha, largura)
            else:
                self.entries[nome] = self._criar_campo(linha, largura)

        # Id bloqueado: usuario nao digita nem altera
        self.entries["Id"].configure(state="readonly",
                                      readonlybackground="#E8E8E8")

    def _criar_campo(self, linha, largura):
        campo = tk.Entry(self.root, width=largura, font=FONTE,
                         relief="solid", bd=1)
        campo.grid(row=linha, column=1, sticky="w", pady=3)
        return campo

    def _criar_campo_cep(self, linha, largura):
        """Campo CEP com o botao Buscar coladinho, no mesmo frame."""
        frame = tk.Frame(self.root, bg=COR_FUNDO)
        frame.grid(row=linha, column=1, sticky="w", pady=3)

        campo = tk.Entry(frame, width=largura, font=FONTE,
                         relief="solid", bd=1)
        campo.pack(side="left")

        tk.Button(frame, text="Buscar CEP", fg="#0000C0", underline=0,
                  font=("Segoe UI", 9),
                  command=self.buscar_cep).pack(side="left", padx=6)
        return campo

    def _criar_botoes(self):
        frame = tk.Frame(self.root, bg=COR_FUNDO)
        frame.grid(row=13, column=0, columnspan=3, sticky="ew", pady=14)

        # (texto, cor do texto, acao) - underline=0 sublinha a 1a letra
        botoes = [("Gravar",  "#009000", self.gravar),
                  ("Excluir", "#C00000", self.excluir),
                  ("Limpar",  "#0000C0", self.limpar_campos)]
        for texto, cor, acao in botoes:
            tk.Button(frame, text=texto, fg=cor, width=14, underline=0,
                      font=FONTE, bg=COR_BOTAO,
                      command=acao).pack(side="left", padx=18)

        tk.Button(frame, text="Fechar", fg="#0000C0", width=14, underline=0,
                  font=FONTE, bg=COR_BOTAO,
                  command=self.root.destroy).pack(side="right", padx=18)

    def _criar_grade(self):
        colunas = ("id", "nome", "cpf", "celular", "email")
        larguras = {"id": 50, "nome": 300, "cpf": 180,
                    "celular": 180, "email": 300}

        self.tree = ttk.Treeview(self.root, columns=colunas,
                                 show="headings", height=6)
        for coluna in colunas:
            self.tree.heading(coluna, text=coluna)
            self.tree.column(coluna, width=larguras[coluna])

        estilo = ttk.Style()
        estilo.configure("Treeview", font=FONTE, rowheight=22)
        estilo.configure("Treeview.Heading", font=FONTE)
        estilo.map("Treeview", background=[("selected", "black")],
                   foreground=[("selected", "white")])

        self.tree.grid(row=14, column=0, columnspan=3, sticky="nsew",
                       padx=8, pady=6)
        self.tree.bind("<<TreeviewSelect>>", self.carregar_selecionado)

    def _ligar_atalhos(self):
        """Alt+letra, equivalente ao &Gravar do VB."""
        atalhos = {"g": self.gravar, "e": self.excluir,
                   "l": self.limpar_campos, "b": self.buscar_cep,
                   "f": self.root.destroy}
        for letra, acao in atalhos.items():
            self.root.bind(f"<Alt-{letra}>", lambda evento, a=acao: a())

    # --------------------------------------------------------------- acoes
    def buscar_cep(self):
        dados = buscar_cep(self.entries["CEP"].get())
        if not dados:
            messagebox.showerror("CEP", "CEP inválido ou não encontrado!")
            return
        for campo, chave in [("Logradouro", "logradouro"),
                             ("Bairro", "bairro"),
                             ("Cidade", "localidade"),
                             ("UF", "uf")]:
            self._escrever(campo, dados[chave])

    def gravar(self):
        cliente = self._ler_campos()
        if not validar_cpf(cliente.cpf):
            messagebox.showerror("Erro", "CPF inválido!")
            return
        if not validar_email(cliente.email):
            messagebox.showerror("Erro", "E-mail inválido!")
            return

        id_texto = self.entries["Id"].get().strip()   # strip = Trim do VB
        if id_texto:                    # Id preenchido: atualiza
            cliente.id = int(id_texto)
            self.dao.atualizar(cliente)
            messagebox.showinfo("OK", "Cliente atualizado!")
        else:                           # Id vazio: adiciona
            self.dao.adicionar(cliente)
            messagebox.showinfo("OK", f"Cliente adicionado! ID: {cliente.id}")

        self.limpar_campos()
        self.carregar_lista()

    def excluir(self):
        selecionado = self.tree.selection()
        if not selecionado:
            messagebox.showwarning("Aviso", "Selecione um cliente na tabela!")
            return
        id_cliente = self.tree.item(selecionado[0])["values"][0]
        if messagebox.askyesno("Excluir", "Deseja excluir este cliente?"):
            self.dao.excluir(id_cliente)
            messagebox.showinfo("OK", "Cliente excluído!")
            self.limpar_campos()
            self.carregar_lista()

    def limpar_campos(self):
        for nome in self.entries:
            self._escrever(nome, "")
        self.entries["Nome"].focus_set()

    # ------------------------------------------------------------ leitura
    def _ler_campos(self):
        e = self.entries
        return Customer(
            nome=e["Nome"].get(), cpf=e["CPF"].get(), cep=e["CEP"].get(),
            logradouro=e["Logradouro"].get(), numero=e["Numero"].get(),
            complemento=e["Complemento"].get(), bairro=e["Bairro"].get(),
            cidade=e["Cidade"].get(), uf=e["UF"].get(),
            telefone_fixo=e["Telefone Fixo"].get(),
            celular=e["Celular"].get(), email=e["Email"].get(),
        )

    def carregar_lista(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        for linha in self.dao.listar():
            self.tree.insert("", "end", values=(
                linha["id"], linha["nome"], linha["cpf"],
                linha["celular"], linha["email"]))

    def carregar_selecionado(self, evento):
        selecionado = self.tree.selection()
        if not selecionado:
            return
        id_cliente = self.tree.item(selecionado[0])["values"][0]
        dados = self.dao.buscar_por_id(id_cliente)
        if not dados:
            return
        for campo_tela, coluna_banco in MAPA_BANCO.items():
            self._escrever(campo_tela, dados[coluna_banco] or "")

    def _escrever(self, nome_campo, valor):
        """Escreve num campo, destravando o Id readonly se precisar."""
        campo = self.entries[nome_campo]
        if nome_campo == "Id":
            campo.configure(state="normal")
        campo.delete(0, tk.END)
        campo.insert(0, valor)
        if nome_campo == "Id":
            campo.configure(state="readonly")
