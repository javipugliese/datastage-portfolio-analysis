# Changelog

Todos los cambios notables en este proyecto serán documentados en este archivo.

El formato está basado en [Keep a Changelog](https://keepachangelog.com/es-ES/1.0.0/),
y este proyecto adhiere a [Semantic Versioning](https://semver.org/lang/es/).

## [2.1.0] - 2026-05-11

### Agregado
- README.md completo con documentación del proyecto
- CHANGELOG.md para tracking de cambios
- requirements.txt con dependencias Python
- .gitignore para excluir archivos innecesarios del repositorio

### Cambiado
- Descripción en Slide 1: "Costo/Rendimiento Promedio" → "Ratio Complejidad/Rendimiento"
- Eliminados data labels de gráficos que causaban corrupción en PowerPoint

## [2.0.0] - 2026-05-08

### Agregado
- Análisis completo de rutinas del portfolio (750 rutinas)
- Script `analyze_routines_portfolio.py` para clasificación de rutinas
- CSV `routines_classification_portfolio.csv` con clasificación detallada
- Slide 11 en PowerPoint con análisis de rutinas por:
  - Propósito y reusabilidad (Framework/Librería, Negocio Específico, Utilitarias)
  - Tamaño (Small, Medium, Large)
  - Antigüedad (Recent, Moderate, Old, Very Old)
- Script `add_routines_analysis_slide.py` para agregar slide de rutinas

### Cambiado
- Análisis de aging expandido de 60 jobs a 1,127 jobs (portfolio completo)
- Slide 6 mejorado con gráfico de barras apiladas mostrando originales vs copias
- Conteo completo de object_types en lugar de solo server_jobs

### Corregido
- Mapeo de tipos de objetos en Slide 6 (eliminados duplicados)
- Valores de parallel_job corregidos a 0
- Cantidades actualizadas: server_job (933+194), sequence_job (277+42)

## [1.5.0] - 2026-05-05

### Agregado
- Diagrama de arquitectura de la solución (`datastage_solution_architecture.png`)
- Script `generate_solution_diagram.py` para generar diagrama
- Documentación de las 6 capas de la solución

## [1.0.0] - 2026-04-16

### Agregado
- Script principal `generate_portfolio_total.py`
- Análisis consolidado de 6 proyectos DataStage
- Generación de outputs en 3 formatos:
  - JSON (`portfolio_business_dashboard_total.json`)
  - Markdown (`portfolio_business_dashboard_total.md`)
  - PowerPoint (`portfolio_business_dashboard_total.pptx`)
- Métricas de complejidad, rendimiento y aging
- Detección de copias mediante hash MD5
- Análisis de patrones de diseño
- 10 slides en PowerPoint con visualizaciones

### Métricas Iniciales
- 6 proyectos analizados
- 933 jobs totales
- 277 sequences
- 194 copias de jobs detectadas
- Complejidad promedio: 100.38
- Edad promedio: 1,162.68 días

## Tipos de Cambios

- `Agregado` para nuevas funcionalidades
- `Cambiado` para cambios en funcionalidades existentes
- `Deprecado` para funcionalidades que serán removidas
- `Removido` para funcionalidades removidas
- `Corregido` para corrección de bugs
- `Seguridad` para vulnerabilidades

---

[2.1.0]: https://github.com/user/repo/compare/v2.0.0...v2.1.0
[2.0.0]: https://github.com/user/repo/compare/v1.5.0...v2.0.0
[1.5.0]: https://github.com/user/repo/compare/v1.0.0...v1.5.0
[1.0.0]: https://github.com/user/repo/releases/tag/v1.0.0