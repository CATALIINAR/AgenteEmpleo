import pymupdf

def extraer_texto_cv(ruta):

    try:

        documento = pymupdf.open(ruta)

        texto = ""

        for pagina in documento:

            texto += pagina.get_text()

        documento.close()

        if not texto.strip():

            return None

        return texto

    except Exception as error:

        print(f"Error al leer el CV: {error}")

        return None