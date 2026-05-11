# Portfolio DataStage OSDE - Dashboard Total

## Resumen Ejecutivo

Este documento presenta el análisis consolidado de **6 proyectos DataStage** del portfolio OSDE.

### Proyectos Analizados
1. Actasafip
2. Dstage1
3. Dwcubocontable
4. Extracciones
5. Proaccobranzas
6. Promot

## Inventario Total del Portfolio

| Tipo de Objeto | Cantidad Total | Copias Detectadas |
| --- | --- | --- |
| Jobs | 933 | 194 |
| Secuencias | 277 | 42 |
| Table Definitions | 94 | 10 |
| Rutinas | 748 | 2 |

## Métricas de Complejidad

| Métrica | Valor |
| --- | --- |
| Complejidad Promedio | 100.38 |
| Complejidad Máxima | 1265.25 |
| Complejidad Mínima | 61.92 |
| Costo/Rendimiento Promedio | 66.87 |
| Costo/Rendimiento Máximo | 706.66 |

## Análisis de Antigüedad (Aging)

- **Jobs analizados**: 1127
- **Edad promedio**: 1162.68 días (desde última modificación hasta extracción ISX 16/04/2026)

### Distribución por Banda de Antigüedad (4 bandas - de más antiguo a más reciente)

| Banda | Cantidad | Descripción |
| --- | --- | --- |
| Muy Antiguo | 486 | > 2 años |
| Antiguo | 70 | 1-2 años |
| Moderado | 99 | 6-12 meses |
| Reciente | 472 | < 6 meses |

## Distribución por Tipo de Job

| Tipo | Cantidad |
| --- | --- |
| sequence_job | 319 |
| server_job | 1127 |
| data_quality_rule | 585 |
| routine | 750 |
| table_definition | 104 |

## Detalle por Proyecto

| Proyecto | Jobs | Secuencias | Complejidad Avg | Costo Avg |
| --- | --- | --- | --- | --- |
| Actasafip | 45 | 32 | 91.69 | 54.29 |
| Dstage1 | 15 | 1 | 119.35 | 84.47 |
| Dwcubocontable | 391 | 106 | 99.83 | 68.35 |
| Extracciones | 144 | 57 | 64.26 | 45.68 |
| Proaccobranzas | 284 | 62 | 61.92 | 45.63 |
| Promot | 54 | 19 | 165.23 | 102.82 |

## Recomendaciones Estratégicas

### Quick Wins (0-3 meses)
- Eliminar 194 copias de jobs detectadas
- Consolidar 42 copias de secuencias
- Documentar jobs críticos muy antiguos

### Prioridad Alta (3-6 meses)
- Modernizar jobs con complejidad superior al promedio (100.38)
- Refactorizar 556 jobs con más de 1 año
- Estandarizar tipos de jobs menos comunes

### Prioridad Media (6-12 meses)
- Consolidar 6 proyectos bajo estándares comunes
- Implementar gobierno de objetos y versionado
- Optimizar jobs con alto costo de rendimiento

### Prioridad Estratégica (12+ meses)
- Migración a plataformas modernas de integración
- Automatización de pipelines ETL
- Implementación de DataOps y CI/CD

---
**Generado**: 2026-05-08 17:43:39
