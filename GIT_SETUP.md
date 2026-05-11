# Guía de Configuración Git para el Proyecto

Esta guía te ayudará a inicializar y configurar Git para este proyecto de análisis de portfolio DataStage.

## 📋 Prerequisitos

1. Git instalado en tu sistema
2. Cuenta en GitHub, GitLab, Azure DevOps, o Bitbucket (opcional, para repositorio remoto)

## 🚀 Pasos para Inicializar el Repositorio

### 1. Inicializar Git en el Proyecto

```bash
# Navegar al directorio del proyecto
cd "/Users/javi/Library/CloudStorage/OneDrive-IBM/_Documents/1_TEL/Proyectos/OSDE Datastage/BOB/Portfolio_2"

# Inicializar repositorio Git
git init

# Verificar que se creó correctamente
git status
```

### 2. Configurar Git (si es primera vez)

```bash
# Configurar nombre de usuario
git config --global user.name "Tu Nombre"

# Configurar email
git config --global user.email "tu.email@ejemplo.com"

# Verificar configuración
git config --list
```

### 3. Realizar el Primer Commit

```bash
# Agregar todos los archivos al staging area
git add .

# Verificar qué archivos se agregarán
git status

# Crear el primer commit
git commit -m "Initial commit: DataStage Portfolio Analysis v2.1.0

- Sistema completo de análisis de portfolio
- 6 proyectos analizados (933 jobs, 277 sequences, 750 routines)
- Generación de dashboards en JSON, MD y PPTX
- Análisis de complejidad, rendimiento, aging y rutinas
- Documentación completa (README, CHANGELOG, requirements)"
```

### 4. Crear Repositorio Remoto (Opcional)

#### Opción A: GitHub

1. Ir a https://github.com y crear un nuevo repositorio
2. Nombre sugerido: `datastage-portfolio-analysis`
3. Descripción: "Automated analysis system for IBM DataStage portfolios"
4. Elegir: Private (recomendado para proyectos corporativos)
5. NO inicializar con README (ya lo tenemos)

```bash
# Agregar repositorio remoto
git remote add origin https://github.com/tu-usuario/datastage-portfolio-analysis.git

# Verificar
git remote -v

# Subir código
git branch -M main
git push -u origin main
```

#### Opción B: Azure DevOps (Recomendado para IBM)

1. Ir a Azure DevOps de tu organización
2. Crear nuevo proyecto: "DataStage Portfolio Analysis"
3. Ir a Repos > Files > Import repository

```bash
# Agregar repositorio remoto de Azure DevOps
git remote add origin https://dev.azure.com/tu-org/tu-proyecto/_git/datastage-portfolio-analysis

# Subir código
git push -u origin main
```

#### Opción C: GitLab

```bash
# Agregar repositorio remoto de GitLab
git remote add origin https://gitlab.com/tu-usuario/datastage-portfolio-analysis.git

# Subir código
git push -u origin main
```

### 5. Crear Estructura de Branches (Opcional pero Recomendado)

```bash
# Crear branch de desarrollo
git checkout -b develop

# Crear branch para features
git checkout -b feature/nueva-funcionalidad

# Volver a main
git checkout main
```

## 📝 Workflow Recomendado

### Para Cambios Pequeños

```bash
# 1. Verificar estado
git status

# 2. Agregar archivos modificados
git add archivo1.py archivo2.py

# 3. Commit con mensaje descriptivo
git commit -m "Fix: Corregir cálculo de ratio complejidad/rendimiento"

# 4. Push al remoto
git push
```

### Para Nuevas Funcionalidades

```bash
# 1. Crear branch feature
git checkout -b feature/analisis-dependencias

# 2. Hacer cambios y commits
git add .
git commit -m "Add: Análisis de dependencias entre jobs"

# 3. Push del feature branch
git push -u origin feature/analisis-dependencias

# 4. Crear Pull Request en la plataforma web
# 5. Después de merge, actualizar main local
git checkout main
git pull
```

## 🔄 Comandos Git Útiles

### Ver Historial

```bash
# Ver log completo
git log

# Ver log resumido
git log --oneline

# Ver log con gráfico
git log --graph --oneline --all
```

### Deshacer Cambios

```bash
# Descartar cambios en archivo no commiteado
git checkout -- archivo.py

# Deshacer último commit (mantener cambios)
git reset --soft HEAD~1

# Deshacer último commit (descartar cambios)
git reset --hard HEAD~1
```

### Sincronizar con Remoto

```bash
# Traer cambios del remoto
git pull

# Ver diferencias con remoto
git fetch
git diff main origin/main
```

### Trabajar con Branches

```bash
# Listar branches
git branch -a

# Cambiar de branch
git checkout nombre-branch

# Crear y cambiar a nuevo branch
git checkout -b nuevo-branch

# Eliminar branch local
git branch -d nombre-branch

# Eliminar branch remoto
git push origin --delete nombre-branch
```

## 📊 Estrategia de Versionado

Este proyecto usa [Semantic Versioning](https://semver.org/):

- **MAJOR.MINOR.PATCH** (ej: 2.1.0)
- **MAJOR**: Cambios incompatibles con versiones anteriores
- **MINOR**: Nueva funcionalidad compatible con versiones anteriores
- **PATCH**: Correcciones de bugs

### Crear Tags para Versiones

```bash
# Crear tag anotado
git tag -a v2.1.0 -m "Version 2.1.0: Documentación completa y estructura Git"

# Ver tags
git tag

# Push tags al remoto
git push origin v2.1.0

# O push todos los tags
git push --tags
```

## 🔒 Consideraciones de Seguridad

### Archivos Sensibles

El `.gitignore` ya está configurado para excluir:
- Archivos temporales de Python (`__pycache__`, `*.pyc`)
- Archivos de IDE (`.vscode`, `.idea`)
- Archivos temporales de Office (`~$*.pptx`)

### Datos Grandes

Por defecto, los archivos de datos DataStage (`*_BKP_*/`) NO están en `.gitignore` porque están en OneDrive.

Si quieres excluirlos de Git (recomendado si son muy grandes):

```bash
# Editar .gitignore y descomentar:
# *_BKP_*/
# *.isx
# *_inventory.json

# Luego:
git rm -r --cached *_BKP_*
git commit -m "Remove large data files from Git tracking"
```

## 📚 Recursos Adicionales

- [Git Documentation](https://git-scm.com/doc)
- [GitHub Guides](https://guides.github.com/)
- [Atlassian Git Tutorials](https://www.atlassian.com/git/tutorials)
- [Git Cheat Sheet](https://education.github.com/git-cheat-sheet-education.pdf)

## 🆘 Solución de Problemas Comunes

### Error: "fatal: not a git repository"

```bash
# Asegúrate de estar en el directorio correcto
pwd
cd "/Users/javi/Library/CloudStorage/OneDrive-IBM/_Documents/1_TEL/Proyectos/OSDE Datastage/BOB/Portfolio_2"
git init
```

### Error: "failed to push some refs"

```bash
# Primero hacer pull para sincronizar
git pull origin main --rebase
git push
```

### Conflictos de Merge

```bash
# 1. Git marcará los archivos con conflictos
git status

# 2. Editar archivos manualmente para resolver conflictos
# 3. Marcar como resueltos
git add archivo-con-conflicto.py

# 4. Completar el merge
git commit
```

---

**Nota**: Esta guía asume que estás trabajando en macOS. Los comandos son similares en Linux y Windows (con Git Bash).