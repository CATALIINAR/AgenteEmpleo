from pydantic import BaseModel

 
class PerfilProfesional(BaseModel):

    cargos_objetivo: list[str] = []

    ubicaciones: list[str] = []

    modalidades: list[str] = []

    nivel: list[str] = []

    lenguajes: list[str] = []

    frameworks: list[str] = []

    bases_datos: list[str] = []

    conceptos: list[str] = []

    herramientas: list[str] = []

    proyectos: list[str] = []

    formacion: list[str] = []
