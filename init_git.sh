#!/bin/bash

# Script de inicialización Git para DataStage Portfolio Analysis
# Uso: ./init_git.sh

set -e  # Salir si hay algún error

echo "=========================================="
echo "DataStage Portfolio Analysis - Git Setup"
echo "=========================================="
echo ""

# Verificar si Git está instalado
if ! command -v git &> /dev/null; then
    echo "❌ Error: Git no está instalado"
    echo "   Instalar desde: https://git-scm.com/downloads"
    exit 1
fi

echo "✓ Git está instalado: $(git --version)"
echo ""

# Verificar si ya es un repositorio Git
if [ -d .git ]; then
    echo "⚠️  Este directorio ya es un repositorio Git"
    echo ""
    read -p "¿Deseas reinicializar? (esto eliminará el historial) [y/N]: " -n 1 -r
    echo ""
    if [[ $REPLY =~ ^[Yy]$ ]]; then
        rm -rf .git
        echo "✓ Repositorio Git eliminado"
    else
        echo "Operación cancelada"
        exit 0
    fi
fi

# Inicializar repositorio
echo "Inicializando repositorio Git..."
git init
echo "✓ Repositorio Git inicializado"
echo ""

# Configurar Git (si no está configurado)
if [ -z "$(git config --global user.name)" ]; then
    echo "Configuración de Git necesaria:"
    read -p "Ingresa tu nombre: " git_name
    git config --global user.name "$git_name"
    echo "✓ Nombre configurado: $git_name"
fi

if [ -z "$(git config --global user.email)" ]; then
    read -p "Ingresa tu email: " git_email
    git config --global user.email "$git_email"
    echo "✓ Email configurado: $git_email"
fi

echo ""
echo "Configuración actual:"
echo "  Nombre: $(git config --global user.name)"
echo "  Email:  $(git config --global user.email)"
echo ""

# Agregar archivos
echo "Agregando archivos al staging area..."
git add .
echo "✓ Archivos agregados"
echo ""

# Mostrar estado
echo "Estado del repositorio:"
git status --short
echo ""

# Crear primer commit
echo "Creando commit inicial..."
git commit -m "Initial commit: DataStage Portfolio Analysis v2.1.0

- Sistema completo de análisis de portfolio
- 6 proyectos analizados (933 jobs, 277 sequences, 750 routines)
- Generación de dashboards en JSON, MD y PPTX
- Análisis de complejidad, rendimiento, aging y rutinas
- Documentación completa (README, CHANGELOG, requirements)
- Scripts de análisis y generación de reportes
- Estructura de proyecto profesional con Git"

echo "✓ Commit inicial creado"
echo ""

# Crear tag de versión
echo "Creando tag de versión v2.1.0..."
git tag -a v2.1.0 -m "Version 2.1.0: Documentación completa y estructura Git"
echo "✓ Tag v2.1.0 creado"
echo ""

# Preguntar si desea configurar repositorio remoto
echo "=========================================="
echo "Configuración de Repositorio Remoto"
echo "=========================================="
echo ""
read -p "¿Deseas configurar un repositorio remoto ahora? [y/N]: " -n 1 -r
echo ""

if [[ $REPLY =~ ^[Yy]$ ]]; then
    echo ""
    echo "Opciones de repositorio remoto:"
    echo "1) GitHub"
    echo "2) Azure DevOps"
    echo "3) GitLab"
    echo "4) Otro"
    echo ""
    read -p "Selecciona una opción [1-4]: " -n 1 -r remote_option
    echo ""
    echo ""
    
    read -p "Ingresa la URL del repositorio remoto: " remote_url
    
    if [ -n "$remote_url" ]; then
        git remote add origin "$remote_url"
        echo "✓ Repositorio remoto configurado: $remote_url"
        echo ""
        
        read -p "¿Deseas hacer push ahora? [y/N]: " -n 1 -r
        echo ""
        if [[ $REPLY =~ ^[Yy]$ ]]; then
            echo "Haciendo push al repositorio remoto..."
            git branch -M main
            git push -u origin main --tags
            echo "✓ Código y tags subidos al repositorio remoto"
        fi
    fi
fi

echo ""
echo "=========================================="
echo "✅ Configuración Git Completada"
echo "=========================================="
echo ""
echo "Próximos pasos:"
echo ""
echo "1. Ver estado del repositorio:"
echo "   git status"
echo ""
echo "2. Ver historial de commits:"
echo "   git log --oneline"
echo ""
echo "3. Ver tags:"
echo "   git tag"
echo ""
echo "4. Si no configuraste remoto, puedes hacerlo después:"
echo "   git remote add origin <URL>"
echo "   git push -u origin main --tags"
echo ""
echo "5. Para más información, consulta:"
echo "   - README.md"
echo "   - GIT_SETUP.md"
echo "   - CHANGELOG.md"
echo ""
echo "¡Listo para empezar a trabajar! 🚀"
echo ""

# Made with Bob
