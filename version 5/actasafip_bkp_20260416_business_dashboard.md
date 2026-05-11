# Tablero Ejecutivo DataStage - Proyecto actasafip_bkp_20260416

## Resumen ejecutivo
- El export analizado contiene 45 jobs originales, 32 secuencias, 1 definiciones de tabla y 156 rutinas.
- Se detectaron 8 copias de jobs y 4 copias de secuencias.
- La complejidad promedio de jobs es 91.69 con un máximo de 757.85.
- El costo inferido promedio de jobs es 54.29.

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
| Jobs originales | 45 | Base ETL principal |
| Secuencias originales | 32 | Orquestación relevante |
| Table Definitions | 1 | Modelo técnico |
| Rutinas | 156 | Reúso funcional |
| Copias de jobs | 8 | Oportunidad de depuración |
| Copias de secuencias | 4 | Revisión de versiones |
| Complejidad promedio jobs | 91.69 | Complejidad técnica |
| Costo inferido promedio jobs | 54.29 | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
| TraeTablasPIN | 41 | 799 | 757.85 | very_high | 20 |
| TraeTablasCRM | 11 | 229 | 227.35 | high | 20 |
| RepMensualDifCuilAnt | 15 | 142 | 220.1 | high | 20 |
| RaEmpresasSinPresentarDDJJ1 | 11 | 143 | 194.05 | high | 20 |
| GrabaSQL20 | 11 | 112 | 189.2 | high | 20 |

## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
