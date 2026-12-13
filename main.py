from pathlib import Path
from fuentes.remotive_source import buscar_vacantes_remotive
from logica.perfil_service import analizar_perfil
from logica.cv_service import extraer_texto_cv
from logica.cv_service import extraer_texto_cv
from logica.perfil_service import analizar_perfil


BASE_DIR = Path(__file__).resolve().parent

ruta_cv = BASE_DIR / "archivos" / "curriculum.pdf"


def iniciar_agente():

    print("\n================================")
    print("       BUSCANDO VACANTES")
    print("================================")

    vacantes = buscar_vacantes_remotive()

    print(f"\nVacantes encontradas: {len(vacantes)}")

    for vacante in vacantes[:5]:

        print("\n-------------------------------")

        print(f"Cargo: {vacante.titulo}")

        print(f"Empresa: {vacante.empresa}")

        print(f"Ubicación: {vacante.ubicacion}")

        print(f"Modalidad: {vacante.modalidad}")

        print(f"Tipo de empleo: {vacante.tipo_empleo}")

        print(f"Fuente: {vacante.fuente}")

        print(f"Enlace: {vacante.url}")


if __name__ == "__main__":

    iniciar_agente()