# Etapa 2 — Requisitos (el contrato)

Estado: **APROBADO**

| ID | Requisito | Prueba que lo verifica |
|----|-----------|------------------------|
| R1 | Existe un endpoint `POST /login` que recibe JSON con los campos `user` y `pass`. | test_login_valid |
| R2 | Con credenciales válidas responde **200** y `{"authenticated": true}`. | test_login_valid |
| R3 | Con contraseña incorrecta responde **401** y `{"error": "invalid credentials"}`. | test_wrong_password |
| R4 | Con usuario inexistente responde **401** con exactamente el mismo cuerpo que R3. | test_unknown_user |
| R5 | Si falta `user` o `pass`, o están vacíos, responde **422** con un mensaje de error. | test_missing_user, test_missing_pass, test_empty_fields |
| R6 | Las contraseñas se almacenan como hash con sal y se comparan en tiempo constante. | test_password_not_plaintext |
| R7 | Un método distinto de POST sobre `/login` responde **405**. | test_get_not_allowed |

## Fuera de alcance
Tokens/sesiones, registro de usuarios, límite de intentos, persistencia en base de datos.
