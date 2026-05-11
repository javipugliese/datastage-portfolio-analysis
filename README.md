# DataStage Portfolio Analysis - OSDE

Sistema de análisis automatizado para portfolios de proyectos IBM DataStage, generando dashboards ejecutivos en múltiples formatos (JSON, Markdown, PowerPoint).

## 📋 Descripción del Proyecto

Este proyecto analiza exports DataStage (.isx) de múltiples proyectos para generar métricas consolidadas, identificar patrones, detectar copias y producir reportes ejecutivos automatizados.

### Portfolio Actual
- **6 proyectos analizados**: ActasAfip, Dstage1, DwCuboContable, Extracciones, ProacCobranzas, Promot
- **933 jobs** totales
- **277 sequences**
- **750 rutinas** custom
- **585 reglas de calidad de datos**

## 🎯 Características Principales

### Análisis Cuantitativo
- Conteo de objetos por tipo (jobs, sequences, routines, table definitions, data quality rules)
- Detección automática de copias mediante análisis de hash MD5
- Distribución de objetos originales vs copias

### Análisis de Complejidad
- **Job Complexity Score**: Basado en stages, links, transformers y containers
- **Performance Inference Score**: Análisis de operaciones I/O, transformaciones y lookups
- **Orchestration Score**: Evaluación de sequences y orquestación
- **Structural Complexity Score**: Análisis de modularidad y reutilización

### Análisis de Aging
- Clasificación por antigüedad: Recent (<2y), Moderate (2-3y), Old (3-4y), Very Old (>4y)
- Edad promedio del portfolio: **1,162.68 días** (~3.2 años)
- Análisis de distribución temporal

### Análisis de Rutinas
- Clasificación por propósito: Framework/Librería (92.7%), Negocio Específico (3.9%), Utilitarias (3.5%)
- Clasificación por tamaño: Small (<5KB), Medium (5-20KB), Large (>20KB)
- Análisis de categorías funcionales (Strings, DateTime, TareasUtiles, etc.)

### Análisis de Patrones
- Patrones de diseño: File I/O, Transformation, Database, Custom Integration, Orchestration
- Análisis SAP vs No-SAP
- Identificación de stage types más utilizados

## 📁 Estructura del Proyecto

```
Portfolio_2/
├── README.md                              # Este archivo
├── CHANGELOG.md                           # Historial de cambios
├── requirements.txt                       # Dependencias Python
│
├── scripts/                               # Scripts principales
│   ├── generate_portfolio_total.py       # Generador principal del dashboard
│   ├── analyze_routines_portfolio.py     # Análisis detallado de rutinas
│   ├── add_routines_analysis_slide.py    # Agrega slide de rutinas al PPT
│   └── generate_solution_diagram.py      # Genera diagrama de arquitectura
│
├── outputs/                               # Archivos generados
│   ├── portfolio_business_dashboard_total.json
│   ├── portfolio_business_dashboard_total.md
│   ├── portfolio_business_dashboard_total.pptx
│   ├── routines_classification_portfolio.csv
│   └── datastage_solution_architecture.png
│
├── data/                                  # Datos de entrada (no versionados)
│   ├── ActasAfip_BKP_20260416/
│   ├── dstage1_BKP_20260416/
│   ├── DwCuboContable_BKP_20260416/
│   ├── Extracciones_BKP_20260416/
│   ├── ProacCobranzas_BKP_20260416/
│   └── Promot_BKP_20260416/
│
└── docs/                                  # Documentación adicional
    ├── formulas.md                        # Documentación de fórmulas de scoring
    ├── architecture.md                    # Arquitectura de la solución
    └── user_guide.md                      # Guía de usuario
```

## 🚀 Instalación y Uso

### Requisitos Previos
- Python 3.8+
- pip (gestor de paquetes Python)

### Instalación

```bash
# Clonar el repositorio (cuando esté en Git)
git clone <repository-url>
cd Portfolio_2

# Instalar dependencias
pip install -r requirements.txt
```

### Uso Básico

```bash
# Generar dashboard completo del portfolio
python scripts/generate_portfolio_total.py

# Analizar rutinas y generar CSV
python scripts/analyze_routines_portfolio.py

# Agregar slide de análisis de rutinas al PowerPoint
python scripts/add_routines_analysis_slide.py

# Generar diagrama de arquitectura
python scripts/generate_solution_diagram.py
```

## 📊 Outputs Generados

### 1. JSON (`portfolio_business_dashboard_total.json`)
Datos estructurados con todas las métricas del portfolio para integración con otros sistemas.

### 2. Markdown (`portfolio_business_dashboard_total.md`)
Reporte ejecutivo en formato texto con todas las métricas y análisis.

### 3. PowerPoint (`portfolio_business_dashboard_total.pptx`)
Presentación ejecutiva con 11 slides:
1. Resumen Ejecutivo
2. Distribución de Complejidad
3. Análisis de Rendimiento
4. Análisis de Aging
5. Patrones de Diseño
6. Distribución por Tipo de Objeto
7. Análisis SAP vs No-SAP
8. Top Jobs por Complejidad
9. Distribución de Copias
10. Recomendaciones
11. Análisis de Rutinas

### 4. CSV (`routines_classification_portfolio.csv`)
Clasificación detallada de las 750 rutinas con múltiples dimensiones de análisis.

### 5. Diagrama (`datastage_solution_architecture.png`)
Diagrama visual de la arquitectura de la solución de análisis.

## 🔧 Configuración

### Proyectos a Analizar
Editar en `generate_portfolio_total.py`:

```python
PROJECTS = [
    ("ActasAfip_BKP_20260416", "ActasAfip"),
    ("dstage1_BKP_20260416", "Dstage1"),
    # ... agregar más proyectos
]
```

### Fórmulas de Scoring
Las fórmulas están documentadas en `docs/formulas.md` y pueden ajustarse en el código según necesidades específicas.

## 📈 Métricas Clave

### Complejidad
- **Promedio Portfolio**: 100.38
- **Rango**: 61.92 - 1,265.25
- **Fórmula**: `(stages × 2) + (links × 1.5) + (transformers × 3) + (containers × 2.5)`

### Rendimiento
- **Promedio Portfolio**: 66.87
- **Rango**: 45.63 - 706.66
- **Fórmula**: Basada en operaciones I/O, transformaciones, lookups y joins

### Ratio Complejidad/Rendimiento
- **Promedio Portfolio**: 1.50
- **Interpretación**: Menor es mejor (menos complejidad por unidad de rendimiento)

## 🔄 Evolución del Proyecto

### Versiones
- **v1.0** (2026-04): Análisis básico de portfolio
- **v2.0** (2026-05): Análisis de rutinas, aging completo, mejoras en visualización

### Próximas Mejoras Planificadas
- [ ] Análisis de dependencias entre jobs
- [ ] Detección de anti-patrones
- [ ] Análisis de performance real (logs de ejecución)
- [ ] Dashboard web interactivo
- [ ] Integración con CI/CD
- [ ] Análisis de impacto de cambios

## 🤝 Contribución

Para agregar nuevas funcionalidades o mejoras:

1. Crear una rama feature: `git checkout -b feature/nueva-funcionalidad`
2. Realizar cambios y commits descriptivos
3. Actualizar documentación si es necesario
4. Crear pull request con descripción detallada

## 📝 Notas Importantes

- Los archivos de datos (.isx, inventories) NO deben versionarse en Git por su tamaño
- Los outputs generados pueden versionarse o no según preferencia
- Mantener actualizado el CHANGELOG.md con cada cambio significativo
- Las fórmulas de scoring pueden ajustarse según feedback del negocio

## 📞 Contacto

Para consultas sobre el proyecto:
- **Proyecto**: Análisis Portfolio DataStage OSDE
- **Fecha Inicio**: Abril 2026
- **Última Actualización**: Mayo 2026

## 📄 Licencia

Uso interno - OSDE

---

**Nota**: Este proyecto está en evolución continua. Consultar CHANGELOG.md para ver el historial completo de cambios.