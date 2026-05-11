# Tablero Ejecutivo DataStage - Proyecto promot_bkp_20260416

## Resumen ejecutivo
- El export analizado contiene 54 jobs originales, 19 secuencias, 5 definiciones de tabla y 123 rutinas.
- Se detectaron 7 copias de jobs y 2 copias de secuencias.
- La complejidad promedio de jobs es 165.23 con un máximo de 1265.25.
- El costo inferido promedio de jobs es 102.82.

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
| Jobs originales | 54 | Base ETL principal |
| Secuencias originales | 19 | Orquestación relevante |
| Table Definitions | 5 | Modelo técnico |
| Rutinas | 123 | Reúso funcional |
| Copias de jobs | 7 | Oportunidad de depuración |
| Copias de secuencias | 2 | Revisión de versiones |
| Complejidad promedio jobs | 165.23 | Complejidad técnica |
| Costo inferido promedio jobs | 102.82 | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
| JOB12_TransfiereOSDE2Arauca | 75 | 975 | 1265.25 | very_high | 20 |
| JOB11_GeneraTablasPromotor | 80 | 658 | 981.3 | very_high | 20 |
| JOB01_TraeTablasPromotor_01 | 20 | 304 | 366.0 | very_high | 20 |
| JOB02_TraeTablasPromotor_02 | 20 | 304 | 366.0 | very_high | 20 |
| JOB04_TraeTablasPromotor_04 | 20 | 304 | 366.0 | very_high | 20 |

## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
