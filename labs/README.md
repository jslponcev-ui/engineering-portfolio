# Business & technical operations labs | Laboratorios

Four reproducible **practice prototypes**, using synthetic data. They are not client deployments, employment or evidence of mastery of external platforms. AI-assisted implementation; review and explain the code before presenting it. Python 3.11+; no third-party Python dependencies.

| Lab | Business problem | Run from repository root |
| --- | --- | --- |
| [Business automation](business-automation/) | Validate, deduplicate and route incoming requests | `python labs/business-automation/workflow.py` |
| [Sales intelligence](sales-intelligence/) | Consolidate retail sales and calculate gross profit | `python labs/sales-intelligence/report.py labs/sales-intelligence/sample.csv` |
| [CRM implementation](crm-implementation/) | Route leads and prevent invalid pipeline transitions | `python labs/crm-implementation/crm.py` |
| [Technical support](technical-support/) | Classify HTTP incidents and guide escalation | `python labs/technical-support/diagnose.py 503 60` |

Run the regression suite: `python labs/test_labs.py -v`.

## Español

Estos laboratorios simulan procesos comerciales y técnicos con datos ficticios. Cada carpeta incluye una guía de ejecución, criterios de aceptación y limitaciones. No se envían correos ni se conectan cuentas de clientes. Las integraciones externas se deben probar antes de atribuirse experiencia con ellas.

## Evidence standard

The commands are reproducible; no time savings or business impact are claimed. To benchmark, time a defined manual baseline and the automated process on the same fixture, including review; repeat at least three times and report both the median and failures. Do not publish client data, credentials or private source code. A passing test suite does not establish production readiness.

## Suggested next steps

Record a 60–90 second demo per lab after executing it. Add actual screenshots and measured results, and validate the optional n8n, Power Query and WordPress assets in their target environments.
