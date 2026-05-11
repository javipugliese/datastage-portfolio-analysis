"""
Enhanced DataStage Dashboard Generator
Genera validation_report.json, business_dashboard.md y business_dashboard.pptx
con métricas mejoradas incluyendo aging y object_type
"""

import json
from datetime import datetime
from pathlib import Path
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.chart.data import CategoryChartData
from pptx.enum.chart import XL_CHART_TYPE, XL_LEGEND_POSITION


# Configuración de colores corporativos
COLORS = {
    'primary': RGBColor(31, 78, 121),
    'secondary': RGBColor(89, 89, 89),
    'accent1': RGBColor(68, 114, 196),
    'accent2': RGBColor(112, 173, 71),
    'accent3': RGBColor(237, 125, 49),
    'accent4': RGBColor(192, 80, 77),
    'text': RGBColor(40, 40, 40),
    'bg_alt': RGBColor(242, 242, 242)
}


def calculate_aging_score(modified_date, reference_date=None):
    """
    Calcula el score de aging basado en la fecha de modificación
    
    Args:
        modified_date: fecha en formato ISO (YYYY-MM-DDTHH:MM:SS)
        reference_date: fecha de referencia (default: hoy)
    
    Returns:
        tuple: (days_old, aging_score, aging_band)
    """
    if reference_date is None:
        reference_date = datetime.now()
    
    mod_dt = datetime.fromisoformat(modified_date.replace('Z', '+00:00'))
    days_old = (reference_date - mod_dt).days
    
    # Fórmula de aging: más días = mayor score
    # Penaliza objetos muy antiguos
    aging_score = days_old * 0.1
    
    # Bandas de aging
    if days_old < 90:  # < 3 meses
        aging_band = "very_fresh"
    elif days_old < 180:  # 3-6 meses
        aging_band = "fresh"
    elif days_old < 365:  # 6-12 meses
        aging_band = "moderate"
    elif days_old < 730:  # 1-2 años
        aging_band = "old"
    else:  # > 2 años
        aging_band = "very_old"
    
    return days_old, aging_score, aging_band


def analyze_object_types(jobs_data):
    """
    Analiza la distribución de tipos de objetos
    
    Returns:
        dict: conteo por object_type
    """
    type_counts = {}
    for job in jobs_data:
        obj_type = job.get('object_type', 'unknown')
        type_counts[obj_type] = type_counts.get(obj_type, 0) + 1
    
    return type_counts


def analyze_stage_patterns(jobs_data):
    """
    Analiza patrones de diseño basados en stage_type_details
    
    Returns:
        dict: conteo por patrón de diseño
    """
    patterns = {
        'file_io': 0,
        'transformation': 0,
        'database': 0,
        'custom_integration': 0,
        'orchestration': 0
    }
    
    for job in jobs_data:
        if 'stage_type_details' in job:
            stage_details = job['stage_type_details']
            for stage_type, count in stage_details.items():
                stage_lower = stage_type.lower()
                # Clasificar por patrón
                if any(x in stage_lower for x in ['seqfile', 'hashedfile', 'ftp', 'file']):
                    patterns['file_io'] += count
                elif any(x in stage_lower for x in ['transformer', 'aggregator', 'join', 'lookup', 'sort']):
                    patterns['transformation'] += count
                elif any(x in stage_lower for x in ['odbc', 'db2', 'oracle', 'connector', 'dsdb']):
                    patterns['database'] += count
                elif any(x in stage_lower for x in ['custom', 'abap', 'sap', 'drs']):
                    patterns['custom_integration'] += count
                elif any(x in stage_lower for x in ['container', 'annotation']):
                    patterns['orchestration'] += count
    
    return patterns


def generate_validation_report(data, project_name):
    """
    Genera el validation report con métricas extendidas
    """
    jobs = data.get('quantitative_dashboard', {}).get('jobs', {})
    sequences = data.get('quantitative_dashboard', {}).get('sequences', {})
    
    report = {
        "project_name": project_name,
        "validation_timestamp": datetime.now().isoformat(),
        "source_file": data.get('source_file', 'unknown'),
        "summary": {
            "total_jobs": jobs.get('count', 0),
            "total_sequences": sequences.get('count', 0),
            "jobs_with_aging_data": 0,
            "object_types_found": 0
        },
        "aging_analysis": {
            "avg_age_days": 0,
            "oldest_job_days": 0,
            "newest_job_days": 0,
            "aging_distribution": {}
        },
        "object_type_distribution": {},
        "stage_patterns": {},
        "quality_checks": {
            "jobs_without_stages": 0,
            "jobs_without_parameters": 0,
            "sequences_without_activities": 0,
            "potential_issues": []
        }
    }
    
    # Analizar aging si hay datos de jobs con scores
    if 'scores' in data and 'top_jobs_by_complexity' in data['scores']:
        jobs_list = data['scores']['top_jobs_by_complexity']
        ages = []
        aging_bands = {}
        
        for job in jobs_list:
            if 'modified' in job:
                days_old, _, band = calculate_aging_score(job['modified'])
                ages.append(days_old)
                aging_bands[band] = aging_bands.get(band, 0) + 1
        
        if ages:
            report['summary']['jobs_with_aging_data'] = len(ages)
            report['aging_analysis']['avg_age_days'] = round(sum(ages) / len(ages), 2)
            report['aging_analysis']['oldest_job_days'] = max(ages)
            report['aging_analysis']['newest_job_days'] = min(ages)
            report['aging_analysis']['aging_distribution'] = aging_bands
        
        # Analizar object types
        obj_types = analyze_object_types(jobs_list)
        report['object_type_distribution'] = obj_types
        report['summary']['object_types_found'] = len(obj_types)
        
        # Analizar patrones de diseño
        stage_patterns = analyze_stage_patterns(jobs_list)
        report['stage_patterns'] = stage_patterns
    
    return report


def generate_markdown_dashboard(data, validation_report, project_name):
    """
    Genera el dashboard en formato Markdown con métricas extendidas
    """
    obj = data['quantitative_dashboard']['object_counts']
    copies = data['quantitative_dashboard']['copy_counts']
    scores = data['scores']
    
    md = f"""# Tablero Ejecutivo DataStage - Proyecto {project_name}

## Resumen ejecutivo
- El export analizado contiene {obj['jobs']} jobs originales, {obj['sequences']} secuencias, {obj['table_definitions']} definiciones de tabla y {obj.get('routines', 0)} rutinas.
- Se detectaron {copies['jobs']} copias de jobs y {copies['sequences']} copias de secuencias.
- La complejidad promedio de jobs es {scores['jobs_summary']['complexity_avg']} con un máximo de {scores['jobs_summary']['complexity_max']}.
- El costo inferido promedio de jobs es {scores['jobs_summary']['performance_avg']}.

## Análisis de Aging (Antigüedad)
- Edad promedio de jobs: {validation_report['aging_analysis']['avg_age_days']} días
- Job más antiguo: {validation_report['aging_analysis']['oldest_job_days']} días
- Job más reciente: {validation_report['aging_analysis']['newest_job_days']} días

### Distribución por antigüedad
| Banda | Cantidad | Descripción |
| --- | --- | --- |
"""
    
    aging_dist = validation_report['aging_analysis']['aging_distribution']
    aging_labels = {
        'very_fresh': '< 3 meses',
        'fresh': '3-6 meses',
        'moderate': '6-12 meses',
        'old': '1-2 años',
        'very_old': '> 2 años'
    }
    
    for band in ['very_fresh', 'fresh', 'moderate', 'old', 'very_old']:
        count = aging_dist.get(band, 0)
        md += f"| {band} | {count} | {aging_labels[band]} |\n"
    
    md += f"""
## Distribución por Tipo de Job
| Tipo | Cantidad |
| --- | --- |
"""
    
    for obj_type, count in validation_report['object_type_distribution'].items():
        md += f"| {obj_type} | {count} |\n"
    
    md += f"""
## KPIs principales
| Indicador | Valor | Lectura ejecutiva |
| --- | --- | --- |
| Jobs originales | {obj['jobs']} | Base ETL principal |
| Secuencias originales | {obj['sequences']} | Orquestación relevante |
| Table Definitions | {obj['table_definitions']} | Modelo técnico |
| Rutinas | {obj.get('routines', 0)} | Reúso funcional |
| Copias de jobs | {copies['jobs']} | Oportunidad de depuración |
| Copias de secuencias | {copies['sequences']} | Revisión de versiones |
| Complejidad promedio jobs | {scores['jobs_summary']['complexity_avg']} | Complejidad técnica |
| Costo inferido promedio jobs | {scores['jobs_summary']['performance_avg']} | Carga operativa |

## Top 5 jobs por complejidad
| Job | Stages | Parámetros | Score | Banda | Antigüedad (días) |
| --- | --- | --- | --- | --- | --- |
"""
    
    top_complexity = data['scores']['top_jobs_by_complexity'][:5]
    for job in top_complexity:
        days_old = "N/A"
        if 'modified' in job:
            days_old, _, _ = calculate_aging_score(job['modified'])
        md += f"| {job['job_name']} | {job['stage_count']} | {job['parameter_count']} | {job['complexity_score']} | {job['complexity_band']} | {days_old} |\n"
    
    md += """
## Recomendaciones
- Priorizar revisión de jobs con mayor complejidad y antigüedad.
- Consolidar copias de jobs y secuencias para reducir mantenimiento.
- Modernizar jobs con más de 2 años de antigüedad.
- Revisar jobs de tipo menos común para estandarización.
"""
    
    return md


def add_title_slide(slide, title, subtitle=None):
    """Agrega título a un slide"""
    title_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.3), Inches(12.3), Inches(0.6))
    tf = title_box.text_frame
    p = tf.paragraphs[0]
    run = p.add_run()
    run.text = title
    run.font.size = Pt(24)
    run.font.bold = True
    run.font.color.rgb = COLORS['primary']
    
    if subtitle:
        sub_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.95), Inches(12.0), Inches(0.4))
        stf = sub_box.text_frame
        sp = stf.paragraphs[0]
        srun = sp.add_run()
        srun.text = subtitle
        srun.font.size = Pt(11)
        srun.font.color.rgb = COLORS['secondary']


def add_bar_chart(slide, title, categories, values, left, top, width, height, color_idx=0):
    """Agrega un gráfico de barras real"""
    chart_data = CategoryChartData()
    chart_data.categories = categories
    chart_data.add_series('', values)
    
    x, y, cx, cy = Inches(left), Inches(top), Inches(width), Inches(height)
    chart = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_CLUSTERED, x, y, cx, cy, chart_data
    ).chart
    
    chart.has_legend = False
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(14)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
    return chart


def add_column_chart(slide, title, categories, values, left, top, width, height):
    """Agrega un gráfico de columnas real"""
    chart_data = CategoryChartData()
    chart_data.categories = categories
    chart_data.add_series('', values)
    
    x, y, cx, cy = Inches(left), Inches(top), Inches(width), Inches(height)
    chart = slide.shapes.add_chart(
        XL_CHART_TYPE.COLUMN_CLUSTERED, x, y, cx, cy, chart_data
    ).chart
    
    chart.has_legend = False
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(14)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
    return chart


def add_pie_chart(slide, title, categories, values, left, top, width, height):
    """Agrega un gráfico de torta real"""
    chart_data = CategoryChartData()
    chart_data.categories = categories
    chart_data.add_series('', values)
    
    x, y, cx, cy = Inches(left), Inches(top), Inches(width), Inches(height)
    chart = slide.shapes.add_chart(
        XL_CHART_TYPE.PIE, x, y, cx, cy, chart_data
    ).chart
    
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.RIGHT
    chart.has_title = True
    chart.chart_title.text_frame.text = title
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(14)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
    return chart


def generate_powerpoint(data, validation_report, project_name):
    """
    Genera la presentación PowerPoint con gráficos reales
    """
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    obj = data['quantitative_dashboard']['object_counts']
    copies = data['quantitative_dashboard']['copy_counts']
    scores = data['scores']
    
    # Slide 1: Portada
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, f"Tablero Ejecutivo DataStage", f"Proyecto {project_name}")
    
    bullets_box = slide.shapes.add_textbox(Inches(1.5), Inches(2.5), Inches(10.0), Inches(3.0))
    tf = bullets_box.text_frame
    tf.text = f"""• {obj['jobs']} jobs, {obj['sequences']} secuencias, {obj['table_definitions']} tablas
• {copies['jobs']} copias de jobs detectadas
• Complejidad promedio: {scores['jobs_summary']['complexity_avg']}
• Edad promedio de jobs: {validation_report['aging_analysis']['avg_age_days']} días
• {len(validation_report['object_type_distribution'])} tipos de jobs diferentes"""
    
    for paragraph in tf.paragraphs:
        paragraph.font.size = Pt(20)
        paragraph.space_before = Pt(12)
    
    # Slide 2: Inventario de objetos
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Inventario de Objetos", "Distribución general del entorno")
    
    categories = ['Jobs', 'Sequences', 'Tables', 'Routines']
    values = [obj['jobs'], obj['sequences'], obj['table_definitions'], obj.get('routines', 0)]
    add_column_chart(slide, "Cantidad de Objetos", categories, values, 0.8, 1.5, 5.5, 4.5)
    
    categories_copies = ['Jobs', 'Sequences', 'Tables']
    values_copies = [copies['jobs'], copies['sequences'], copies['table_definitions']]
    add_column_chart(slide, "Copias Detectadas", categories_copies, values_copies, 6.8, 1.5, 5.5, 4.5)
    
    # Slide 3: Análisis de Aging
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Análisis de Antigüedad (Aging)", "Distribución temporal de los jobs")
    
    aging_dist = validation_report['aging_analysis']['aging_distribution']
    aging_categories = []
    aging_values = []
    aging_labels = {
        'very_fresh': '< 3 meses',
        'fresh': '3-6 meses',
        'moderate': '6-12 meses',
        'old': '1-2 años',
        'very_old': '> 2 años'
    }
    
    for band in ['very_fresh', 'fresh', 'moderate', 'old', 'very_old']:
        if aging_dist.get(band, 0) > 0:
            aging_categories.append(aging_labels[band])
            aging_values.append(aging_dist[band])
    
    if aging_categories:
        add_pie_chart(slide, "Distribución por Antigüedad", aging_categories, aging_values, 1.5, 1.5, 10.0, 5.0)
    
    # Slide 4: Tipos de Jobs
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Distribución por Tipo de Job", "Análisis de object_type")
    
    obj_types = validation_report['object_type_distribution']
    type_categories = list(obj_types.keys())
    type_values = list(obj_types.values())
    
    if type_categories:
        add_bar_chart(slide, "Cantidad por Tipo", type_categories, type_values, 1.5, 1.5, 10.0, 5.0)
    
    # Slide 5: Top Jobs por Complejidad
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Top 5 Jobs por Complejidad", "Prioridades para revisión")
    
    top_jobs = scores['top_jobs_by_complexity'][:5]
    job_names = [j['job_name'][:20] for j in top_jobs]
    job_scores = [j['complexity_score'] for j in top_jobs]
    
    add_bar_chart(slide, "Score de Complejidad", job_names, job_scores, 1.0, 1.5, 11.0, 5.0)
    
    # Slide 6: Top Jobs por Costo Inferido
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Top 5 Jobs por Costo Inferido", "Objetos con mayor peso operativo")
    
    top_perf = scores['top_jobs_by_performance_inference'][:5]
    perf_names = [j['job_name'][:20] for j in top_perf]
    perf_scores = [j['performance_inference_score'] for j in top_perf]
    
    add_bar_chart(slide, "Score de Costo/Rendimiento", perf_names, perf_scores, 1.0, 1.5, 11.0, 5.0)
    
    # Slide 7: Patrones de Diseño
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Patrones de Diseño", "Análisis de tipos de stages utilizados")
    
    stage_patterns = validation_report.get('stage_patterns', {})
    pattern_categories = ['File I/O', 'Transformation', 'Database', 'Custom/Integration', 'Orchestration']
    pattern_values = [
        stage_patterns.get('file_io', 0),
        stage_patterns.get('transformation', 0),
        stage_patterns.get('database', 0),
        stage_patterns.get('custom_integration', 0),
        stage_patterns.get('orchestration', 0)
    ]
    
    if sum(pattern_values) > 0:
        add_column_chart(slide, "Distribución de Stages por Patrón", pattern_categories, pattern_values, 1.5, 1.5, 10.0, 4.0)
    
    # Descripción de patrones
    pattern_desc = slide.shapes.add_textbox(Inches(1.5), Inches(5.7), Inches(10.0), Inches(1.3))
    ptf = pattern_desc.text_frame
    ptf.text = """Patrones identificados:
• File I/O: SeqFile, HashedFile, FTP - Lectura/escritura de archivos
• Transformation: Transformer, Aggregator, Join, Lookup - Transformación de datos
• Database: ODBC, DB2, Oracle Connectors - Acceso a bases de datos
• Custom/Integration: CustomStage, SAP, ABAP - Integraciones personalizadas
• Orchestration: Container, Annotation - Orquestación y documentación"""
    
    for paragraph in ptf.paragraphs:
        paragraph.font.size = Pt(11)
        paragraph.space_after = Pt(3)
    
    # Slide 8: Fórmulas de Cálculo
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Fórmulas de Cálculo", "Metodología de análisis cuantitativo")
    
    formulas_box = slide.shapes.add_textbox(Inches(0.8), Inches(1.6), Inches(11.5), Inches(5.2))
    ftf = formulas_box.text_frame
    ftf.text = """Complejidad de Jobs:
job_complexity_score = stage_count × 4 + parameter_count × 0.35 + unique_stage_types × 6
                     + weighted_stage_cost × 3 + integration_complexity × 8

Componentes:
• stage_count: Cantidad de stages en el job
• parameter_count: Cantidad de parámetros configurables
• unique_stage_types: Diversidad de tipos de stages
• weighted_stage_cost: Costo ponderado de stages complejos
• integration_complexity: Complejidad de integraciones

Rangos de Complejidad:
• very_low: < 60  |  low: 60-100  |  medium: 100-200  |  high: 200-400  |  very_high: > 400

Costo/Rendimiento Inferido:
job_performance_score = stage_count × 3 + db_intensity × 10 + transform_intensity × 12
                      + file_intensity × 4 + params_per_stage × 1.5 + size_kb × 0.04

Componentes:
• db_intensity: Intensidad de operaciones de base de datos
• transform_intensity: Intensidad de transformaciones
• file_intensity: Intensidad de operaciones con archivos
• params_per_stage: Parámetros promedio por stage
• size_kb: Tamaño del job en KB

Rangos de Costo/Rendimiento:
• very_low: < 50  |  low: 50-100  |  medium: 100-200  |  high: 200-400  |  very_high: > 400

Antigüedad (Aging):
days_old = extraction_date - creation_timestamp
Bandas: Reciente (< 6m), Moderado (6-12m), Antiguo (1-2y), Muy Antiguo (> 2y)"""
    
    for paragraph in ftf.paragraphs:
        paragraph.font.size = Pt(10)
        paragraph.space_after = Pt(4)
    
    # Slide 9: Recomendaciones
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Recomendaciones", "Roadmap de modernización")
    
    rec_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.0), Inches(5.0))
    tf = rec_box.text_frame
    tf.text = f"""Quick Wins:
• Eliminar {copies['jobs']} copias de jobs detectadas
• Consolidar {copies['sequences']} copias de secuencias

Prioridad Alta:
• Revisar {len([j for j in top_jobs if j['complexity_band'] == 'very_high'])} jobs con complejidad muy alta
• Modernizar jobs con más de {validation_report['aging_analysis']['oldest_job_days']} días de antigüedad

Prioridad Media:
• Estandarizar tipos de jobs menos comunes
• Homologar conectores y estándares técnicos

Prioridad Estratégica:
• Racionalizar el portfolio DataStage completo
• Implementar gobierno de objetos y versionado"""
    
    for paragraph in tf.paragraphs:
        paragraph.font.size = Pt(16)
        paragraph.space_before = Pt(8)
    
    return prs


def process_project(input_json_path, output_dir, project_name):
    """
    Procesa un proyecto completo generando los 3 archivos de salida
    """
    print(f"\nProcesando proyecto: {project_name}")
    print(f"Leyendo: {input_json_path}")
    
    # Leer datos de entrada
    with open(input_json_path, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    # Generar validation report
    print("Generando validation_report.json...")
    validation_report = generate_validation_report(data, project_name)
    validation_path = output_dir / f"{project_name}_validation_report.json"
    with open(validation_path, 'w', encoding='utf-8') as f:
        json.dump(validation_report, f, indent=2, ensure_ascii=False)
    print(f"✓ Creado: {validation_path}")
    
    # Generar markdown dashboard
    print("Generando business_dashboard.md...")
    markdown = generate_markdown_dashboard(data, validation_report, project_name)
    md_path = output_dir / f"{project_name}_business_dashboard.md"
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(markdown)
    print(f"✓ Creado: {md_path}")
    
    # Generar PowerPoint
    print("Generando business_dashboard.pptx...")
    prs = generate_powerpoint(data, validation_report, project_name)
    pptx_path = output_dir / f"{project_name}_business_dashboard.pptx"
    prs.save(str(pptx_path))
    print(f"✓ Creado: {pptx_path}")
    
    print(f"✓ Proyecto {project_name} completado exitosamente")


def main():
    """Función principal"""
    # Configuración de rutas
    base_dir = Path("/Users/javi/Library/CloudStorage/OneDrive-IBM/_Documents/1_TEL/Proyectos/OSDE Datastage/BOB")
    output_dir = base_dir / "Portfolio_2"
    
    # Crear directorio de salida si no existe
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # Lista de proyectos a procesar con rutas completas
    projects = [
        ("actasafip_bkp_20260416", base_dir / "ActasAfip_BKP_20260416" / "actasafip_bkp_20260416_quantitative_dashboard.json"),
        ("dstage1_bkp_20260416", base_dir / "dstage1_BKP_20260416" / "dstage1_bkp_20260416_quantitative_dashboard.json"),
        ("dwcubocontable_bkp_20260416", base_dir / "DwCuboContable_BKP_20260416" / "dwcubocontable_bkp_20260416_quantitative_dashboard.json"),
        ("extracciones_bkp_20260416", base_dir / "Extracciones_BKP_20260416" / "extracciones_bkp_20260416_quantitative_dashboard.json"),
        ("proaccobranzas_bkp_20260416", base_dir / "ProacCobranzas_BKP_20260416" / "proaccobranzas_bkp_20260416_quantitative_dashboard.json"),
        ("promot_bkp_20260416", base_dir / "Promot_BKP_20260416" / "promot_bkp_20260416_quantitative_dashboard.json")
    ]
    
    print("=" * 80)
    print("Enhanced DataStage Dashboard Generator")
    print("=" * 80)
    
    for project_name, input_path in projects:
        if input_path.exists():
            try:
                process_project(input_path, output_dir, project_name)
            except Exception as e:
                print(f"✗ Error procesando {project_name}: {str(e)}")
        else:
            print(f"✗ Archivo no encontrado: {input_path}")
    
    print("\n" + "=" * 80)
    print("Proceso completado")
    print("=" * 80)


if __name__ == "__main__":
    main()

# Made with Bob
