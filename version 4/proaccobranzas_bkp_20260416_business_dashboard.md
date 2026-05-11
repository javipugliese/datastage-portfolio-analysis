# Tablero Ejecutivo DataStage - Proyecto proaccobranzas_bkp_20260416

## Resumen ejecutivo
- El export analizado contiene 284 jobs originales, 62 secuencias, 18 definiciones de tabla y 188 rutinas.
- Se detectaron 132 copias de jobs y 15 copias de secuencias.
- La complejidad promedio de jobs es 61.92 con un máximo de 764.5.
- El costo inferido promedio de jobs es 45.63.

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
| Jobs originales | 284 | Base ETL principal |
| Secuencias originales | 62 | Orquestación relevante |
| Table Definitions | 18 | Modelo técnico |
| Rutinas | 188 | Reúso funcional |
| Copias de jobs | 132 | Oportunidad de depuración |
| Copias de secuencias | 15 | Revisión de versiones |
| Complejidad promedio jobs | 61.92 | Complejidad técnica |
| Costo inferido promedio jobs | 45.63 | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
| TraeZICCONSTD | 43 | 814 | 764.5 | very_high | 20 |
| TraeZICCONSTD_Bkp20250816PCI | 38 | 756 | 683.8 | very_high | 20 |
| GeneraLinkDesdeRechazos | 33 | 316 | 419.4 | very_high | 20 |
| TARCABAL_PCI | 29 | 321 | 402.55 | very_high | 20 |
| GBLBSP | 26 | 234 | 328.5 | very_high | 20 |

## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
