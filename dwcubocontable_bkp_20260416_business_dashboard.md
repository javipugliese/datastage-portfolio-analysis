# Tablero Ejecutivo DataStage - Proyecto dwcubocontable_bkp_20260416

## Resumen ejecutivo
- El export analizado contiene 391 jobs originales, 106 secuencias, 48 definiciones de tabla y 133 rutinas.
- Se detectaron 22 copias de jobs y 12 copias de secuencias.
- La complejidad promedio de jobs es 99.83 con un máximo de 681.8.
- El costo inferido promedio de jobs es 68.35.

## Análisis de Aging (Antigüedad)
- Edad promedio de jobs: 20.0 días
- Job más antiguo: 20 días
- Job más reciente: 20 días

### Distribución por antigüedad
| Banda | Cantidad | Descripción |
| --- | --- | --- |
| very_fresh | 10 | < 3 meses |
| fresh | 0 | 3-6 meses |
| moderate | 0 | 6-12 meses |
| old | 0 | 1-2 años |
| very_old | 0 | > 2 años |

## Distribución por Tipo de Job
| Tipo | Cantidad |
| --- | --- |
| server_job | 10 |

## KPIs principales
| Indicador | Valor | Lectura ejecutiva |
| --- | --- | --- |
| Jobs originales | 391 | Base ETL principal |
| Secuencias originales | 106 | Orquestación relevante |
| Table Definitions | 48 | Modelo técnico |
| Rutinas | 133 | Reúso funcional |
| Copias de jobs | 22 | Oportunidad de depuración |
| Copias de secuencias | 12 | Revisión de versiones |
| Complejidad promedio jobs | 99.83 | Complejidad técnica |
| Costo inferido promedio jobs | 68.35 | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
| Dwh_MMOV_BD_008JOB_Varios | 40 | 516 | 681.8 | very_high | 20 |
| JOB_Ext_CAT_SP | 23 | 343 | 429.05 | very_high | 20 |
| GenesisCONSUMO_FCCONP00002JOBdePorVida_Delta | 13 | 229 | 252.55 | very_high | 20 |
| GenesisCONSUMO_FCCONP00002JOBdePorVida_F23 | 13 | 229 | 252.55 | very_high | 20 |
| GenesisCONSUMO_FCCONP00004JOBdeCerrados_Delta | 13 | 229 | 252.55 | very_high | 20 |

## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
