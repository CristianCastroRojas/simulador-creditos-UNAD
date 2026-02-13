# ----------------------------
# IMPORTACIONES
# ----------------------------
from datetime import datetime

# ----------------------------
# CONSTANTES DE CONFIGURACION
# ----------------------------

# Nombre del estudiante
NOMBRE_ESTUDIANTE = "Cristian Andres Castro Rojas"
# Nombre de la universidad
NOMBRE_UNIVERSIDAD = "Universidad Nacional Abierta y a Distancia"
# Nombre del curso
NOMBRE_CURSO = "Estructura de Datos - 301305A_2201"
# Contraseña por defecto
CONTRASEÑA = "2046"
# Valor del credito
VALOR_CREDITO = 159000

# ----------------------------
# CONSTANTES DE TIEMPO DEL SISTEMA
# ----------------------------

# Fecha actual del sistema
FECHA_ACTUAL = datetime.now().strftime("%Y-%m-%d")
# Hora actual del sistema
HORA_ACTUAL = datetime.now().strftime("%H:%M:%S")


# ----------------------------
# CONSTANTES DE UTILIDAD
# ----------------------------

# Constante para uso de separador
SEPARADOR = "=" * 70

# ----------------------------
# CONSTANTES DE REGLAS DE NEGOCIO
# ----------------------------

# Descuentos por estrato
DESCUENTO_ESTRATO = {1: 0.15, 2: 0.15, 3: 0.10, 4: 0.10, 5: 0.05, 6: 0.05}
# Descuento por certificado electoral
DESCUENTO_CERTIFICADO_ELECTORAL = 0.10
# Lista de generos
GENEROS = ["Masculino", "Femenino"]
# Lista de certificados electorales
CERTIFICADOS_ELECTORALES = ["Si", "No"]


# ----------------------------
# FUNCIONES
# ----------------------------


# Funcion de utilidad para mensaje de error
def mensaje_error(mensaje):
    """Muestra un mensaje de error al usuario."""
    print(f"\n>>> {mensaje}\n")


# Funcion para mostrar el mensaje inicial al usuario
def mensaje_inicial():
    """Muestra el encabezado institucional y datos del desarrollador."""
    print(f"\n{SEPARADOR}")
    print(f"Estudiante: {NOMBRE_ESTUDIANTE}")
    print(f"\nSimulador de Matricula - {NOMBRE_UNIVERSIDAD}")
    print(f"\nCurso: {NOMBRE_CURSO}")
    print(f"{SEPARADOR}\n")


# Funcion para validar la contraseña
def validar_contrasena():
    """Solicita y valida la contraseña del usuario."""
    while True:
        # solicitud de la contraseña al usuario
        ingreso = input("\nIngresa la contraseña para continuar: ")
        # validación de la contraseña
        if ingreso == str(CONTRASEÑA):
            print("\n>>> Contraseña correcta")  # Mensaje de confirmación
            return True
        else:
            # Mensaje de error
            mensaje_error("Contraseña incorrecta. Inténtalo de nuevo.")


# Funcion para solicitud de datos
def solicitud_datos():
    """Solicita y valida los datos del estudiante."""
    print(f"\n{SEPARADOR}")
    print(f"{'SOLICITUD DE INFORMACIÓN ACADÉMICA':^70}")
    print(f"{SEPARADOR}\n")

    # Validación de Identificación: Debe ser numérica y longitud 10
    while True:
        identificacion = input("Ingresa el numero de identificacion del estudiante: ")
        if not identificacion.isdigit():
            mensaje_error("La identificación solo debe contener caracteres numéricos.")
        elif len(identificacion) != 10:
            mensaje_error("El numero de identificacion debe tener 10 digitos.")
        else:
            break

    # Validación de Nombre: Asegura que sea texto sin números
    while True:
        nombre = input("Ingresa el nombre completo del estudiante: ").strip()
        # Reemplaza espacios antes de validar letras
        if not nombre.replace(" ", "").isalpha():
            mensaje_error("El nombre solo puede contener letras.")
        elif nombre == "":
            mensaje_error("El campo de nombre no puede estar vacío.")
        else:
            break

    # Validación de Créditos: Rango de 1 a 21
    while True:
        try:
            creditos = int(
                input("Ingresa la cantidad de creditos a matricular (1-21): ")
            )
            if creditos < 1 or creditos > 21:
                mensaje_error("Cantidad de créditos fuera de rango (Permitido: 1-21).")
            else:
                break
        except ValueError:
            mensaje_error("Entrada no válida. Ingrese un número entero.")

    # Validación de Estrato: Uso de la tabla DESCUENTO_ESTRATO para validar rango
    while True:
        try:
            estrato = int(input("Ingresa el estrato del estudiante (1-6): "))
            if estrato in DESCUENTO_ESTRATO:
                break
            mensaje_error("Estrato no válido. Ingrese un valor entre 1 y 6.")
        except ValueError:
            mensaje_error("Entrada no válida. Ingrese un número entero.")

    # Validación de Género y Certificado con normalización de caracteres
    while True:
        genero = input(
            "Ingresa el genero del estudiante: (Masculino/Femenino): "
        ).capitalize()
        if genero in GENEROS:
            break
        else:
            mensaje_error("El genero debe ser Masculino o Femenino")

    while True:
        certificado_electoral = input(
            "El estudiante cuenta con certificado electoral? (Si/No): "
        ).capitalize()
        if certificado_electoral in CERTIFICADOS_ELECTORALES:
            break
        else:
            mensaje_error("El certificado electoral debe ser Si o No")

    # Retorno de los datos del estudiante
    return {
        "identificacion": identificacion,
        "nombre": nombre,
        "creditos": creditos,
        "estrato": estrato,
        "genero": genero,
        "certificado_electoral": certificado_electoral,
    }


# Funcion para calcular la matricula
def calcular_matricula(datos):

    # Calcular el valor base de la matricula
    valor_base = datos["creditos"] * VALOR_CREDITO

    # Obtener porcentaje correcto del diccionario
    descuento_estrato = DESCUENTO_ESTRATO[datos["estrato"]]

    # Descuento por certificado
    descuento_certificado = (
        DESCUENTO_CERTIFICADO_ELECTORAL
        if datos["certificado_electoral"] == CERTIFICADOS_ELECTORALES[0]
        else 0
    )

    # Sumar porcentajes
    descuento_total = descuento_estrato + descuento_certificado

    # Calcular valor descuento en dinero
    valor_descuento = valor_base * descuento_total

    # Valor final
    valor_final = valor_base - valor_descuento

    # Retorno de los valores
    return (
        valor_final,
        valor_descuento,
        valor_base,
        descuento_estrato,
        descuento_certificado,
    )


# Funcion para mostrar los resultados
def mostrar_resultados(
    datos,
    valor_base,
    descuento_estrato,
    descuento_certificado,
    valor_descuento,
    valor_final,
):
    # Mostrar los resultados
    print(f"\n{SEPARADOR}")
    print(f"{'RESULTADOS DE LA MATRICULA':^70}")
    print(f"Fecha: {FECHA_ACTUAL} | Hora: {HORA_ACTUAL}")
    print(f"{SEPARADOR}")

    print(f"\n--- DATOS DEL ESTUDIANTE ---")
    print(f"ID: {datos['identificacion']}")
    print(f"Nombre: {datos['nombre']}")
    print(f"Créditos: {datos['creditos']} | Estrato: {datos['estrato']}")
    print(f"Género: {datos['genero']} | Certificado: {datos['certificado_electoral']}")

    print(f"\n--- VALORES DE LA MATRICULA ---")
    print(f"Valor Base:           ${valor_base:,.0f}")
    print(f"Descuento Estrato:    {descuento_estrato * 100:.0f}%")
    print(f"Descuento Electoral:  {descuento_certificado * 100:.0f}%")
    print(f"Valor Descuento:      ${valor_descuento:,.0f}")
    print(f"{'-'*30}")
    print(f"VALOR FINAL A PAGAR:  ${valor_final:,.0f}")
    print(f"{SEPARADOR}\n")


# Funcion principal
def main():
    # Mensaje inicial
    mensaje_inicial()
    # Validar contrasena
    if validar_contrasena():
        # Solicitud de datos
        datos = solicitud_datos()
        # Calcular matricula
        (
            valor_final,
            valor_descuento,
            valor_base,
            descuento_estrato,
            descuento_certificado,
        ) = calcular_matricula(datos)
        # Mostrar resultados
        mostrar_resultados(
            datos,
            valor_base,
            descuento_estrato,
            descuento_certificado,
            valor_descuento,
            valor_final,
        )


# Ejecutar la funcion principal
if __name__ == "__main__":
    main()
