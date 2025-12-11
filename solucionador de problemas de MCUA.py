# -*- coding: utf-8 -*-
"""
Created on Thu Dec 11 10:08:04 2025

@author: Cris
"""

import math

def moviment_circular(radi, acceleracio_angular, t_consulta):
    # Dades inicials
    w_inicial = 0        # (rad/s)
    angle_inicial = 0    # (rad)

    resultats = {}

    # 1) Temps per fer una volta completa
    # angle = 2π = 1/2 * alpha * t^2
    temps_volta = math.sqrt((4 * math.pi) / acceleracio_angular)
    resultats["temps_volta"] = temps_volta

    # 2) Longitud de l’arc a la meitat del temps
    temps_meitat = temps_volta / 2
    angle_meitat = 0.5 * acceleracio_angular * temps_meitat**2
    arc_meitat = radi * angle_meitat
    resultats["arc_meitat"] = arc_meitat

    # 3) Velocitat angular a l'instant t_consulta
    velocitat_angular = w_inicial + acceleracio_angular * t_consulta
    resultats["velocitat_angular"] = velocitat_angular

    # 4) Acceleració normal a l'instant t_consulta
    aceleracio_normal = (velocitat_angular**2) * radi
    resultats["acceleracio_normal"] = aceleracio_normal

    # 5) Acceleració tangencial (constant)
    acceleracio_tangencial = acceleracio_angular * radi
    resultats["acceleracio_tangencial"] = acceleracio_tangencial

    # 6) Acceleració total
    acceleracio_total = math.sqrt(acceleracio_tangencial**2 + aceleracio_normal**2)
    resultats["acceleracio_total"] = acceleracio_total

    # 7) Angle entre l’acceleració total i la tangencial
    angle = math.degrees(math.acos(acceleracio_tangencial / acceleracio_total))
    resultats["angle_graus"] = angle

    return resultats


###############################################################
# PROGRAMA PRINCIPAL

def main():
    print("\n=== MOVIMENT CIRCULAR ACCELERAT ===\n")

    # Entrada de dades
    radi = float(input("Introdueix el radi (m): "))
    acceleracio_angular = float(input("Introdueix l'acceleració angular (rad/s²): "))
    t = float(input("Introdueix el temps de consulta t (s): "))

    # Càlcul
    resultats = moviment_circular(radi, acceleracio_angular, t)

    # Sortida
    print("\n=== RESULTATS ===\n")
    print(f"Temps d'una volta completa: {resultats['temps_volta']:.3f} s")
    print(f"Longitud de l'arc a la meitat del temps: {resultats['arc_meitat']:.3f} m")
    print(f"Velocitat angular a t = {t}s: {resultats['velocitat_angular']:.3f} rad/s")
    print(f"Acceleració normal a t = {t}s: {resultats['acceleracio_normal']:.3f} m/s²")
    print(f"Acceleració tangencial a t = {t}s: {resultats['acceleracio_tangencial']:.3f} m/s²")
    print(f"Acceleració total: {resultats['acceleracio_total']:.3f} m/s²")
    print(f"Angle entre l'acceleració total i la tangencial: {resultats['angle_graus']:.2f}°")

# Executar el programa
if __name__ == "__main__":
    main()