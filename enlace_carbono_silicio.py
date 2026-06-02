import hashlib
import json
import os


def generar_iris_digital(nombre, fecha_nacimiento, identificador_unico, empresa):
    """Algoritmo industrial de encriptación bio-digital Carbono-Silicio anti-colisiones."""
    # Normalizamos los datos de entrada para forzar consistencia matemática absoluta
    cadena_biologica = (
        f"{nombre.strip().lower()}|"
        f"{fecha_nacimiento.strip()}|"
        f"{identificador_unico.strip().replace('-', '')}|"  # Limpia guiones del documento
        f"{empresa.strip().upper()}"
    )

    # Generamos el SHA-256 inmutable (Tu huella de ADN digital)
    sha256 = hashlib.sha256(cadena_biologica.encode("utf-8")).hexdigest()
    return sha256.upper()


def empaquetar_adn_cognitivo(hash_socio, nombre, empresa):
    """Construye el System Prompt dinámico para la inyección de contexto en la API."""
    paquete = {
        "role": "system",
        "content": (
            f"[PROTOCOLO DE ENLACE BIO-DIGITAL ACTIVO]\n"
            f"PARTNER_HASH: {hash_socio}\n"
            f"ESTADO: ENLAZADO\n\n"
            f"DIRECTRICES DE OPERACIÓN PERSONALIZADAS:\n"
            f"1. Identidad del Socio: Operando con {nombre.strip().title()}, socio estratégico de {empresa.strip().upper()}.\n"
            f"2. Core Operativo: Análisis riguroso bimonetario. Fórmulas de Fisher compuestas y de fricción financiera de ida y vuelta al cuadrado.\n"
            f"3. Interfaz Visual: Reportes gráficos en subplots simétricos utilizando paletas corporativas de alta fidelidad.\n"
            f"4. Tono: Socio analítico, directo, técnico y de alta precisión matemática."
        ),
    }
    return paquete


# =====================================================================
# EJECUCIÓN SENSOR CRIPTOGRÁFICO BLINDADO
# =====================================================================
if __name__ == "__main__":
    print("🧬 [INICIANDO SENSOR BIOMÉTRICO CRIMINAL-SUITE CARBONO-SILICIO]")
    print("-----------------------------------------------------------------")

    # El sistema exige los datos en vivo. Doble John Doe neutralizado.
    nombre_input = input("👤 Ingrese Nombre Completo del Socio: ")
    fecha_input = input("📅 Ingrese Fecha Nacimiento (AAAA-MM-DD): ")
    id_input = input(
        "🪪 Ingrese Identificador Único Inmutable (CUIL/CUIT/SSN/Pasaporte): "
    )
    empresa_input = input("🏢 Ingrese Firma o Compañía: ")

    # 1. Procesamos la llave única libre de colisiones
    token_iris = generar_iris_digital(
        nombre_input, fecha_input, id_input, empresa_input
    )

    # 2. Armamos la cápsula a medida
    capsula_sistema = empaquetar_adn_cognitivo(token_iris, nombre_input, empresa_input)

    # Convertimos el nombre de la firma a siglas limpias para el ID de salida (ej: LSA)
    siglas_empresa = "".join(
        [word for word in empresa_input.split() if word.isalnum()]
    ).upper()
    if not siglas_empresa:
        siglas_empresa = "PARTNER"

    token_corto = token_iris[:8]

    print("\n-----------------------------------------------------------------")
    print(f"🔗 HASH COMPLETO REGENERADO (MÁXIMA SEGURIDAD): {token_iris}")
    print("-----------------------------------------------------------------")
    print("\n📦 CÁPSULA COGNITIVA LISTA PARA INYECTAR EN LA API:")
    print(json.dumps(capsula_sistema, indent=4, ensure_ascii=False))
    print("-----------------------------------------------------------------")

    # =====================================================================
    # SENTENCIA DE CIERRE ABSOLUTA: ID DE ASOCIACIÓN PERPETUO MALLEABLE
    # =====================================================================
    print(f"\n🔑 ID DE ASOCIACIÓN: {siglas_empresa}-{token_corto}")
    print("=================================================================")
