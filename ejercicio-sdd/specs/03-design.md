# Etapa 3 — Diseño y lista de tareas

Estado: **APROBADO**

## Decisiones
- **FastAPI** + Pydantic: valida campos faltantes y devuelve 422 de forma nativa (R5).
- El campo JSON se llama `pass`, que es palabra reservada en Python: se mapea con
  `Field(alias="pass")`.
- Hash con `hashlib.scrypt` (biblioteca estándar) y `hmac.compare_digest` (R6).
- Usuarios de prueba en un diccionario en memoria, precalculados al arrancar.
- Para R3/R4 se ejecuta siempre una verificación de hash, incluso si el usuario no existe,
  y se devuelve el mismo cuerpo.

## Estructura
```
app/main.py      # endpoint /login
app/security.py  # hash y verificación
tests/test_login.py
```

## Tareas
- [ ] T1 Entorno virtual y dependencias (fastapi, httpx, pytest)
- [ ] T2 Escribir `tests/test_login.py` desde la tabla de requisitos (pruebas primero)
- [ ] T3 `app/security.py`: hash_password, verify_password
- [ ] T4 `app/main.py`: modelo de entrada y endpoint
- [ ] T5 Ejecutar pruebas hasta que R1–R7 pasen
- [ ] T6 Ejercicio de comparación: mismo pedido en modo vibe coding (carpeta `vibe/`)
