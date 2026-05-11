"""
Script para analizar y clasificar todas las rutinas del portfolio DataStage
Genera un CSV con clasificación detallada de las 750 rutinas
"""

import json
import csv
from pathlib import Path
from datetime import datetime
from collections import Counter

# Directorio base con los proyectos
BASE_DIR = Path(__file__).parent.parent

# Proyectos a analizar
PROJECTS = [
    ("ActasAfip_BKP_20260416", "ActasAfip"),
    ("dstage1_BKP_20260416", "Dstage1"),
    ("DwCuboContable_BKP_20260416", "DwCuboContable"),
    ("Extracciones_BKP_20260416", "Extracciones"),
    ("ProacCobranzas_BKP_20260416", "ProacCobranzas"),
    ("Promot_BKP_20260416", "Promot")
]

# Fecha de referencia para cálculo de antigüedad
REFERENCE_DATE = datetime(2026, 4, 16)


def classify_by_purpose(routine_name, category):
    """Clasifica la rutina por propósito y reusabilidad"""
    name_upper = routine_name.upper()
    
    # Framework/Librería
    if any(prefix in name_upper for prefix in ['GLB', 'GBL', 'GLOBAL', 'FRAMEWORK']):
        return 'Framework/Librería'
    
    # Negocio Específico
    business_keywords = ['AFIP', 'RA', 'RECAUDACION', 'FACTURA', 'CLIENTE', 'SOCIO', 
                        'PRESTACION', 'LIQUIDACION', 'COBRANZA', 'PAGO']
    if any(keyword in name_upper for keyword in business_keywords):
        return 'Negocio Específico'
    
    # Por categoría
    if category:
        cat_lower = category.lower()
        if any(x in cat_lower for x in ['afip', 'recaudacion', 'cobranza', 'factura']):
            return 'Negocio Específico'
    
    # Utilitarias (por defecto)
    return 'Utilitarias'


def classify_by_size(size_bytes):
    """Clasifica por tamaño"""
    size_kb = size_bytes / 1024
    if size_kb < 5:
        return 'Small (<5KB)'
    elif size_kb < 20:
        return 'Medium (5-20KB)'
    else:
        return 'Large (>20KB)'


def classify_by_age(modified_date):
    """Clasifica por antigüedad"""
    try:
        mod_dt = datetime.fromisoformat(modified_date.replace('Z', ''))
        days_old = (REFERENCE_DATE - mod_dt).days
        
        if days_old < 180:  # < 6 meses
            return 'Recent (<6m)'
        elif days_old < 730:  # 6m - 2 años
            return 'Moderate (6m-2y)'
        elif days_old < 1460:  # 2-4 años
            return 'Old (2-4y)'
        else:  # > 4 años
            return 'Very Old (>4y)'
    except:
        return 'Unknown'


def extract_category_name(category_path):
    """Extrae el nombre de la categoría de la ruta completa"""
    if not category_path:
        return 'Uncategorized'
    
    parts = category_path.split('/')
    if len(parts) > 2:
        return parts[-1]
    return category_path


def analyze_routines():
    """Analiza todas las rutinas del portfolio"""
    all_routines = []
    
    print("=" * 80)
    print("Analizando rutinas del portfolio DataStage")
    print("=" * 80)
    
    for project_folder, project_name in PROJECTS:
        inventory_file = BASE_DIR / project_folder / f"{project_folder.lower()}_inventory.json"
        
        if not inventory_file.exists():
            print(f"⚠ Archivo no encontrado: {inventory_file}")
            continue
        
        print(f"\nProcesando proyecto: {project_name}")
        
        with open(inventory_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        routines = [obj for obj in data['objects'] if obj.get('object_type') == 'routine']
        print(f"  ✓ {len(routines)} rutinas encontradas")
        
        for routine in routines:
            routine_name = routine.get('routine_name', 'Unknown')
            category_path = routine.get('category', '')
            category = extract_category_name(category_path)
            size_bytes = routine.get('size_bytes', 0)
            modified = routine.get('modified', '')
            
            # Clasificaciones
            purpose = classify_by_purpose(routine_name, category)
            size_class = classify_by_size(size_bytes)
            age_class = classify_by_age(modified)
            
            # Calcular días de antigüedad
            try:
                mod_dt = datetime.fromisoformat(modified.replace('Z', ''))
                days_old = (REFERENCE_DATE - mod_dt).days
            except:
                days_old = None
            
            all_routines.append({
                'project': project_name,
                'routine_name': routine_name,
                'category': category,
                'category_full_path': category_path,
                'size_bytes': size_bytes,
                'size_kb': round(size_bytes / 1024, 2),
                'size_classification': size_class,
                'modified_date': modified,
                'age_days': days_old,
                'age_classification': age_class,
                'purpose_classification': purpose,
                'file_name': routine.get('file_name', ''),
                'folder': routine.get('folder', '')
            })
    
    return all_routines


def generate_csv(routines, output_file):
    """Genera el archivo CSV con todas las rutinas clasificadas"""
    
    fieldnames = [
        'project',
        'routine_name',
        'category',
        'purpose_classification',
        'size_kb',
        'size_classification',
        'age_days',
        'age_classification',
        'modified_date',
        'category_full_path',
        'size_bytes',
        'file_name',
        'folder'
    ]
    
    with open(output_file, 'w', newline='', encoding='utf-8') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
        writer.writeheader()
        
        for routine in sorted(routines, key=lambda x: (x['project'], x['routine_name'])):
            writer.writerow(routine)
    
    print(f"\n✅ CSV generado: {output_file}")


def generate_summary(routines):
    """Genera un resumen estadístico"""
    print("\n" + "=" * 80)
    print("RESUMEN ESTADÍSTICO")
    print("=" * 80)
    
    # Por proyecto
    print("\n📊 Distribución por Proyecto:")
    by_project = Counter(r['project'] for r in routines)
    for project, count in by_project.most_common():
        print(f"  {project}: {count} rutinas")
    
    # Por propósito
    print("\n🎯 Distribución por Propósito:")
    by_purpose = Counter(r['purpose_classification'] for r in routines)
    for purpose, count in by_purpose.most_common():
        pct = (count / len(routines)) * 100
        print(f"  {purpose}: {count} rutinas ({pct:.1f}%)")
    
    # Por categoría funcional
    print("\n📁 Top 10 Categorías Funcionales:")
    by_category = Counter(r['category'] for r in routines)
    for category, count in by_category.most_common(10):
        print(f"  {category}: {count} rutinas")
    
    # Por tamaño
    print("\n📏 Distribución por Tamaño:")
    by_size = Counter(r['size_classification'] for r in routines)
    for size, count in by_size.most_common():
        pct = (count / len(routines)) * 100
        print(f"  {size}: {count} rutinas ({pct:.1f}%)")
    
    # Por antigüedad
    print("\n⏰ Distribución por Antigüedad:")
    by_age = Counter(r['age_classification'] for r in routines)
    for age, count in by_age.most_common():
        pct = (count / len(routines)) * 100
        print(f"  {age}: {count} rutinas ({pct:.1f}%)")
    
    # Estadísticas de tamaño
    sizes = [r['size_kb'] for r in routines if r['size_kb'] > 0]
    if sizes:
        print(f"\n📊 Estadísticas de Tamaño:")
        print(f"  Promedio: {sum(sizes)/len(sizes):.2f} KB")
        print(f"  Mínimo: {min(sizes):.2f} KB")
        print(f"  Máximo: {max(sizes):.2f} KB")
    
    # Estadísticas de antigüedad
    ages = [r['age_days'] for r in routines if r['age_days'] is not None]
    if ages:
        print(f"\n⏰ Estadísticas de Antigüedad:")
        print(f"  Promedio: {sum(ages)/len(ages):.0f} días ({sum(ages)/len(ages)/365:.1f} años)")
        print(f"  Más reciente: {min(ages)} días")
        print(f"  Más antigua: {max(ages)} días ({max(ages)/365:.1f} años)")


if __name__ == "__main__":
    # Analizar rutinas
    routines = analyze_routines()
    
    print(f"\n✅ Total de rutinas analizadas: {len(routines)}")
    
    # Generar CSV
    output_file = Path(__file__).parent / "routines_classification_portfolio.csv"
    generate_csv(routines, output_file)
    
    # Generar resumen
    generate_summary(routines)
    
    print("\n" + "=" * 80)
    print("Análisis completado exitosamente")
    print("=" * 80)

# Made with Bob
