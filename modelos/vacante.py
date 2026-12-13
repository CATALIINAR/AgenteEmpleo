from dataclasses import dataclass


@dataclass
class Vacante:

    id: str

    titulo: str

    empresa: str

    ubicacion: str

    modalidad: str

    tipo_empleo: str

    descripcion: str

    url: str

    fuente: str

    fecha_publicacion: str

    tecnologias: list[str]
