"""
Portfolio Total Dashboard Generator
Genera un dashboard consolidado de todos los proyectos con métricas agregadas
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


# Colores corporativos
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


def load_all_projects(base_dir):
    """Carga todos los dashboards de proyectos individuales y sus inventarios"""
    projects_data = []
    
    project_folders = [
        ("actasafip_bkp_20260416", "ActasAfip_BKP_20260416"),
        ("dstage1_bkp_20260416", "dstage1_BKP_20260416"),
        ("dwcubocontable_bkp_20260416", "DwCuboContable_BKP_20260416"),
        ("extracciones_bkp_20260416", "Extracciones_BKP_20260416"),
        ("proaccobranzas_bkp_20260416", "ProacCobranzas_BKP_20260416"),
        ("promot_bkp_20260416", "Promot_BKP_20260416")
    ]
    
    for project_name, folder_name in project_folders:
        json_path = base_dir / folder_name / f"{project_name}_quantitative_dashboard.json"
        inventory_path = base_dir / folder_name / f"{project_name}_inventory.json"
        
        if json_path.exists():
            with open(json_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
                data['project_name'] = project_name
                data['project_label'] = project_name.replace('_bkp_20260416', '').replace('_', ' ').title()
                
                # Cargar también el inventory para acceder a jobs individuales
                if inventory_path.exists():
                    with open(inventory_path, 'r', encoding='utf-8') as inv_f:
                        inventory_data = json.load(inv_f)
                        data['inventory'] = inventory_data
                
                projects_data.append(data)
    
    return projects_data


def aggregate_portfolio_metrics(projects_data):
    """Agrega métricas de todos los proyectos"""
    portfolio = {
        'projects_analyzed': len(projects_data),
        'projects': [p['project_name'] for p in projects_data],
        'total_objects': {
            'jobs': 0,
            'sequences': 0,
            'table_definitions': 0,
            'data_quality_rules': 0,
            'routines': 0
        },
        'total_copies': {
            'jobs': 0,
            'sequences': 0,
            'table_definitions': 0,
            'data_quality_rules': 0,
            'routines': 0
        },
        'complexity_stats': {
            'avg': 0,
            'max': 0,
            'min': float('inf')
        },
        'performance_stats': {
            'avg': 0,
            'max': 0,
            'min': float('inf')
        },
        'aging_stats': {
            'total_jobs_analyzed': 0,
            'avg_age_days': 0,
            'distribution': {
                'very_old': 0,      # > 2 años - Muy Antiguo
                'old': 0,           # 1-2 años - Antiguo
                'moderate': 0,      # 6-12 meses - Moderado
                'recent': 0         # < 6 meses - Reciente
            }
        },
        'object_types': {},
        'stage_patterns': {
            'file_io': 0,           # SeqFile, HashedFile, ftp
            'transformation': 0,     # Transformer, Aggregator
            'database': 0,          # ODBC, DB2, Oracle
            'custom_integration': 0, # CustomStage, SAP
            'orchestration': 0      # Container, Annotation
        },
        'sap_analysis': {
            'total_jobs_with_sap': 0,
            'total_jobs_without_sap': 0,
            'by_project': [],
            'sap_patterns': {
                'file_io': 0,
                'transformation': 0,
                'database': 0,
                'custom_integration': 0,
                'orchestration': 0
            },
            'non_sap_patterns': {
                'file_io': 0,
                'transformation': 0,
                'database': 0,
                'custom_integration': 0,
                'orchestration': 0
            },
            'sap_patterns_by_project': [],
            'non_sap_patterns_by_project': []
        },
        'stage_patterns_by_project': [],
        'projects_detail': []
    }
    
    complexity_values = []
    performance_values = []
    total_age_days = 0
    total_jobs_with_age = 0
    
    for project in projects_data:
        # Agregar objetos
        obj_counts = project['quantitative_dashboard']['object_counts']
        for key in portfolio['total_objects']:
            portfolio['total_objects'][key] += obj_counts.get(key, 0)
        
        # Agregar copias
        copy_counts = project['quantitative_dashboard']['copy_counts']
        for key in portfolio['total_copies']:
            portfolio['total_copies'][key] += copy_counts.get(key, 0)
        
        # Complejidad y performance
        if 'scores' in project:
            scores = project['scores']
            complexity_values.append(scores['jobs_summary']['complexity_avg'])
            performance_values.append(scores['jobs_summary']['performance_avg'])
            
            if scores['jobs_summary']['complexity_max'] > portfolio['complexity_stats']['max']:
                portfolio['complexity_stats']['max'] = scores['jobs_summary']['complexity_max']
            if scores['jobs_summary']['complexity_avg'] < portfolio['complexity_stats']['min']:
                portfolio['complexity_stats']['min'] = scores['jobs_summary']['complexity_avg']
            
            if scores['jobs_summary']['performance_max'] > portfolio['performance_stats']['max']:
                portfolio['performance_stats']['max'] = scores['jobs_summary']['performance_max']
            if scores['jobs_summary']['performance_avg'] < portfolio['performance_stats']['min']:
                portfolio['performance_stats']['min'] = scores['jobs_summary']['performance_avg']
            
            # Analizar aging de TODOS los jobs usando el inventory completo
            # Fecha de extracción del ISX: 2026-04-16
            extraction_date = datetime(2026, 4, 16)
            
            # Iterar sobre TODOS los jobs del inventory en lugar de solo top_jobs_by_complexity
            if 'inventory' in project and 'objects' in project['inventory']:
                all_jobs = [obj for obj in project['inventory']['objects']
                           if obj.get('object_type') == 'server_job']
                
                for job in all_jobs:
                    # Priorizar creation_timestamp sobre modified
                    timestamp_field = job.get('creation_timestamp') or job.get('modified')
                    
                    if timestamp_field:
                        try:
                            # Parsear el timestamp (puede tener timezone o no)
                            if 'T' in timestamp_field:
                                # Formato ISO con posible timezone
                                ts_str = timestamp_field.split('.')[0]  # Remover microsegundos
                                if '+' in timestamp_field or '-' in timestamp_field.split('T')[1]:
                                    # Tiene timezone, remover para simplificar
                                    ts_str = timestamp_field.split('+')[0].split('-')[0] if '+' in timestamp_field else timestamp_field.rsplit('-', 1)[0]
                                creation_dt = datetime.fromisoformat(ts_str.replace('Z', ''))
                            else:
                                creation_dt = datetime.fromisoformat(timestamp_field.replace('Z', ''))
                            
                            # Calcular días desde creación hasta extracción del ISX
                            days_old = (extraction_date - creation_dt).days
                            total_age_days += days_old
                            total_jobs_with_age += 1
                            
                            # Clasificar en 4 bandas de tiempo (ajustadas para portfolio antiguo)
                            if days_old < 730:  # < 2 años
                                portfolio['aging_stats']['distribution']['recent'] += 1
                            elif days_old < 1095:  # 2-3 años
                                portfolio['aging_stats']['distribution']['moderate'] += 1
                            elif days_old < 1460:  # 3-4 años
                                portfolio['aging_stats']['distribution']['old'] += 1
                            else:  # > 4 años
                                portfolio['aging_stats']['distribution']['very_old'] += 1
                        except Exception as e:
                            # Si hay error parseando la fecha, continuar con el siguiente job
                            pass
                
                # Analizar patrones de diseño basados en stage_type_details
                if 'stage_type_details' in job:
                    stage_details = job['stage_type_details']
                    for stage_type, count in stage_details.items():
                        stage_lower = stage_type.lower()
                        # Clasificar por patrón
                        if any(x in stage_lower for x in ['seqfile', 'hashedfile', 'ftp', 'file']):
                            portfolio['stage_patterns']['file_io'] += count
                        elif any(x in stage_lower for x in ['transformer', 'aggregator', 'join', 'lookup', 'sort']):
                            portfolio['stage_patterns']['transformation'] += count
                        elif any(x in stage_lower for x in ['odbc', 'db2', 'oracle', 'connector', 'dsdb']):
                            portfolio['stage_patterns']['database'] += count
                        elif any(x in stage_lower for x in ['custom', 'abap', 'sap', 'drs']):
                            portfolio['stage_patterns']['custom_integration'] += count
                        elif any(x in stage_lower for x in ['container', 'annotation']):
                            portfolio['stage_patterns']['orchestration'] += count
        
        # Analizar jobs SAP y no-SAP usando inventory de jobs individuales
        # pero respetando el total de jobs del quantitative_dashboard
        sap_patterns_project = {
            'name': project['project_label'],
            'file_io': 0,
            'transformation': 0,
            'database': 0,
            'custom_integration': 0,
            'orchestration': 0
        }
        
        non_sap_patterns_project = {
            'name': project['project_label'],
            'file_io': 0,
            'transformation': 0,
            'database': 0,
            'custom_integration': 0,
            'orchestration': 0
        }
        
        jobs_with_sap = 0
        jobs_analyzed = 0
        total_jobs = obj_counts.get('jobs', 0)
        
        # Función auxiliar para clasificar stage type en patrón
        def classify_stage_pattern(stage_type):
            stage_lower = stage_type.lower()
            if any(x in stage_lower for x in ['seqfile', 'hashedfile', 'ftp', 'file']):
                return 'file_io'
            elif any(x in stage_lower for x in ['transformer', 'aggregator', 'join', 'lookup', 'sort']):
                return 'transformation'
            elif any(x in stage_lower for x in ['odbc', 'db2', 'oracle', 'connector', 'dsdb']):
                return 'database'
            elif any(x in stage_lower for x in ['custom', 'abap', 'sap', 'drs']):
                return 'custom_integration'
            elif any(x in stage_lower for x in ['container', 'annotation']):
                return 'orchestration'
            return None
        
        # Función auxiliar para determinar si un stage es SAP
        def is_sap_stage(stage_type):
            stage_lower = stage_type.lower()
            return any(x in stage_lower for x in ['sap', 'abap', 'bapi', 'idoc', 'rfc', 'r3', 'r/3'])
        
        # Iterar sobre jobs individuales del inventory
        if 'inventory' in project and 'objects' in project['inventory']:
            jobs = [obj for obj in project['inventory']['objects']
                   if obj.get('object_type') == 'server_job' and obj.get('stage_types')]
            
            for job in jobs:
                stage_types = job.get('stage_types', {})
                jobs_analyzed += 1
                
                # Determinar si el job contiene algún stage SAP
                has_sap = any(is_sap_stage(st) for st in stage_types.keys())
                
                # Identificar qué patrones contiene este job
                job_patterns = set()
                for stage_type in stage_types.keys():
                    pattern = classify_stage_pattern(stage_type)
                    if pattern:
                        job_patterns.add(pattern)
                
                # Contar el job en la categoría correspondiente (SAP o no-SAP)
                if has_sap:
                    jobs_with_sap += 1
                    # Incrementar contadores de patrones para jobs SAP
                    for pattern in job_patterns:
                        sap_patterns_project[pattern] += 1
                        portfolio['sap_analysis']['sap_patterns'][pattern] += 1
                else:
                    # Incrementar contadores de patrones para jobs no-SAP
                    for pattern in job_patterns:
                        non_sap_patterns_project[pattern] += 1
                        portfolio['sap_analysis']['non_sap_patterns'][pattern] += 1
        
        # Los jobs sin stage_types se asumen como jobs sin SAP
        jobs_without_sap = total_jobs - jobs_with_sap
        
        portfolio['sap_analysis']['total_jobs_with_sap'] += jobs_with_sap
        portfolio['sap_analysis']['total_jobs_without_sap'] += jobs_without_sap
        portfolio['sap_analysis']['by_project'].append({
            'name': project['project_label'],
            'jobs_with_sap': jobs_with_sap,
            'jobs_without_sap': jobs_without_sap,
            'total_jobs': total_jobs
        })
        portfolio['sap_analysis']['sap_patterns_by_project'].append(sap_patterns_project)
        portfolio['sap_analysis']['non_sap_patterns_by_project'].append(non_sap_patterns_project)
        
        # Calcular patrones por proyecto usando top_stage_types
        project_patterns = {
            'name': project['project_label'],
            'file_io': 0,
            'transformation': 0,
            'database': 0,
            'custom_integration': 0,
            'orchestration': 0
        }
        
        if 'jobs' in project['quantitative_dashboard'] and 'top_stage_types' in project['quantitative_dashboard']['jobs']:
            top_stage_types = project['quantitative_dashboard']['jobs']['top_stage_types']
            for stage_type, count in top_stage_types.items():
                stage_lower = stage_type.lower()
                if any(x in stage_lower for x in ['seqfile', 'hashedfile', 'ftp', 'file']):
                    project_patterns['file_io'] += count
                elif any(x in stage_lower for x in ['transformer', 'aggregator', 'join', 'lookup', 'sort']):
                    project_patterns['transformation'] += count
                elif any(x in stage_lower for x in ['odbc', 'db2', 'oracle', 'connector', 'dsdb']):
                    project_patterns['database'] += count
                elif any(x in stage_lower for x in ['custom', 'abap', 'sap', 'drs']):
                    project_patterns['custom_integration'] += count
                elif any(x in stage_lower for x in ['container', 'annotation']):
                    project_patterns['orchestration'] += count
        
        portfolio['stage_patterns_by_project'].append(project_patterns)
        
        # Contar TODOS los tipos de objetos del inventory para el Slide 6
        if 'inventory' in project and 'objects' in project['inventory']:
            for obj in project['inventory']['objects']:
                obj_type = obj.get('object_type', 'unknown')
                portfolio['object_types'][obj_type] = portfolio['object_types'].get(obj_type, 0) + 1
        
        # Detalle por proyecto
        portfolio['projects_detail'].append({
            'name': project['project_label'],
            'jobs': obj_counts.get('jobs', 0),
            'sequences': obj_counts.get('sequences', 0),
            'complexity_avg': project['scores']['jobs_summary']['complexity_avg'] if 'scores' in project else 0,
            'performance_avg': project['scores']['jobs_summary']['performance_avg'] if 'scores' in project else 0
        })
    
    # Calcular promedios
    if complexity_values:
        portfolio['complexity_stats']['avg'] = round(sum(complexity_values) / len(complexity_values), 2)
    if performance_values:
        portfolio['performance_stats']['avg'] = round(sum(performance_values) / len(performance_values), 2)
    if total_jobs_with_age > 0:
        portfolio['aging_stats']['avg_age_days'] = round(total_age_days / total_jobs_with_age, 2)
        portfolio['aging_stats']['total_jobs_analyzed'] = total_jobs_with_age
    
    # Calcular costo/rendimiento promedio del portfolio
    cost_performance_values = []
    for project in projects_data:
        if 'scores' in project and 'jobs_summary' in project['scores']:
            complexity = project['scores']['jobs_summary']['complexity_avg']
            performance = project['scores']['jobs_summary']['performance_avg']
            if performance > 0:  # Evitar división por cero
                cost_performance = round(complexity / performance, 2)
                cost_performance_values.append(cost_performance)
    
    if cost_performance_values:
        portfolio['cost_performance_avg'] = round(sum(cost_performance_values) / len(cost_performance_values), 2)
    else:
        portfolio['cost_performance_avg'] = 0
    
    return portfolio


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


def add_bar_chart(slide, title, categories, values, left, top, width, height):
    """Agrega un gráfico de barras"""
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
    """Agrega un gráfico de columnas"""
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
    """Agrega un gráfico de torta"""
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


def add_summary_table(slide, data_rows, left, top, width, height):
    """Agrega una tabla con métricas del resumen ejecutivo"""
    rows = len(data_rows) + 1  # +1 para header
    cols = 2
    
    table = slide.shapes.add_table(rows, cols, Inches(left), Inches(top),
                                   Inches(width), Inches(height)).table
    
    # Header
    table.cell(0, 0).text = "Métrica"
    table.cell(0, 1).text = "Valor"
    
    # Estilo del header
    for col_idx in range(cols):
        cell = table.cell(0, col_idx)
        cell.fill.solid()
        cell.fill.fore_color.rgb = COLORS['primary']
        for paragraph in cell.text_frame.paragraphs:
            paragraph.font.size = Pt(14)
            paragraph.font.bold = True
            paragraph.font.color.rgb = RGBColor(255, 255, 255)
            paragraph.alignment = PP_ALIGN.CENTER
    
    # Datos
    for row_idx, (metric, value) in enumerate(data_rows, start=1):
        table.cell(row_idx, 0).text = metric
        table.cell(row_idx, 1).text = str(value)
        
        # Estilo de las celdas
        for col_idx in range(cols):
            cell = table.cell(row_idx, col_idx)
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.size = Pt(13)
                paragraph.font.color.rgb = COLORS['text']
                if col_idx == 0:
                    paragraph.font.bold = True
                else:
                    paragraph.alignment = PP_ALIGN.CENTER
        
        # Alternar color de fondo
        if row_idx % 2 == 0:
            for col_idx in range(cols):
                cell = table.cell(row_idx, col_idx)
                cell.fill.solid()
                cell.fill.fore_color.rgb = COLORS['bg_alt']
    
    return table


def generate_portfolio_pptx(portfolio):
    """Genera la presentación del portfolio completo"""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)
    
    # Slide 1: Portada del Portfolio
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Portfolio DataStage OSDE", "Análisis Consolidado de Todos los Proyectos")
    
    # Título de la tabla
    subtitle_box = slide.shapes.add_textbox(Inches(1.5), Inches(1.6), Inches(10.0), Inches(0.4))
    stf = subtitle_box.text_frame
    sp = stf.paragraphs[0]
    srun = sp.add_run()
    srun.text = "Resumen Ejecutivo del Portfolio"
    srun.font.size = Pt(20)
    srun.font.bold = True
    srun.font.color.rgb = COLORS['secondary']
    
    # Tabla con métricas clave
    summary_data = [
        ("Proyectos Analizados", portfolio['projects_analyzed']),
        ("Total de Jobs", portfolio['total_objects']['jobs']),
        ("Total de Secuencias", portfolio['total_objects']['sequences']),
        ("Copias de Jobs Detectadas", portfolio['total_copies']['jobs']),
        ("Copias de Secuencias Detectadas", portfolio['total_copies']['sequences']),
        ("Complejidad Promedio", f"{portfolio['complexity_stats']['avg']}"),
        ("Edad Promedio de Jobs", f"{portfolio['aging_stats']['avg_age_days']} días"),
        ("Ratio Complejidad/Rendimiento", f"{portfolio['cost_performance_avg']}")
    ]
    
    add_summary_table(slide, summary_data, 2.0, 2.2, 9.0, 4.0)
    
    # Cuadro de texto con descripciones de métricas
    desc_box = slide.shapes.add_textbox(Inches(1.5), Inches(6.3), Inches(10.0), Inches(1.0))
    dtf = desc_box.text_frame
    dtf.word_wrap = True
    dtf.text = """Proyectos Analizados: Cantidad de proyectos DataStage incluidos en el análisis consolidado del portfolio.
Total de Jobs: Suma de todos los jobs originales (sin copias) identificados en los 6 proyectos analizados.
Total de Secuencias: Suma de todas las secuencias de orquestación encontradas en el portfolio completo.
Copias de Jobs Detectadas: Jobs duplicados o con nombres similares que representan oportunidades de consolidación.
Copias de Secuencias Detectadas: Secuencias duplicadas que pueden consolidarse para reducir mantenimiento.
Complejidad Promedio: Score calculado considerando stages, parámetros, tipos de stages y complejidad de integración.
Edad Promedio de Jobs: Días desde última modificación hasta extracción del ISX (16/04/2026).
Costo/Rendimiento Promedio: Ratio promedio de complejidad/performance de los proyectos. Valores más bajos indican mejor eficiencia (menor complejidad relativa al rendimiento). Rango típico: 0.5-2.0 (óptimo <1.0)."""
    
    for paragraph in dtf.paragraphs:
        paragraph.font.size = Pt(12)
        paragraph.font.color.rgb = COLORS['secondary']
        paragraph.space_after = Pt(4)
    
    # Slide 2: Inventario Total del Portfolio
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Inventario Total del Portfolio", "Objetos y copias en todos los proyectos")
    
    # Usar las mismas categorías y escala para ambos gráficos
    common_categories = ['Jobs', 'Sequences', 'Tables', 'Routines']
    obj_values = [
        portfolio['total_objects']['jobs'],
        portfolio['total_objects']['sequences'],
        portfolio['total_objects']['table_definitions'],
        portfolio['total_objects']['routines']
    ]
    copy_values = [
        portfolio['total_copies']['jobs'],
        portfolio['total_copies']['sequences'],
        portfolio['total_copies']['table_definitions'],
        portfolio['total_copies'].get('routines', 0)  # Agregar rutinas aunque sea 0
    ]
    
    add_column_chart(slide, "Total de Objetos", common_categories, obj_values, 0.8, 1.5, 5.5, 4.5)
    add_column_chart(slide, "Total de Copias", common_categories, copy_values, 6.8, 1.5, 5.5, 4.5)
    
    # Slide 3: Análisis de Distribución y Complejidad por Proyecto (unificado)
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Análisis de Distribución y Complejidad por Proyecto", "Comparativa entre proyectos")
    
    project_names = [p['name'] for p in portfolio['projects_detail']]
    project_jobs = [p['jobs'] for p in portfolio['projects_detail']]
    project_complexity = [p['complexity_avg'] for p in portfolio['projects_detail']]
    project_performance = [p['performance_avg'] for p in portfolio['projects_detail']]
    
    # Gráfico superior izquierdo: Jobs por Proyecto
    add_bar_chart(slide, "Jobs por Proyecto", project_names, project_jobs, 0.8, 1.5, 5.5, 2.3)
    
    # Gráfico superior derecho: Complejidad Promedio
    add_bar_chart(slide, "Complejidad Promedio", project_names, project_complexity, 6.8, 1.5, 5.5, 2.3)
    
    # Gráfico inferior centrado: Costo/Rendimiento Promedio
    add_bar_chart(slide, "Costo/Rendimiento Promedio por Proyecto", project_names, project_performance, 3.5, 4.0, 6.0, 2.3)
    
    # Slide 4: Análisis de Integración SAP por Proyecto
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    
    # Calcular totales de jobs SAP y no-SAP
    total_sap_jobs = portfolio['sap_analysis']['total_jobs_with_sap']
    total_non_sap_jobs = portfolio['sap_analysis']['total_jobs_without_sap']
    
    add_title_slide(slide, "Análisis de Integración SAP por Proyecto",
                   f"Total: {total_sap_jobs} jobs con SAP | {total_non_sap_jobs} jobs sin SAP")
    
    # Preparar datos para gráfico de barras apiladas
    sap_projects = [p['name'] for p in portfolio['sap_analysis']['by_project']]
    sap_with = [p['jobs_with_sap'] for p in portfolio['sap_analysis']['by_project']]
    sap_without = [p['jobs_without_sap'] for p in portfolio['sap_analysis']['by_project']]
    
    # Crear gráfico de barras apiladas horizontales
    chart_data = CategoryChartData()
    chart_data.categories = sap_projects
    chart_data.add_series('Jobs con SAP', sap_with)
    chart_data.add_series('Jobs sin SAP', sap_without)
    
    x, y, cx, cy = Inches(1.5), Inches(1.8), Inches(10.0), Inches(4.5)
    graphic_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_STACKED, x, y, cx, cy, chart_data
    )
    chart = graphic_frame.chart
    
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.has_title = True
    chart.chart_title.text_frame.text = "Distribución de Jobs por Proyecto"
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(16)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
    # Agregar descripción
    desc_box = slide.shapes.add_textbox(Inches(1.5), Inches(6.5), Inches(10.0), Inches(0.8))
    dtf = desc_box.text_frame
    dtf.text = f"""Análisis de integración SAP: Se identificaron {total_sap_jobs} jobs que contienen stages relacionados con SAP (SAP, ABAP, BAPI, IDoc, RFC) y {total_non_sap_jobs} jobs que no tienen integración SAP. Este análisis permite identificar la dependencia de cada proyecto con sistemas SAP y planificar estrategias de modernización específicas."""
    
    for paragraph in dtf.paragraphs:
        paragraph.font.size = Pt(11)
        paragraph.font.color.rgb = COLORS['secondary']
    
    # Slide 5: Aging del Portfolio
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Análisis de Antigüedad del Portfolio",
                   f"{portfolio['aging_stats']['total_jobs_analyzed']} jobs analizados - Desde última modificación hasta extracción ISX (16/04/2026)")
    
    # 4 bandas de tiempo ordenadas de más antiguo a más reciente (ajustadas para portfolio antiguo)
    aging_bands_ordered = [
        ('very_old', 'Muy Antiguo (> 4 años)'),
        ('old', 'Antiguo (3-4 años)'),
        ('moderate', 'Moderado (2-3 años)'),
        ('recent', 'Reciente (< 2 años)')
    ]
    
    aging_categories = []
    aging_values = []
    for band, label in aging_bands_ordered:
        count = portfolio['aging_stats']['distribution'][band]
        if count > 0:
            aging_categories.append(label)
            aging_values.append(count)
    
    if aging_categories:
        add_pie_chart(slide, f"Distribución por Antigüedad (Promedio: {portfolio['aging_stats']['avg_age_days']} días)",
                     aging_categories, aging_values, 1.5, 1.5, 10.0, 5.0)
    
    # Slide 6: Tipos de Jobs con Originales vs Copias
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Distribución por Tipo de Objeto", "Originales vs Copias detectadas")
    
    # Mapeo de tipos de objetos a las claves en object_counts y copy_counts
    # Solo incluimos los tipos que realmente existen en el portfolio
    type_mapping = {
        'server_job': ('jobs', 'jobs'),
        'sequence_job': ('sequences', 'sequences'),
        'table_definition': ('table_definitions', 'table_definitions'),
        'routine': ('routines', 'routines'),
        'data_quality_rule': ('data_quality_rules', 'data_quality_rules')
    }
    
    # Definir tipos de objetos DataStage a mostrar
    # Primero los que existen en el portfolio, luego los que no (con 0)
    all_datastage_types = [
        # Tipos que existen en el portfolio
        'server_job',
        'sequence_job',
        'table_definition',
        'routine',
        'data_quality_rule',
        # Tipos que no existen (se mostrarán con 0)
        'parallel_job',
        'server_shared_container',
        'parallel_shared_container',
        'local_container',
        'transform',
        'stage_type',
        'parameter_set',
        'data_connection'
    ]
    
    # Preparar datos para gráfico de barras apiladas
    type_categories = []
    originals_values = []
    copies_values = []
    
    obj_counts = portfolio['total_objects']
    copy_counts = portfolio['total_copies']
    
    for obj_type in all_datastage_types:
        # Obtener las claves correspondientes en object_counts y copy_counts
        count_key, copy_key = type_mapping.get(obj_type, (None, None))
        
        if count_key and copy_key:
            # Usar los valores de object_counts y copy_counts
            originals = obj_counts.get(count_key, 0)
            copies = copy_counts.get(copy_key, 0)
        else:
            # Para tipos sin mapeo, verificar si existe en object_types
            total_count = portfolio['object_types'].get(obj_type, 0)
            originals = total_count
            copies = 0
        
        type_categories.append(obj_type)
        originals_values.append(originals)
        copies_values.append(copies)
    
    # Crear gráfico de barras apiladas horizontales
    chart_data = CategoryChartData()
    chart_data.categories = type_categories
    chart_data.add_series('Originales', originals_values)
    chart_data.add_series('Copias', copies_values)
    
    x, y, cx, cy = Inches(1.5), Inches(1.8), Inches(10.0), Inches(4.8)
    graphic_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_STACKED, x, y, cx, cy, chart_data
    )
    chart = graphic_frame.chart
    
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.BOTTOM
    chart.has_title = True
    chart.chart_title.text_frame.text = "Distribución de Objetos DataStage: Originales vs Copias"
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(14)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
    # Agregar descripción
    desc_box = slide.shapes.add_textbox(Inches(1.5), Inches(6.8), Inches(10.0), Inches(0.6))
    dtf = desc_box.text_frame
    dtf.text = f"""Este gráfico muestra la distribución de todos los tipos de objetos DataStage en el portfolio, diferenciando entre objetos originales y copias detectadas. Las copias representan oportunidades de consolidación y reducción de mantenimiento."""
    
    for paragraph in dtf.paragraphs:
        paragraph.font.size = Pt(11)
        paragraph.font.color.rgb = COLORS['secondary']
    
    # Slide 7: Métricas Consolidadas
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Métricas Consolidadas del Portfolio", "Resumen de indicadores clave")
    
    metrics_box = slide.shapes.add_textbox(Inches(1.5), Inches(1.8), Inches(10.0), Inches(4.5))
    tf = metrics_box.text_frame
    tf.text = f"""Complejidad:
• Promedio: {portfolio['complexity_stats']['avg']}
• Máxima: {portfolio['complexity_stats']['max']}
• Mínima: {portfolio['complexity_stats']['min']}

Costo/Rendimiento:
• Promedio: {portfolio['performance_stats']['avg']}
• Máximo: {portfolio['performance_stats']['max']}
• Mínimo: {portfolio['performance_stats']['min']}

Oportunidades de Mejora:
• {portfolio['total_copies']['jobs']} copias de jobs a consolidar
• {portfolio['total_copies']['sequences']} copias de secuencias a consolidar
• {portfolio['aging_stats']['distribution']['old'] + portfolio['aging_stats']['distribution']['very_old']} jobs antiguos (> 1 año) a modernizar
• {portfolio['projects_analyzed']} proyectos para estandarización"""
    
    for paragraph in tf.paragraphs:
        paragraph.font.size = Pt(16)
        paragraph.space_before = Pt(8)
    
    # Slide 8: Patrones de Diseño por Proyecto
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Patrones de Diseño por Proyecto", "Distribución de stages por patrón y proyecto")
    
    # Preparar datos para gráfico apilado
    project_names = [p['name'] for p in portfolio['stage_patterns_by_project']]
    
    # Crear gráfico de barras apiladas
    chart_data = CategoryChartData()
    chart_data.categories = project_names
    chart_data.add_series('File I/O', [p['file_io'] for p in portfolio['stage_patterns_by_project']])
    chart_data.add_series('Transformation', [p['transformation'] for p in portfolio['stage_patterns_by_project']])
    chart_data.add_series('Database', [p['database'] for p in portfolio['stage_patterns_by_project']])
    chart_data.add_series('Custom/Integration', [p['custom_integration'] for p in portfolio['stage_patterns_by_project']])
    chart_data.add_series('Orchestration', [p['orchestration'] for p in portfolio['stage_patterns_by_project']])
    
    x, y, cx, cy = Inches(1.5), Inches(1.8), Inches(10.0), Inches(3.5)
    graphic_frame = slide.shapes.add_chart(
        XL_CHART_TYPE.BAR_STACKED, x, y, cx, cy, chart_data
    )
    chart = graphic_frame.chart
    
    chart.has_legend = True
    chart.legend.position = XL_LEGEND_POSITION.RIGHT
    chart.has_title = True
    chart.chart_title.text_frame.text = "Cantidad de Stages por Patrón y Proyecto"
    chart.chart_title.text_frame.paragraphs[0].font.size = Pt(14)
    chart.chart_title.text_frame.paragraphs[0].font.bold = True
    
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
    
    # Slide 9: Fórmulas de Cálculo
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
days_old = extraction_date (16/04/2026) - creation_timestamp
Bandas: Reciente (< 2 años), Moderado (2-3 años), Antiguo (3-4 años), Muy Antiguo (> 4 años)"""
    
    for paragraph in ftf.paragraphs:
        paragraph.font.size = Pt(10)
        paragraph.space_after = Pt(4)
    
    # Slide 10: Recomendaciones del Portfolio
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    add_title_slide(slide, "Recomendaciones Estratégicas", "Roadmap de modernización del portfolio")
    
    rec_box = slide.shapes.add_textbox(Inches(1.0), Inches(1.8), Inches(11.0), Inches(5.0))
    tf = rec_box.text_frame
    tf.text = f"""Quick Wins (0-3 meses):
• Eliminar {portfolio['total_copies']['jobs']} copias de jobs y {portfolio['total_copies']['sequences']} copias de secuencias
• Documentar {portfolio['aging_stats']['distribution']['very_old']} jobs críticos muy antiguos (> 4 años)

Prioridad Alta (3-6 meses):
• Modernizar jobs con complejidad > {portfolio['complexity_stats']['avg']}
• Refactorizar jobs con más de 1 año de antigüedad
• Estandarizar tipos de jobs menos comunes

Prioridad Media (6-12 meses):
• Consolidar {portfolio['projects_analyzed']} proyectos bajo estándares comunes
• Implementar gobierno de objetos y versionado
• Optimizar jobs con alto costo de rendimiento

Prioridad Estratégica (12+ meses):
• Migración a plataformas modernas de integración
• Automatización de pipelines ETL
• Implementación de DataOps y CI/CD"""
    
    for paragraph in tf.paragraphs:
        paragraph.font.size = Pt(14)
        paragraph.space_before = Pt(6)
    
    return prs


def append_project_slides(prs, base_dir):
    """
    Agrega los slides 1, 5, 6 y 7 de cada proyecto individual al final del portfolio
    
    Args:
        prs: Presentación del portfolio
        base_dir: Directorio base donde están los proyectos
    """
    project_files = [
        ("actasafip_bkp_20260416", "ActasAfip"),
        ("dstage1_bkp_20260416", "Dstage1"),
        ("dwcubocontable_bkp_20260416", "DwCuboContable"),
        ("extracciones_bkp_20260416", "Extracciones"),
        ("proaccobranzas_bkp_20260416", "ProacCobranzas"),
        ("promot_bkp_20260416", "Promot")
    ]
    
    portfolio_dir = base_dir / "Portfolio_2"
    
    for project_name, display_name in project_files:
        pptx_path = portfolio_dir / f"{project_name}_business_dashboard.pptx"
        
        if not pptx_path.exists():
            print(f"  ⚠ No se encontró: {pptx_path}")
            continue
        
        # Cargar la presentación del proyecto
        project_prs = Presentation(str(pptx_path))
        
        # Slides a copiar: índices 0 (slide 1), 4 (slide 5), 5 (slide 6), 6 (slide 7)
        slides_to_copy = [0, 4, 5, 6]
        
        print(f"  • Copiando slides de {display_name}...")
        
        for slide_idx in slides_to_copy:
            if slide_idx < len(project_prs.slides):
                source_slide = project_prs.slides[slide_idx]
                
                # Crear un nuevo slide en blanco en el portfolio
                blank_layout = prs.slide_layouts[6]  # Layout en blanco
                new_slide = prs.slides.add_slide(blank_layout)
                
                # Copiar todas las shapes del slide original
                for shape in source_slide.shapes:
                    el = shape.element
                    newel = el.__class__(el)
                    new_slide.shapes._spTree.insert_element_before(newel, 'p:extLst')
        
        print(f"    ✓ {len(slides_to_copy)} slides copiados de {display_name}")
    
    return prs


def generate_portfolio_json(portfolio):
    """Genera el JSON consolidado del portfolio"""
    return {
        "portfolio_summary": {
            "projects_analyzed": portfolio['projects_analyzed'],
            "projects": portfolio['projects'],
            "generation_timestamp": datetime.now().isoformat()
        },
        "quantitative_dashboard": {
            "object_counts": portfolio['total_objects'],
            "copy_counts": portfolio['total_copies']
        },
        "scores": {
            "complexity_stats": portfolio['complexity_stats'],
            "performance_stats": portfolio['performance_stats']
        },
        "aging_analysis": portfolio['aging_stats'],
        "object_type_distribution": portfolio['object_types'],
        "projects_detail": portfolio['projects_detail']
    }


def generate_portfolio_markdown(portfolio):
    """Genera el Markdown consolidado del portfolio"""
    md = f"""# Portfolio DataStage OSDE - Dashboard Total

## Resumen Ejecutivo

Este documento presenta el análisis consolidado de **{portfolio['projects_analyzed']} proyectos DataStage** del portfolio OSDE.

### Proyectos Analizados
"""
    for i, project in enumerate(portfolio['projects'], 1):
        md += f"{i}. {project.replace('_bkp_20260416', '').replace('_', ' ').title()}\n"
    
    md += f"""
## Inventario Total del Portfolio

| Tipo de Objeto | Cantidad Total | Copias Detectadas |
| --- | --- | --- |
| Jobs | {portfolio['total_objects']['jobs']} | {portfolio['total_copies']['jobs']} |
| Secuencias | {portfolio['total_objects']['sequences']} | {portfolio['total_copies']['sequences']} |
| Table Definitions | {portfolio['total_objects']['table_definitions']} | {portfolio['total_copies']['table_definitions']} |
| Rutinas | {portfolio['total_objects']['routines']} | {portfolio['total_copies']['routines']} |

## Métricas de Complejidad

| Métrica | Valor |
| --- | --- |
| Complejidad Promedio | {portfolio['complexity_stats']['avg']} |
| Complejidad Máxima | {portfolio['complexity_stats']['max']} |
| Complejidad Mínima | {portfolio['complexity_stats']['min']} |
| Costo/Rendimiento Promedio | {portfolio['performance_stats']['avg']} |
| Costo/Rendimiento Máximo | {portfolio['performance_stats']['max']} |

## Análisis de Antigüedad (Aging)

- **Jobs analizados**: {portfolio['aging_stats']['total_jobs_analyzed']}
- **Edad promedio**: {portfolio['aging_stats']['avg_age_days']} días (desde última modificación hasta extracción ISX 16/04/2026)

### Distribución por Banda de Antigüedad (4 bandas - de más antiguo a más reciente)

| Banda | Cantidad | Descripción |
| --- | --- | --- |
| Muy Antiguo | {portfolio['aging_stats']['distribution']['very_old']} | > 2 años |
| Antiguo | {portfolio['aging_stats']['distribution']['old']} | 1-2 años |
| Moderado | {portfolio['aging_stats']['distribution']['moderate']} | 6-12 meses |
| Reciente | {portfolio['aging_stats']['distribution']['recent']} | < 6 meses |

## Distribución por Tipo de Job

| Tipo | Cantidad |
| --- | --- |
"""
    for obj_type, count in portfolio['object_types'].items():
        md += f"| {obj_type} | {count} |\n"
    
    md += f"""
## Detalle por Proyecto

| Proyecto | Jobs | Secuencias | Complejidad Avg | Costo Avg |
| --- | --- | --- | --- | --- |
"""
    for project in portfolio['projects_detail']:
        md += f"| {project['name']} | {project['jobs']} | {project['sequences']} | {project['complexity_avg']} | {project['performance_avg']} |\n"
    
    md += f"""
## Recomendaciones Estratégicas

### Quick Wins (0-3 meses)
- Eliminar {portfolio['total_copies']['jobs']} copias de jobs detectadas
- Consolidar {portfolio['total_copies']['sequences']} copias de secuencias
- Documentar jobs críticos muy antiguos

### Prioridad Alta (3-6 meses)
- Modernizar jobs con complejidad superior al promedio ({portfolio['complexity_stats']['avg']})
- Refactorizar {portfolio['aging_stats']['distribution']['old'] + portfolio['aging_stats']['distribution']['very_old']} jobs con más de 1 año
- Estandarizar tipos de jobs menos comunes

### Prioridad Media (6-12 meses)
- Consolidar {portfolio['projects_analyzed']} proyectos bajo estándares comunes
- Implementar gobierno de objetos y versionado
- Optimizar jobs con alto costo de rendimiento

### Prioridad Estratégica (12+ meses)
- Migración a plataformas modernas de integración
- Automatización de pipelines ETL
- Implementación de DataOps y CI/CD

---
**Generado**: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
"""
    
    return md


def main():
    """Función principal"""
    print("=" * 80)
    print("Portfolio Total Dashboard Generator")
    print("=" * 80)
    
    base_dir = Path("/Users/javi/Library/CloudStorage/OneDrive-IBM/_Documents/1_TEL/Proyectos/OSDE Datastage/BOB")
    output_dir = base_dir / "Portfolio_2"
    
    print("\nCargando datos de todos los proyectos...")
    projects_data = load_all_projects(base_dir)
    print(f"✓ {len(projects_data)} proyectos cargados")
    
    print("\nAgregando métricas del portfolio...")
    portfolio = aggregate_portfolio_metrics(projects_data)
    print(f"✓ Métricas agregadas")
    
    # Generar JSON
    print("\nGenerando portfolio_business_dashboard_total.json...")
    portfolio_json = generate_portfolio_json(portfolio)
    json_path = output_dir / "portfolio_business_dashboard_total.json"
    with open(json_path, 'w', encoding='utf-8') as f:
        json.dump(portfolio_json, f, indent=2, ensure_ascii=False)
    print(f"✓ Creado: {json_path}")
    
    # Generar Markdown
    print("\nGenerando portfolio_business_dashboard_total.md...")
    markdown = generate_portfolio_markdown(portfolio)
    md_path = output_dir / "portfolio_business_dashboard_total.md"
    with open(md_path, 'w', encoding='utf-8') as f:
        f.write(markdown)
    print(f"✓ Creado: {md_path}")
    
    # Generar PowerPoint
    print("\nGenerando portfolio_business_dashboard_total.pptx...")
    prs = generate_portfolio_pptx(portfolio)
    pptx_path = output_dir / "portfolio_business_dashboard_total.pptx"
    prs.save(str(pptx_path))
    print(f"✓ Creado: {pptx_path}")
    
    print("\n" + "=" * 80)
    print("Portfolio Total completado exitosamente")
    print("=" * 80)
    print(f"\nResumen:")
    print(f"  • Proyectos analizados: {portfolio['projects_analyzed']}")
    print(f"  • Total de jobs: {portfolio['total_objects']['jobs']}")
    print(f"  • Copias detectadas: {portfolio['total_copies']['jobs']}")
    print(f"  • Complejidad promedio: {portfolio['complexity_stats']['avg']}")
    print(f"  • Edad promedio: {portfolio['aging_stats']['avg_age_days']} días")


if __name__ == "__main__":
    main()

# Made with Bob
