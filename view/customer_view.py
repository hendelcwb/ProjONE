#Code by MetaPython
#Projeto: DbProjOne - Cadastro de Clientes
#Equipe: DEV

import tkinter as tk
from tkinter import ttk, messagebox
from model.customer import Customer
from dao.customer_dao import CustomerDAO
from service.validators import validar_cpf, validar_email, buscar_cep

class CustomerView:
    def __init__(self, root):
        self.dao = CustomerDAO()
        self.root = root
        self.root.title("ProjOne - Cadastro de Clientes - Code by MetaPython")
        self.root.geometry("950x600")

        # Campos
        self.entries = {}
        campos = ["Nome","CPF","CEP","Logradouro","Numero","Complemento",
                  "Bairro","Cidade","UF","Telefone Fixo","Celular","Email"]
        for i, campo in enumerate(campos):
            tk.Label(root, text=campo).grid(row=i, column=0, sticky="w", padx=5)
            e = tk.Entry(root, width=50)
            e.grid(row=i, column=1, padx=5, pady=2)
            self.entries[campo] = e

        #Cria campo Id oculto na tela para receber CustomerId
        #Por esse campo que o sistema saberá se deverá Adicionar ou Editar um registro
        #Alteração realizada por Hendel em 24/12/2026
        e = tk.Entry(root, width=10)
        e.grid(row=1, column=3, padx=5, pady=2)
        self.entries["id"] = e 

        # Botão buscar CEP auto-preenche
        tk.Button(root, text="Buscar CEP", command=self.buscar_cep).grid(row=2, column=2)

        # Botões CRUD
        #Botões Adiciona/Alterar foram substituídos por GRAVAR 24/12/2026 by Hendel
        #tk.Button(root, text="Adicionar", bg="#4CAF50", fg="white", command=self.adicionar).grid(row=13, column=0, pady=10)
        #tk.Button(root, text="Editar", bg="#2196F3", fg="white", command=self.editar).grid(row=13, column=1)
        tk.Button(root,text="Gravar", bg= "#4CAF00", fg="black", command=self.gravar).grid(row=12, column=0 )
        tk.Button(root, text="Limpar", bg="#9E9E9E", fg="white", command=self.limpar_campos).grid(row=12, column=1)
        tk.Button(root, text="Excluir", bg="#F44336", fg="white", command=self.excluir).grid(row=12, column=2)

        # Tabela
        self.tree = ttk.Treeview(root, columns=("ID","Nome","CPF","Celular","Email"), show="headings")
        for col in ("ID","Nome","CPF","Celular","Email"):
            self.tree.heading(col, text=col)
        self.tree.grid(row=14, column=0, columnspan=3, sticky="nsew", padx=5)
        self.tree.bind("<<TreeviewSelect>>", self.carregar_selecionado)
        self.carregar_lista()

    def buscar_cep(self):
        dados = buscar_cep(self.entries["CEP"].get())
        if dados:
            self.entries["Logradouro"].delete(0, tk.END); self.entries["Logradouro"].insert(0, dados["logradouro"])
            self.entries["Bairro"].delete(0, tk.END); self.entries["Bairro"].insert(0, dados["bairro"])
            self.entries["Cidade"].delete(0, tk.END); self.entries["Cidade"].insert(0, dados["localidade"])
            self.entries["UF"].delete(0, tk.END); self.entries["UF"].insert(0, dados["uf"])
        else:
            messagebox.showerror("CEP", "CEP inválido ou não encontrado!")

    def get_customer(self):
        e = self.entries
        return Customer(
            nome=e["Nome"].get(), cpf=e["CPF"].get(), cep=e["CEP"].get(),
            logradouro=e["Logradouro"].get(), numero=e["Numero"].get(),
            complemento=e["Complemento"].get(), bairro=e["Bairro"].get(),
            cidade=e["Cidade"].get(), uf=e["UF"].get(),
            telefone_fixo=e["Telefone Fixo"].get(), celular=e["Celular"].get(),
            email=e["Email"].get()
        )

    def limpar_campos(self):
        for e in self.entries.values():
            e.delete(0, tk.END)

    def gravar(self):
            #Metodo GRAVAR desenvolvido por Hendel em 24/12/2026 para substituir botões Adicionar/Alterar
            # CORRECAO: testa o CONTEUDO do campo Id, nao a existencia dele
            c = self.get_customer()
            if not validar_cpf(c.cpf):
                messagebox.showerror("Erro", "CPF invalido!"); return
            if not validar_email(c.email):
                messagebox.showerror("Erro", "E-mail invalido!"); return
            id_texto = self.entries["id"].get().strip()
            if id_texto:
                c.id = int(id_texto)
                self.dao.atualizar(c)
                messagebox.showinfo("OK", "Cliente atualizado!")
            else:
                self.dao.adicionar(c)
                messagebox.showinfo("OK", f"Cliente adicionado! ID: {c.id}")
            self.limpar_campos()
            self.carregar_lista()

    def adicionar(self):
        c = self.get_customer()
        if not validar_cpf(c.cpf):
            messagebox.showerror("Erro", "CPF inválido!"); return
        if not validar_email(c.email):
            messagebox.showerror("Erro", "E-mail inválido!"); return
        self.dao.adicionar(c)
        messagebox.showinfo("OK", f"Cliente adicionado! ID: {c.id}")
        self.limpar_campos()
        self.carregar_lista()

    def editar(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecione um cliente na tabela!"); return
        c = self.get_customer()
        c.id = self.tree.item(sel[0])["values"][0]
        self.dao.atualizar(c)
        messagebox.showinfo("OK", "Cliente atualizado!")
        self.carregar_lista()

    def excluir(self):
        sel = self.tree.selection()
        if not sel:
            messagebox.showwarning("Aviso", "Selecione um cliente na tabela!"); return
        id_cliente = self.tree.item(sel[0])["values"][0]
        if messagebox.askyesno("Excluir", "Deseja excluir este cliente?"):
            self.dao.excluir(id_cliente)
            messagebox.showinfo("OK", "Cliente excluído!")
            self.limpar_campos()
            self.carregar_lista()

    def carregar_lista(self):
        for i in self.tree.get_children(): self.tree.delete(i)
        for row in self.dao.listar():
            self.tree.insert("", "end", values=(row["id"], row["nome"], row["cpf"], row["celular"], row["email"]))

    def carregar_selecionado(self, event):
        sel = self.tree.selection()
        if not sel: return
        id_cliente = self.tree.item(sel[0])["values"][0]
        
        #Limpa e Preenche Campo id - Atualizado por Hendel em 24/12/2026
        self.entries["id"].delete(0, tk.END)
        self.entries["id"].insert(0, id_cliente or "")
        
        dados = self.dao.buscar_por_id(id_cliente)
        if not dados: return
        # Preenche todos os campos com os dados completos do banco
        mapa = {
            "Nome": "nome", "CPF": "cpf", "CEP": "cep",
            "Logradouro": "logradouro", "Numero": "numero",
            "Complemento": "complemento", "Bairro": "bairro",
            "Cidade": "cidade", "UF": "uf",
            "Telefone Fixo": "telefone_fixo", "Celular": "celular",
            "Email": "email"
        }
        for campo_tela, campo_banco in mapa.items():
            self.entries[campo_tela].delete(0, tk.END)
            self.entries[campo_tela].insert(0, dados[campo_banco] or "")
