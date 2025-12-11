# 📂 Digital Declutterer

Un script de automatización en Python diseñado para reducir la carga cognitiva visual ordenando automáticamente la carpeta de descargas.

![Python](https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
![UX Focus](https://img.shields.io/badge/Focus-UX%2FUI-ff69b4?style=for-the-badge)

## 💡 El Problema
La carpeta de descargas suele ser un caos. Buscar archivos ahí genera fricción y pérdida de tiempo.

## 🚀 La Solución
Un organizador inteligente que:
1. Detecta tipos de archivos automáticamente via `pathlib`.
2. Mueve los archivos a carpetas semánticas (Imágenes, Instaladores, Documentos).
3. **Maneja colisiones:** No sobrescribe archivos, los renombra inteligentemente.
4. **CLI Visual:** Utiliza `rich` para mostrar una barra de progreso y feedback visual satisfactorio.

## 🛠️ Instalación

1. Clona el repositorio.
2. Instala las dependencias:
   ```bash
   pip install rich