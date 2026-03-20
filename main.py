import clases

def inicio():
    print("--- REGISTRO DE INVENTARIO (10 COSAS) ---")

    m1 = clases.Libro(1, "Algebra Superior Aplicada", 850.0, "Fisicos", "Víctor" )
    m2 = clases.Libro(2, "Algebra Lineal Moderna", 945.0, "Fisicos", "Víctor jr ")
    m3 = clases.Libro(3, "Libro de Programacion Basica", 520.0, "Fisicos", "Victoria")
    m4 = clases.MatDigital(4, "Guia Prog Avanzada Java", 470.0, "PDFs", "link/java")
    m5 = clases.Libro(5, "Fisica para Ingenieros", 1350.0, "Fisicos", "Vittorio")
    m6 = clases.MatDigital(6, "Matematicas Discretas", 399.0, "PDFs", "link/mates")
    m7 = clases.Libro(7, "Calculo Diferencial e Integral", 1210.0, "Fisicos", "Victorino Pérez ")
    m8 = clases.Libro(8, "Circuitos Electricos", 1199.0, "Fisicos", "V. Tor")
    m9 = clases.Libro(9, "Fundamentos de Matematicas", 765.0, "Fisicos", "Víctor Manuel")
    m10= clases.Material(10, "Paquete Copias (Promo)", 150.0, "Promos")

    print(m1.mostrar_detalle())
    print(m2.mostrar_detalle())
    print(m3.mostrar_detalle())
    print(m4.mostrar_detalle())
    print(m5.mostrar_detalle())
    print(m6.mostrar_detalle())
    print(m7.mostrar_detalle())
    print(m8.mostrar_detalle())
    print(m9.mostrar_detalle())
    print(m10.mostrar_detalle())

    print("\n-- VALIDACION DE DATOS LISTA---")

    print("\n>>> INICIANDO PROCESO DE PRESTAMO...")
    print("Usuario:   Victor_BUAP (Puntos: 67)")
    print("Lugar: Biblioteca Central Buap |  Piso 3")

    sel = input("Elige los IDs(m) del material (separados por coma): ")
    print("\n[SISTEMA]: Checando si hay ese producto...")
    
    if "2" in sel:
        print("[ERRO]: El materlal 2 ya esta apartado por la Reserva #23.")
        print("[SISTEMA]: Por favor, escoje materiales que si tengamos.\n")
        sel2 = input("Elige tus IDs(m) de material: ")
        print(f"[OK]: Materiales {sel2} bloqueados con exito.")
    else:
        sel2 = sel
        print(f"[OK]: Materiales {sel2} bloqueados con exito.")

    numeros = sel2.split(",")
    total   = 0.0

    for num in numeros:
        n = int(num)
        if n == 1:
            total = total + m1.costo
        if n == 2:
            total = total + m2.costo
        if n == 3:
            total = total + m3.costo
        if n == 4:
            total = total + m4.costo
        if n == 5:
            total = total + m5.costo
        if n == 6:
            total = total + m6.costo
        if n == 7:
            total = total + m7.costo
        if n == 8:
            total = total + m8.costo
        if n == 9:
            total = total + m9.costo
        if n == 10:
            total = total + m10.costo

    print("Monto normal: $" + str(total))

    print("\n>>Se APLICANDO GESTION COMERCIAL:}...")
    cod = input("¿Tienes un codigo de para promocion? : ")

    print(f"Codigo: {cod}")

    descuento = 0.0
    if cod == "PROMO_LoboVictorBuap":
        print("[SISTEMA]: Validando codigo... ¡Quedo! (Descuento del 24% aplicado).\n")
        descuento = total * 0.20
    else:
        print("[SISTEMA]: ¡hijole! Codigo incorrecto. No tienes descuento extra.\n")

    total_final = total - descuento

    print("Resumen de Prestamo #24:")
    print("----------------------------------------")
    print("Usuario: Victor_BUAP")
    print("Accion: Renta de cosas (20:30 hrs)")
    print(f"IDs: [{sel2}]")
    print("Total Final: $" + str(total_final) + " (Te ahorraste $" + str(descuento) + ")")
    print("-------------------------------------")
    print("Estado: PAGADO. En un momento bibliovic le entregara Ticket.")

if __name__ == "__main__":
    inicio()