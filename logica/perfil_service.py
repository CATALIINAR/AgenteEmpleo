import re

from dotenv import load_dotenv
from openai import OpenAI

from modelos.perfil_profesional import PerfilProfesional


def buscar_palabras(texto, palabras):

    texto = texto.lower()

    encontradas = []

    for palabra in palabras:

        if palabra.lower() in texto:

            encontradas.append(palabra)

    return encontradas


def analizar_perfil(texto_cv):

    texto = texto_cv.lower()

    perfil = PerfilProfesional(

        cargos_objetivo=buscar_palabras(
            texto,
            [
                "backend junior",
                "desarrolladora backend",
                "practicante",
                "ingeniería de software"
            ]
        ),

        ubicaciones=buscar_palabras(
            texto,
            [
                "bogotá",
                "colombia"
            ]
        ),

        modalidades=[
            "Remoto",
            "Presencial"
        ],

        nivel=buscar_palabras(
            texto,
            [
                "junior",
                "practicante"
            ]
        ),

        lenguajes=buscar_palabras(
            texto,
            [
                "Java",
                "Python",
                "JavaScript",
                "TypeScript",
                "C++",
                "SQL",
                "HTML5",
                "CSS3"
            ]
        ),

        frameworks=buscar_palabras(
            texto,
            [
                "Spring Boot",
                "Node.js",
                "Angular",
                "Ionic",
                "Bootstrap",
                "jQuery",
                "Flet",
                "Tkinter",
                "Matplotlib"
            ]
        ),

        bases_datos=buscar_palabras(
            texto,
            [
                "MySQL",
                "SQLite"
            ]
        ),

        conceptos=buscar_palabras(
            texto,
            [
                "APIs REST",
                "POO",
                "Programación Orientada a Objetos",
                "Arquitectura en Tres Capas",
                "CRUD",
                "Scrum"
            ]
        ),

        herramientas=buscar_palabras(
            texto,
            [
                "Git",
                "GitHub",
                "Docker",
                "Visual Studio Code"
            ]
        ),

        proyectos=buscar_palabras(
            texto,
            [
                "Biblioteca de Juegos",
                "ModuloGestion",
                "RoverCrop",
                "Agente Automatizado"
            ]
        ),

        formacion=buscar_palabras(
            texto,
            [
                "Tecnología en Desarrollo de Software",
                "Ingeniería de Software",
                "Cisco Networking Academy"
            ]
        )
    )

    return perfil
