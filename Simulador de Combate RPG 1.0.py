# ============================================================
# PROYECTO: Simulador de Combate RPG 1.0
# AUTOR: GabrielG320
# ============================================================
# DESCRIPCIÓN: 
# Sistema interactivo de combate que utiliza lógica de azar para 
# las acciones y pausas temporales para mejorar la experiencia del usuario.
#
# LO QUE APRENDÍ Y DESAFÍOS:
# 1. Precisión técnica: la necesidad de dominar la sintaxis de puntos
#    (libreria.funcion) y la puntuación para evitar errores.
# 2. Confianza lógica: el reto de delegar el control del código
#    en funciones externas como .choice o .randint. 
# 3. Dominio de herramientas: el aprendizaje práctico sobre el control del tiempo 
#    y la generación de azar para crear programas dinámicos.
#
#
# TIEMPO DE DESARROLLO: Aproximadamente 2 horas de sesión técnica, ademas de 
#                       30 minutos de entender como funcionan las librerias.
# ============================================================

import random
import time

print("¡Un monstruo salvaje bloquea el camino!")
time.sleep(1)

monstruos = ["Esqueleto","Zombie","Arañas","Dragon","Orco"]
enemigo = random.choice (monstruos)

accion = input("¿Qué haces? (atacar/huir)")

while True:
    if accion == "huir":
        print("¡Has escapado por los pelos!")
        break

    elif accion == "atacar":
        print("¡Atacas con fuerza!")
        golpe = random.randint (1,50)
        time.sleep(1)
        print(f"Has hecho {golpe} de daño")
