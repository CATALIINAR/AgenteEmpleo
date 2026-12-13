
import requests

from html.parser import HTMLParser

from modelos.vacante import Vacante


URL_API = "https://remotive.com/api/remote-jobs"


class LimpiadorHTML(HTMLParser):

    def __init__(self):

        super().__init__()

        self.texto = []

    def handle_data(self, data):

        self.texto.append(data)

    def obtener_texto(self):

        return " ".join(self.texto)


def limpiar_descripcion(html):

    limpiador = LimpiadorHTML()

    limpiador.feed(html or "")

    return limpiador.obtener_texto()


def buscar_vacantes_remotive():

    try:

        parametros = {
            "category": "software-dev",
            "limit": 100
        }

        respuesta = requests.get(
            URL_API,
            params=parametros,
            timeout=30
        )

        respuesta.raise_for_status()

        datos = respuesta.json()

        ofertas = datos.get("jobs", [])

        vacantes = []

        for oferta in ofertas:

            descripcion = limpiar_descripcion(
                oferta.get("description", "")
            )

            ubicacion = oferta.get(
                "candidate_required_location",
                "No especificada"
            )

            vacante = Vacante(

                id=f"remotive-{oferta.get('id')}",

                titulo=oferta.get(
                    "title",
                    "Sin título"
                ),

                empresa=oferta.get(
                    "company_name",
                    "Empresa no especificada"
                ),

                ubicacion=ubicacion,

                modalidad="Remoto",

                tipo_empleo=oferta.get(
                    "job_type",
                    "No especificado"
                ),

                descripcion=descripcion,

                url=oferta.get("url", ""),

                fuente="Remotive",

                fecha_publicacion=oferta.get(
                    "publication_date",
                    ""
                ),

                tecnologias=oferta.get(
                    "tags",
                    []
                )
            )

            vacantes.append(vacante)

        return vacantes

    except requests.exceptions.RequestException as error:

        print(f"Error consultando Remotive: {error}")

        return []

    except ValueError as error:

        print(f"Error procesando la respuesta: {error}")

        return []
