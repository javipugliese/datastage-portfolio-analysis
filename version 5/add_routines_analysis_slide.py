"""
Script para agregar un slide de análisis de rutinas al PowerPoint del portfolio
Incluye 3 gráficos: por propósito, tamaño y antigüedad, todos desglosados por proyecto
"""

import csv
from pathlib import Path
from collections import defaultdict
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.chart import XL_CHART_TYPE
from pptx.chart.data import CategoryChartData
from pptx.dml.color import RGBColor

# Rutas
BASE_DIR = Path(__file__).parent
CSV_FILE = BASE_DIR / "routines_classification_portfolio.csv"
PPTX_FILE = BASE_DIR / "portfolio_business_dashboard_total.pptx"

# Colores por proyecto (consistentes con otros slides)
PROJECT_COLORS = {
    'ActasAfip': RGBColor(68, 114, 196),      # Azul
    'DwCuboContable': RGBColor(237, 125, 49), # Naranja
    'Extracciones': RGBColor(165, 165, 165),  # Gris
    'ProacCobranzas': RGBColor(255, 192, 0),  # Amarillo
    'Promot': RGBColor(91, 155, 213)          # Azul claro
}


def load_routines_data():
    """Carga los datos del CSV de rutinas"""
    routines = []
    with open(CSV_FILE, 'r', encoding='utf-8') as f:
        reader = csv.DictReader(f)
        for row in reader:
            routines.append(row)
    return routines


def aggregate_by_classification(routines, classification_field):
    """
    Agrega rutinas por proyecto y clasificación
    Retorna: {classification: {project: count}}
    """
    data = defaultdict(lambda: defaultdict(int))
    
    for routine in routines:
        classification = routine[classification_field]
        project = routine['project']
        data[classification][project] += 1
    
    return data


def create_stacked_bar_chart(slide, data, title, left, top, width, height, projects):
    """Crea un gráfico de barras apiladas horizontales"""
    
    # Preparar datos para el gráfico
    chart_data = CategoryChartData()
    
    # Agregar series (una por proyecto)
    for project in projects:
        chart_data.add_series(project, [data[cat].get(project, 0) for cat in data.keys()])
    
    # Agregar categorías
    chart_data.categories = list(data.keys())
    
    # Crear gráfico
    chart = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_STACKED,
        left, top, width, height,
        chart_data
    ).chart
    
    # Configurar título
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(14)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
    # Configurar leyenda
    chart.has_legend = True
    chart.legend.position = 2  # Right
    chart.legend.include_in_layout = False
    chart.legend.font.size = Pt(9)
    
    # Aplicar colores a las series
    for idx, project in enumerate(projects):
        if project in PROJECT_COLORS:
            series = chart.series[idx]
            fill = series.format.fill
            fill.solid()
            fill.fore_color.rgb = PROJECT_COLORS[project]
    
    return chart


def add_routines_analysis_slide():
    """Agrega el slide de análisis de rutinas al PowerPoint"""
    
    print("=" * 80)
    print("Agregando slide de análisis de rutinas al PowerPoint")
    print("=" * 80)
    
    # Cargar presentación
    prs = Presentation(str(PPTX_FILE))
    print(f"\n✓ PowerPoint cargado: {PPTX_FILE}")
    print(f"  Slides actuales: {len(prs.slides)}")
    
    # Cargar datos de rutinas
    routines = load_routines_data()
    print(f"\n✓ Datos de rutinas cargados: {len(routines)} rutinas")
    
    # Obtener lista de proyectos (excluyendo Dstage1 que no tiene rutinas)
    projects = ['ActasAfip', 'DwCuboContable', 'Extracciones', 'ProacCobranzas', 'Promot']
    
    # Agregar datos por clasificación
    purpose_data = aggregate_by_classification(routines, 'purpose_classification')
    size_data = aggregate_by_classification(routines, 'size_classification')
    age_data = aggregate_by_classification(routines, 'age_classification')
    
    print("\n✓ Datos agregados por clasificación:")
    print(f"  Propósito: {len(purpose_data)} categorías")
    print(f"  Tamaño: {len(size_data)} categorías")
    print(f"  Antigüedad: {len(age_data)} categorías")
    
    # Crear nuevo slide (layout en blanco)
    slide_layout = prs.slide_layouts[6]  # Blank layout
    slide = prs.slides.add_slide(slide_layout)
    
    # Agregar título del slide
    title_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.3),
        Inches(9), Inches(0.5)
    )
    title_frame = title_box.text_frame
    title_frame.text = "Análisis de Rutinas del Portfolio"
    title_para = title_frame.paragraphs[0]
    title_para.font.size = Pt(28)
    title_para.font.bold = True
    title_para.font.color.rgb = RGBColor(68, 114, 196)
    
    # Agregar subtítulo
    subtitle_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(0.75),
        Inches(9), Inches(0.3)
    )
    subtitle_frame = subtitle_box.text_frame
    subtitle_frame.text = f"Distribución de {len(routines)} rutinas por proyecto según propósito, tamaño y antigüedad"
    subtitle_para = subtitle_frame.paragraphs[0]
    subtitle_para.font.size = Pt(12)
    subtitle_para.font.color.rgb = RGBColor(89, 89, 89)
    
    # Dimensiones de los gráficos
    chart_width = Inches(9)
    chart_height = Inches(1.6)
    left_margin = Inches(0.5)
    
    # Gráfico 1: Por Propósito
    print("\n✓ Creando gráfico de propósito...")
    create_stacked_bar_chart(
        slide, purpose_data,
        "Distribución por Propósito y Reusabilidad",
        left_margin, Inches(1.3),
        chart_width, chart_height,
        projects
    )
    
    # Gráfico 2: Por Tamaño
    print("✓ Creando gráfico de tamaño...")
    create_stacked_bar_chart(
        slide, size_data,
        "Distribución por Tamaño",
        left_margin, Inches(3.2),
        chart_width, chart_height,
        projects
    )
    
    # Gráfico 3: Por Antigüedad
    print("✓ Creando gráfico de antigüedad...")
    create_stacked_bar_chart(
        slide, age_data,
        "Distribución por Antigüedad",
        left_margin, Inches(5.1),
        chart_width, chart_height,
        projects
    )
    
    # Agregar nota al pie
    footer_box = slide.shapes.add_textbox(
        Inches(0.5), Inches(6.9),
        Inches(9), Inches(0.3)
    )
    footer_frame = footer_box.text_frame
    footer_frame.text = "Nota: Dstage1 no contiene rutinas en el export analizado. Todas las rutinas son custom (no incluye rutinas built-in de DataStage)."
    footer_para = footer_frame.paragraphs[0]
    footer_para.font.size = Pt(9)
    footer_para.font.italic = True
    footer_para.font.color.rgb = RGBColor(127, 127, 127)
    
    # Guardar presentación
    prs.save(str(PPTX_FILE))
    print(f"\n✅ Slide agregado exitosamente")
    print(f"  Total de slides: {len(prs.slides)}")
    print(f"  Archivo: {PPTX_FILE}")
    
    # Mostrar resumen de datos
    print("\n" + "=" * 80)
    print("RESUMEN DE DATOS EN LOS GRÁFICOS")
    print("=" * 80)
    
    print("\n📊 Por Propósito:")
    for purpose, projects_data in purpose_data.items():
        total = sum(projects_data.values())
        print(f"  {purpose}: {total} rutinas")
        for project, count in sorted(projects_data.items()):
            print(f"    - {project}: {count}")
    
    print("\n📏 Por Tamaño:")
    for size, projects_data in size_data.items():
        total = sum(projects_data.values())
        print(f"  {size}: {total} rutinas")
        for project, count in sorted(projects_data.items()):
            print(f"    - {project}: {count}")
    
    print("\n⏰ Por Antigüedad:")
    for age, projects_data in age_data.items():
        total = sum(projects_data.values())
        print(f"  {age}: {total} rutinas")
        for project, count in sorted(projects_data.items()):
            print(f"    - {project}: {count}")
    
    print("\n" + "=" * 80)
    print("Proceso completado exitosamente")
    print("=" * 80)


if __name__ == "__main__":
    add_routines_analysis_slide()

# Made with Bob
