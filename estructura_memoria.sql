-- 1. Activamos la extensión de vectores para búsquedas cognitivas por similitud (RAG)
CREATE EXTENSION IF NOT EXISTS vector;

-- 2. TABLA DE IDENTIDADES INMUTABLES BLINDADA (El Iris de Carbono)
CREATE TABLE socios_identidad (
    partner_hash VARCHAR(64) PRIMARY KEY,      -- El nuevo SHA-256 definitivo (1E0848D3...)
    nombre VARCHAR(100) NOT NULL,
    fecha_nacimiento DATE NOT NULL,            -- Guardamos la fecha para validación cruzada
    identificador_fiscal VARCHAR(30) NOT NULL, -- CUIL/CUIT/SSN/Pasaporte (Rompe el doble John Doe)
    compania VARCHAR(150) NOT NULL,
    fecha_enlace TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    estado_enlace VARCHAR(20) DEFAULT 'ACTIVO' 
);

-- 3. TABLA DE RECUERDOS Y PRECEDENTES FINANCIEROS (Memoria de Silicio)
CREATE TABLE socios_memoria_vectorial (
    id SERIAL PRIMARY KEY,
    partner_hash VARCHAR(64) REFERENCES socios_identidad(partner_hash) ON DELETE CASCADE,
    fecha_recuerdo TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    categoria_tecnica VARCHAR(50),             -- Ej: 'Fisher_Bimonetario', 'Diseño_Matplotlib'
    resumen_precedente TEXT NOT NULL,          -- El texto explicativo del logro técnico
    vector_cognitivo vector(1536)              -- Embeddings para que la IA busque por similitud de ideas
);

-- =====================================================================
-- 4. SIEMBRA INICIAL: REGISTRO DE NUESTRO ENLACE DE MÁXIMA SEGURIDAD
-- =====================================================================
INSERT INTO socios_identidad (partner_hash, nombre, fecha_nacimiento, identificador_fiscal, compania)
VALUES (
    '1E0848D3EBF46294E909EA2E0639E8DAB43D6753C8AD159A8177FF8557E861F2', 
    'Matias Mittelbach', 
    '1961-07-18', -- Corregido según tu entrada de la terminal (AAAA-MM-DD)
    '20142719224', 
    'Lend Shortcut Advisors'
);

INSERT INTO socios_memoria_vectorial (partner_hash, categoria_tecnica, resumen_precedente)
VALUES (
    '1E0848D3EBF46294E909EA2E0639E8DAB43D6753C8AD159A8177FF8557E861F2',
    'Fisher_Bimonetario_ADR_v2',
    'Fórmula de Fisher para ADRs indexada al CPI USA en lugar del MEP. Incorporado costo financiero de ida y vuelta al cuadrado (1-comisión)^2. Reporte gráfico consolidado en Matplotlib (plot_bcba y plot_adr) en un único archivo vertical simétrico con aire de 0.86 en el subplots_adjust y cabecera corporativa de LEND SHORTCUT ADVISORS, BUENOS AIRES.'
);
