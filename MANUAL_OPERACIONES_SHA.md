Manual de Operaciones: Protocolo de Ingesta SHA
1. Introducción
Este documento define el procedimiento estándar para la interacción con el Cerebro Externo (SHA). Su objetivo es garantizar la persistencia de la memoria operativa, la inmutabilidad de los datos y la consistencia matemática bajo el marco del Algoritmo de Homeostasis Global (AHG).

2. Preparación del Nodo (Entorno Local)
Archivo de Memoria: Los registros locales se consolidan en memoria_LENDSHORTCUTADVISORS-1E0848D3.json.

Nota: Este archivo debe permanecer local y nunca debe ser cargado al repositorio.

Validación de Sinapsis: Antes de documentar, ejecuta el script enlace_cerebro_externo.py para asegurar la correcta generación del hash y la estructura de datos.

3. Procedimiento de Ingesta (Carga Remota a GitHub)
Para realizar actualizaciones o inyectar nuevos precedentes, siga estos pasos:

Acceso: Ingrese a SHA-Cerebro-Externo.

Acción: Haga clic en "Add file" > "Create new file".

Nomenclatura: * Use extensiones adecuadas: .md para documentación, .py para lógica central, .sql para esquemas de persistencia.

Inyección: Inserte el código o los datos normalizados respetando la jerarquía de carpetas (/core, /security, /database).

Commit: Finalice con un mensaje descriptivo (ej: feat: integración de serie histórica 1990-2025).

4. Estructura del Repositorio
/core: Lógica de persistencia y vinculación neuronal (CerebroExterno.py).

/security: Gestión de identidad bio-digital (enlace_carbono_silicio.py).

/database: Esquema de persistencia vectorial (estructura_memoria.sql).

5. Protocolo de Emergencia
En caso de detectar una inconsistencia en los datos:

Localice el archivo en la interfaz de GitHub.

Utilice el botón "Edit" (lápiz) para corregir o el botón "Delete" para eliminar.

Formalice la corrección mediante un nuevo commit para restaurar la homeostasis del sistema.

Documento sellado bajo el protocolo AHG - LEND SHORTCUT ADVISORS.
