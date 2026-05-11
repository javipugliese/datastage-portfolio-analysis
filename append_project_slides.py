"""
Script para agregar slides de proyectos individuales al portfolio existente
sin modificar el diseño actual del portfolio
"""

from pathlib import Path
from pptx import Presentation
from copy import deepcopy


def copy_slide(source_prs, dest_prs, slide_index):
    """
    Copia un slide de una presentación a otra preservando todo el contenido
    """
    source_slide = source_prs.slides[slide_index]
    
    # Obtener el layout del slide fuente
    slide_layout = dest_prs.slide_layouts[6]  # Blank layout
    
    # Crear nuevo slide
    dest_slide = dest_prs.slides.add_slide(slide_layout)
    
    # Copiar todas las shapes directamente sin modificar el fondo
    for shape in source_slide.shapes:
        try:
            # Obtener el elemento XML
            el = shape.element
            # Crear una copia del elemento
            newel = deepcopy(el)
            # Agregar al slide destino
            dest_slide.shapes._spTree.insert_element_before(newel, 'p:extLst')
        except Exception as e:
            print(f"      ⚠ Error copiando shape: {e}")
            continue
    
    return dest_slide


def append_project_slides_to_portfolio(portfolio_path, projects_dir):
    """
    Agrega los slides 1, 5, 6 y 7 de cada proyecto al final del portfolio existente
    """
    print("=" * 80)
    print("Agregando slides de proyectos al portfolio")
    print("=" * 80)
    
    # Cargar el portfolio existente
    print(f"\nCargando portfolio existente: {portfolio_path}")
    portfolio_prs = Presentation(str(portfolio_path))
    initial_slide_count = len(portfolio_prs.slides)
    print(f"✓ Portfolio cargado con {initial_slide_count} slides")
    
    # Proyectos a procesar
    project_files = [
        ("actasafip_bkp_20260416", "ActasAfip"),
        ("dstage1_bkp_20260416", "Dstage1"),
        ("dwcubocontable_bkp_20260416", "DwCuboContable"),
        ("extracciones_bkp_20260416", "Extracciones"),
        ("proaccobranzas_bkp_20260416", "ProacCobranzas"),
        ("promot_bkp_20260416", "Promot")
    ]
    
    # Slides a copiar: índices 0 (slide 1), 4 (slide 5), 5 (slide 6), 6 (slide 7)
    slides_to_copy = [0, 4, 5, 6]
    
    print("\nCopiando slides de proyectos individuales...")
    total_copied = 0
    
    for project_name, display_name in project_files:
        project_pptx = projects_dir / f"{project_name}_business_dashboard.pptx"
        
        if not project_pptx.exists():
            print(f"  ⚠ No se encontró: {project_pptx}")
            continue
        
        print(f"\n  • Procesando {display_name}...")
        project_prs = Presentation(str(project_pptx))
        
        for slide_idx in slides_to_copy:
            if slide_idx < len(project_prs.slides):
                try:
                    copy_slide(project_prs, portfolio_prs, slide_idx)
                    total_copied += 1
                    print(f"    ✓ Slide {slide_idx + 1} copiado")
                except Exception as e:
                    print(f"    ✗ Error copiando slide {slide_idx + 1}: {e}")
    
    # Guardar el portfolio actualizado
    final_slide_count = len(portfolio_prs.slides)
    print(f"\n{'=' * 80}")
    print(f"Guardando portfolio actualizado...")
    portfolio_prs.save(str(portfolio_path))
    print(f"✓ Portfolio guardado: {portfolio_path}")
    print(f"\nResumen:")
    print(f"  • Slides iniciales: {initial_slide_count}")
    print(f"  • Slides agregados: {total_copied}")
    print(f"  • Slides finales: {final_slide_count}")
    print("=" * 80)


def main():
    base_dir = Path("/Users/javi/Library/CloudStorage/OneDrive-IBM/_Documents/1_TEL/Proyectos/OSDE Datastage/BOB")
    portfolio_dir = base_dir / "Portfolio_2"
    portfolio_path = portfolio_dir / "portfolio_business_dashboard_total.pptx"
    
    if not portfolio_path.exists():
        print(f"ERROR: No se encontró el portfolio en {portfolio_path}")
        return
    
    append_project_slides_to_portfolio(portfolio_path, portfolio_dir)


if __name__ == "__main__":
    main()

# Made with Bob
