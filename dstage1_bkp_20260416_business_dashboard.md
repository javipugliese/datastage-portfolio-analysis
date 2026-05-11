# Tablero Ejecutivo DataStage - Proyecto dstage1_bkp_20260416

## Resumen ejecutivo
- El export analizado contiene 15 jobs originales, 1 secuencias, 7 definiciones de tabla y 0 rutinas.
- Se detectaron 8 copias de jobs y 0 copias de secuencias.
- La complejidad promedio de jobs es 119.35 con un máximo de 219.65.
- El costo inferido promedio de jobs es 84.47.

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
| Jobs originales | 15 | Base ETL principal |
| Secuencias originales | 1 | Orquestación relevante |
| Table Definitions | 7 | Modelo técnico |
| Rutinas | 0 | Reúso funcional |
| Copias de jobs | 8 | Oportunidad de depuración |
| Copias de secuencias | 0 | Revisión de versiones |
| Complejidad promedio jobs | 119.35 | Complejidad técnica |
| Costo inferido promedio jobs | 84.47 | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
| TestAS400InsODBC | 13 | 107 | 219.65 | high | 20 |
| TestDB2InsPlugin | 13 | 107 | 219.65 | high | 20 |
| TestMSSQL2005InsODBC | 13 | 107 | 219.65 | high | 20 |
| TestMSSQL2014InsODBC | 5 | 41 | 97.75 | low | 20 |
| CopyOfTestDB2PlugIn2 | 5 | 48 | 95.2 | low | 20 |

## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
