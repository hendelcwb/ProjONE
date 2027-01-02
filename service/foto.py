# service/foto.py - disciplina da foto: reduz e converte pra JPEG
import io
from PIL import Image

TAMANHO_MAXIMO = (800, 800)

def preparar_foto(caminho_ou_bytes):
    """Recebe caminho de arquivo ou bytes; devolve (bytes_jpeg, mime)."""
    if isinstance(caminho_ou_bytes, (bytes, bytearray)):
        imagem = Image.open(io.BytesIO(caminho_ou_bytes))
    else:
        imagem = Image.open(caminho_ou_bytes)
    imagem = imagem.convert("RGB")          # tira transparencia (PNG -> JPEG)
    imagem.thumbnail(TAMANHO_MAXIMO)        # reduz mantendo proporcao
    saida = io.BytesIO()
    imagem.save(saida, format="JPEG", quality=85)
    return saida.getvalue(), "image/jpeg"
