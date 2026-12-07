# Portafolio de operaciones técnicas, integraciones y automatización

**[jslponcev-ui](https://github.com/jslponcev-ui)** · Perú · Interés en puestos remotos de operaciones técnicas, automatización, integraciones, soporte y reportes.

Contribuciones aceptadas en [Home Assistant Core](https://github.com/home-assistant/core), con trabajo sobre confiabilidad de integraciones, estados, historial y pruebas de regresión. **No implica una relación laboral** con Home Assistant ni Nabu Casa.

[English version](README.md) · [PR fusionados verificables](https://github.com/home-assistant/core/pulls?q=is%3Apr+is%3Amerged+author%3Ajslponcev-ui)

**Selección de personal:** [Evidencia organizada por tipo de vacante](RECRUITER.md) · [Resultados reproducibles y limitaciones](EVIDENCE.md)

## Laboratorios de operaciones comerciales y soporte

[Índice reproducible](labs/README.md) · [Pruebas automáticas](.github/workflows/portfolio-labs.yml)

| Laboratorio | Proceso demostrado |
| --- | --- |
| [Automatización comercial](https://github.com/jslponcev-ui/business-automation-lab) | Validación, deduplicación y asignación; ejemplo de n8n |
| [Inteligencia comercial](https://github.com/jslponcev-ui/sales-intelligence) | Consolidación CSV, rentabilidad y ejemplo de Power Query |
| [Implementación CRM](https://github.com/jslponcev-ui/crm-implementation-lab) | Asignación de contactos y etapas comerciales |
| [Soporte técnico](https://github.com/jslponcev-ui/technical-support-lab) | Diagnóstico HTTP y práctica local de WordPress |

Son laboratorios de práctica con datos sintéticos y asistencia de IA, no implementaciones para clientes. n8n, Chromium y WordPress/Elementor gratuito cuentan con evidencia en CI; HubSpot sigue simulado y Power Query no se ha validado en Excel. [Evidencias y preparación para entrevistas](EVIDENCE.md).

## Once pull requests fusionados

| Área | Contribución aceptada | Habilidad técnica |
| --- | --- | --- |
| Recarga de automatizaciones | [#189625](https://github.com/home-assistant/core/pull/189625): Evitar que una automatización cancele su propia recarga | Ciclo de vida y cancelación |
| OVO Energy | [#185557](https://github.com/home-assistant/core/pull/185557): Evitar refrescos redundantes al descubrir sensores | Fiabilidad de integraciones |
| Proxy de reproducción Reolink | [#186166](https://github.com/home-assistant/core/pull/186166): Conservación de respuestas HTTP 503 | Reenvío de `Retry-After` cuando está presente y pruebas de recuperación |
| Filtro de estados en plantillas | [#188228](https://github.com/home-assistant/core/pull/188228): Evaluación de `states` al renderizar | Evita valores desactualizados y conserva el seguimiento de dependencias |
| Recorder / Statistics | [#188407 — Corrección de muestras históricas más antiguas](https://github.com/home-assistant/core/pull/188407) | Consultas SQL, orden, caché y regresiones |
| Pruebas de Template | [#188224 — Casos de prueba explícitos para tracker](https://github.com/home-assistant/core/pull/188224) | Legibilidad y parametrización |
| Template tracker | [#188036 — Corrección de zona en vistas previas](https://github.com/home-assistant/core/pull/188036) | Consistencia de estado y pruebas |
| Template entities | [#187978 — Manejo de errores de validación](https://github.com/home-assistant/core/pull/187978) | Tolerancia a fallos |
| OVO Energy | [#185519 — Datos diarios ausentes](https://github.com/home-assistant/core/pull/185519) | Datos incompletos y descubrimiento de sensores |
| OwnTone | [#184276 — Actualización tras una cola vacía](https://github.com/home-assistant/core/pull/184276) | Recuperación ante respuestas externas vacías |
| Wallbox | [#178492 — Fecha con zona horaria en validez de token](https://github.com/home-assistant/core/pull/178492) | Corrección temporal y autenticación |

Los cambios tienen alcances diferentes. Algunos corrigen comportamiento en ejecución y el #188224 mejora la claridad de las pruebas.

## Caso destacado: OVO Energy

**Problema:** datos diarios ausentes podían provocar fallos de lectura; si la información faltaba al iniciar, los sensores podían no crearse.

**Solución:** protección de accesos a entradas ausentes, preservación de valores cero y descubrimiento de entidades durante actualizaciones posteriores.

**Evidencia:** [PR fusionado #185519](https://github.com/home-assistant/core/pull/185519), [aprobación del mantenedor](https://github.com/home-assistant/core/pull/185519#pullrequestreview-5473411354), [CI correcto](https://github.com/home-assistant/core/actions/runs/37962899805) y **17 pruebas de integración aprobadas** en la implementación documentada.

[Estudio técnico](contributions/home-assistant/ovo-energy.md).

## Competencias observables

Python; integraciones asíncronas; manejo de errores y datos incompletos; consistencia de estados; consultas de historial; pruebas de regresión; Git, CI y revisión pública de código.

## Política de evidencia

Los once PR están fusionados en el repositorio oficial y pueden verificarse con los enlaces. Las cifras de pruebas o CI solo se atribuyen a las implementaciones documentadas. Este portafolio no inventa experiencia laboral ni métricas de impacto.

Se utilizaron herramientas de IA durante el desarrollo. La evidencia es el código, las pruebas y la revisión pública. Quien presente este trabajo en una entrevista debe poder explicar las decisiones técnicas y su validación.

**Contacto:** [perfil de GitHub](https://github.com/jslponcev-ui).
