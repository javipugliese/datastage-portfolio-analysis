# Tablero Ejecutivo DataStage - Proyecto extracciones_bkp_20260416

## Resumen ejecutivo
- El export analizado contiene 144 jobs originales, 57 secuencias, 15 definiciones de tabla y 148 rutinas.
- Se detectaron 17 copias de jobs y 9 copias de secuencias.
- La complejidad promedio de jobs es 64.26 con un máximo de 248.1.
- El costo inferido promedio de jobs es 45.68.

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
| Jobs originales | 144 | Base ETL principal |
| Secuencias originales | 57 | Orquestación relevante |
| Table Definitions | 15 | Modelo técnico |
| Rutinas | 148 | Reúso funcional |
| Copias de jobs | 17 | Oportunidad de depuración |
| Copias de secuencias | 9 | Revisión de versiones |
| Complejidad promedio jobs | 64.26 | Complejidad técnica |
| Costo inferido promedio jobs | 45.68 | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
| JOB_09_UPD_SS | 15 | 174 | 248.1 | very_high | 20 |
| JOB_00_EXT_ZICDDJJ | 10 | 344 | 238.8 | high | 20 |
| MonitoreoDomiciliario_001 | 16 | 166 | 231.3 | high | 20 |
| GRABA_TABLA_DIRECCIONES | 15 | 167 | 226.05 | high | 20 |
| JOB_06_BD_CUA_PROC | 11 | 133 | 178.35 | high | 20 |

## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
