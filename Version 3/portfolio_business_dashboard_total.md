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
| Complejidad Promedio | 48.83 |
| Complejidad Máxima | 641.25 |
| Complejidad Mínima | 31.71 |
| Costo/Rendimiento Promedio | 42.55 |
| Costo/Rendimiento Máximo | 316.66 |

## Análisis de Antigüedad (Aging)

- **Jobs analizados**: 60
- **Edad promedio**: -1.0 días (desde última modificación hasta extracción ISX 16/04/2026)

### Distribución por Banda de Antigüedad (4 bandas - de más antiguo a más reciente)

| Banda | Cantidad | Descripción |
| --- | --- | --- |
| Muy Antiguo | 0 | > 2 años |
| Antiguo | 0 | 1-2 años |
| Moderado | 0 | 6-12 meses |
| Reciente | 60 | < 6 meses |

## Distribución por Tipo de Job

| Tipo | Cantidad |
| --- | --- |
| server_job | 60 |

## Detalle por Proyecto

| Proyecto | Jobs | Secuencias | Complejidad Avg | Costo Avg |
| --- | --- | --- | --- | --- |
| Actasafip | 45 | 32 | 46.2 | 35.09 |
| Dstage1 | 15 | 1 | 54.68 | 53.94 |
| Dwcubocontable | 391 | 106 | 46.59 | 44.65 |
| Extracciones | 144 | 57 | 32.89 | 32.03 |
| Proaccobranzas | 284 | 62 | 31.71 | 31.39 |
| Promot | 54 | 19 | 80.89 | 58.19 |

## Recomendaciones Estratégicas

### Quick Wins (0-3 meses)
- Eliminar 194 copias de jobs detectadas
- Consolidar 42 copias de secuencias
- Documentar jobs críticos muy antiguos

### Prioridad Alta (3-6 meses)
- Modernizar jobs con complejidad superior al promedio (48.83)
- Refactorizar 0 jobs con más de 1 año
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
**Generado**: 2026-05-07 00:28:58
