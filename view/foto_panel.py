# view/foto_panel.py - coluna lateral: foto de perfil + informacoes adicionais
import io
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

from dao.customer_inf_dao import CustomerInfDAO
from service.foto import preparar_foto

class FotoPanel(tk.Frame):
    def __init__(self, master):
        super().__init__(master)
        self.dao_inf = CustomerInfDAO()
        self.foto_bytes = None
        self.foto_mime = None
        self._imagem_tk = None

        # Caixa de tamanho fixo em PIXELS (Frame), rotulo dentro dela.
        # Label width/height sem imagem conta em caracteres/linhas: nao usar.
        caixa = tk.Frame(self, width=260, height=260, bg="white",
                         relief="solid", bd=1)
        caixa.pack()
        caixa.pack_propagate(False)
        self.rotulo_foto = tk.Label(caixa, bg="white", text="Sem foto")
        self.rotulo_foto.pack(expand=True)

        tk.Button(self, text="Escolher Foto", fg="blue",
                  command=self.escolher_foto).pack(pady=6)
        tk.Label(self, text="Informacoes Adicionais", fg="#c00000").pack(anchor="w")
        self.texto_info = tk.Text(self, width=38, height=7, wrap="word")
        self.texto_info.pack()

    def _mostrar(self, foto_bytes):
        if not foto_bytes:
            self.rotulo_foto.config(image="", text="Sem foto")
            self._imagem_tk = None
            return
        imagem = Image.open(io.BytesIO(foto_bytes))
        imagem.thumbnail((256, 256))
        self._imagem_tk = ImageTk.PhotoImage(imagem)
        self.rotulo_foto.config(image=self._imagem_tk, text="")

    def escolher_foto(self):
        caminho = filedialog.askopenfilename(
            title="Escolher foto de perfil",
            filetypes=[("Imagens", "*.jpg *.jpeg *.png *.bmp"), ("Todos", "*.*")])
        if not caminho:
            return
        self.foto_bytes, self.foto_mime = preparar_foto(caminho)
        self._mostrar(self.foto_bytes)

    def carregar(self, id_cliente):
        self.foto_bytes = self.foto_mime = None
        info = self.dao_inf.buscar(id_cliente)
        self.texto_info.delete("1.0", tk.END)
        if info:
            self.texto_info.insert("1.0", info["adic_info"] or "")
            self._mostrar(info["foto_perfil"])
        else:
            self._mostrar(None)

    def salvar(self, id_cliente):
        texto = self.texto_info.get("1.0", tk.END).strip()
        self.dao_inf.salvar(id_cliente, self.foto_bytes, self.foto_mime, texto)
        self.foto_bytes = self.foto_mime = None

    def limpar(self):
        self.foto_bytes = self.foto_mime = None
        self.texto_info.delete("1.0", tk.END)
        self._mostrar(None)
