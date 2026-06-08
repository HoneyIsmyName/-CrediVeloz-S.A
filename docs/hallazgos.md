# Matriz de Hallazgos de Auditoria - CrediVeloz S.A.

| ID  | Hallazgo                                              | Riesgo   | Commit / evidencia                         |
|-----|---------------------------------------------------------|----------|---------------------------------------------|
| E01 | Despliegue de pagos sin pruebas de carga                | Extremo  | tag v1.0.0-pagos                             |
| E02 | Almacenamiento de datos de clientes sin cifrado          | Extremo  | ml-scoring/almacenamiento.py                 |
| E03 | Cambio critico en produccion sin RFC documentado         | Alto     | payment-engine/config.py                     |
| E04 | Funcion nueva sin pruebas unitarias / cobertura          | Alto     | ml-scoring/utils.py                          |
| E05 | Mantenimiento 100% reactivo, sin plan preventivo         | Medio    | ver docs/plan-mantenimiento.md               |
| E06 | Despliegues directos a 'main' sin ambiente de staging    | Alto     | tag v1.1.0-pagos                             |

Cada hallazgo se referencia en JIRA con el prefijo AUD- (ej. AUD-101 = E01).
