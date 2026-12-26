#Code by MetaPython
#Projeto: DbProjOne - Cadastro de Clientes
#Equipe: DEV
#Tela enriquecida no padrao visual da equipe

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
        self.root.geometry("1028x605")
        self.root.configure(bg="#F0F0F0")

        # (rotulo, largura do campo) - larguras como na tela paddrão
        campos = [("Id", 18), ("Nome", 62), ("CPF", 28), ("CEP", 18),
                  ("Logradouro", 62), ("Numero", 18), ("Complemento", 62),
                  ("Bairro", 48), ("Cidade", 48), ("UF", 10),
                  ("Telefone Fixo", 28), ("Celular", 28), ("Email", 62)]
        rotulos = {"Id": "ID", "Numero": "Número", "Email": "E-mail"}
        self.entries = {}
        for i, (campo, largura) in enumerate(campos):
            tk.Label(root, text=rotulos.get(campo, campo), fg="#C00000",
                     bg="#F0F0F0", font=("Segoe UI", 10)).grid(
                     row=i, column=0, sticky="e", padx=(10, 6), pady=3)
            if campo == "CEP":
                # Campo e botao juntos, sem o mouse viajar ate a coluna 2
                frame_cep = tk.Frame(root, bg="#F0F0F0")
                frame_cep.grid(row=i, column=1, sticky="w", pady=3)
                e = tk.Entry(frame_cep, width=largura, font=("Segoe UI", 10),
                             relief="solid", bd=1)
                e.pack(side="left")
                tk.Button(frame_cep, text="Buscar CEP", fg="#0000C0", underline=0,
                          font=("Segoe UI", 9), command=self.buscar_cep).pack(
                          side="left", padx=6)
            else:
                e = tk.Entry(root, width=largura, font=("Segoe UI", 10),
                             relief="solid", bd=1)
                e.grid(row=i, column=1, sticky="w", pady=3)
            self.entries[campo] = e

        # Id bloqueado: usuario nao digita nem altera 
        self.entries["Id"].configure(state="readonly", readonlybackground="#E8E8E8")

        # Botoes de acao, cores de texto
        frame_botoes = tk.Frame(root, bg="#F0F0F0")
        frame_botoes.grid(row=13, column=0, columnspan=3, sticky="ew", pady=14)
        botoes = [("Gravar", "#009000", self.gravar, 0),
                  ("Excluir", "#C00000", self.excluir, 0),
                  ("Limpar", "#0000C0", self.limpar_campos, 0)]
        for texto, cor, comando, letra in botoes:
            tk.Button(frame_botoes, text=texto, fg=cor, width=14, underline=letra,
                      font=("Segoe UI", 10), bg="#DCE6F1",
                      command=comando).pack(side="left", padx=18)
        tk.Button(frame_botoes, text="Fechar", fg="#0000C0", width=14, underline=0,
                  font=("Segoe UI", 10), bg="#DCE6F1",
                  command=self.root.destroy).pack(side="right", padx=18)

        # Grade de clientes
        colunas = ("id", "nome", "cpf", "celular", "email")
        self.tree = ttk.Treeview(root, columns=colunas, show="headings", height=6)
        larguras = {"id": 50, "nome": 300, "cpf": 180, "celular": 180, "email": 300}
        for col in colunas:
            self.tree.heading(col, text=col)
            self.tree.column(col, width=larguras[col])
        estilo = ttk.Style()
        estilo.configure("Treeview", font=("Segoe UI", 10), rowheight=22)
        estilo.configure("Treeview.Heading", font=("Segoe UI", 10))
        estilo.map("Treeview", background=[("selected", "black")],
                   foreground=[("selected", "white")])
        self.tree.grid(row=14, column=0, columnspan=3, sticky="nsew", padx=8, pady=6)
        self.tree.bind("<<TreeviewSelect>>", self.carregar_selecionado)
        self.carregar_lista()
        self.entries["Nome"].focus_set()
        # Atalhos estilo VB (&G, &E, &L, &F, &B)
        root.bind("<Alt-g>", lambda e: self.gravar())
        root.bind("<Alt-e>", lambda e: self.excluir())
        root.bind("<Alt-l>", lambda e: self.limpar_campos())
        root.bind("<Alt-f>", lambda e: self.root.destroy())
        root.bind("<Alt-b>", lambda e: self.buscar_cep())
        
        #Comando para determinar tamanho da tela (geometry)
        #self.root.update_idletasks()
        #messagebox.showinfo("Tamanho pedido",
        #    f"{self.root.winfo_reqwidth()} x {self.root.winfo_reqheight()}")
    
    def buscar_cep(self):
        dados = buscar_cep(self.entries["CEP"].get())
        if dados:
            for campo, chave in [("Logradouro", "logradouro"), ("Bairro", "bairro"),
                                 ("Cidade", "localidade"), ("UF", "uf")]:
                self.entries[campo].delete(0, tk.END)
                self.entries[campo].insert(0, dados[chave])
        else:
            messagebox.showerror("CEP", "CEP inválido ou não encontrado!")

    def get_customer(self):
        e = self.entries
        return Customer(nome=e["Nome"].get(), cpf=e["CPF"].get(), cep=e["CEP"].get(),
            logradouro=e["Logradouro"].get(), numero=e["Numero"].get(),
            complemento=e["Complemento"].get(), bairro=e["Bairro"].get(),
            cidade=e["Cidade"].get(), uf=e["UF"].get(),
            telefone_fixo=e["Telefone Fixo"].get(), celular=e["Celular"].get(),
            email=e["Email"].get())

    def limpar_campos(self):
        for campo, e in self.entries.items():
            if campo == "Id":
                e.configure(state="normal")
                e.delete(0, tk.END)
                e.configure(state="readonly")
            else:
                e.delete(0, tk.END)
        self.entries["Nome"].focus_set()
        
        # Comando para definir tamanho da tela (geometry)
        #self.root.update_idletasks()
        #messagebox.showinfo("Tamanho pedido",
        #    f"{self.root.winfo_reqwidth()} x {self.root.winfo_reqheight()}")        

    def gravar(self):
        c = self.get_customer()
        if not validar_cpf(c.cpf):
            messagebox.showerror("Erro", "CPF inválido!"); return
        if not validar_email(c.email):
            messagebox.showerror("Erro", "E-mail inválido!"); return
        id_texto = self.entries["Id"].get().strip()
        if id_texto:
            c.id = int(id_texto)
            self.dao.atualizar(c)
            messagebox.showinfo("OK", "Cliente atualizado!")
        else:
            self.dao.adicionar(c)
            messagebox.showinfo("OK", f"Cliente adicionado! ID: {c.id}")
        self.limpar_campos()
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
        for i in self.tree.get_children():
            self.tree.delete(i)
        for row in self.dao.listar():
            self.tree.insert("", "end", values=(row["id"], row["nome"], row["cpf"],
                                                 row["celular"], row["email"]))

    def carregar_selecionado(self, event):
        sel = self.tree.selection()
        if not sel:
            return
        id_cliente = self.tree.item(sel[0])["values"][0]
        dados = self.dao.buscar_por_id(id_cliente)
        if not dados:
            return
        mapa = {"Id": "id", "Nome": "nome", "CPF": "cpf", "CEP": "cep",
                "Logradouro": "logradouro", "Numero": "numero",
                "Complemento": "complemento", "Bairro": "bairro",
                "Cidade": "cidade", "UF": "uf",
                "Telefone Fixo": "telefone_fixo", "Celular": "celular",
                "Email": "email"}
        for campo_tela, campo_banco in mapa.items():
            e = self.entries[campo_tela]
            if campo_tela == "Id":
                e.configure(state="normal")
            e.delete(0, tk.END)
            e.insert(0, dados[campo_banco] or "")
            if campo_tela == "Id":
                e.configure(state="readonly")
