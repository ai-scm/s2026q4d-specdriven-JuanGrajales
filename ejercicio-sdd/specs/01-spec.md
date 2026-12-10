# Etapa 1 — Spec (prompt de comportamiento y restricciones)

> Herramienta: Claude Code (CLI) dentro de VS Code.
> Regla de esta etapa: se describe QUÉ debe hacer el sistema, no CÓMO implementarlo.

## Prompt inicial

Necesito agregar autenticación de usuarios a una API pequeña. Un cliente debe poder
enviar su usuario y contraseña y recibir una respuesta que indique si pudo
autenticarse o no. No quiero detalles de implementación todavía: primero quiero
requisitos que pueda revisar y aprobar.

## Comportamiento esperado
- El cliente envía credenciales a `/login`.
- Si son válidas, el sistema confirma la autenticación.
- Si son inválidas o están incompletas, el sistema lo rechaza con un error claro.

## Restricciones
- Python, sin base de datos real: los usuarios viven en un almacén en memoria.
- Las contraseñas no se guardan ni se comparan en texto plano.
- El mensaje de error no debe revelar si falló el usuario o la contraseña.
- Todo requisito debe poder verificarse con una prueba automatizada.
