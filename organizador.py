import os
import shutil
from pathlib import Path
from time import sleep
from rich.console import Console
from rich.progress import track
from rich.panel import Panel

# Configuración inicial de UX/UI
console = Console()

# 1. DEFINIR RUTAS (Ajusta esto a tu usuario)
# En Windows suele ser C:/Users/TuUsuario/Downloads
# El script detectará tu carpeta de descargas automáticamente
DOWNLOADS_PATH = Path.home() / "Downloads"

# 2. DEFINIR REGLAS (Extensión -> Carpeta)
# UX: Agrupamos extensiones lógicas para que el usuario encuentre todo fácil
EXTENSIONES = {
    # Imágenes
    ".jpg": "Imágenes", ".jpeg": "Imágenes", ".png": "Imágenes", ".gif": "Imágenes",".heic": "Imagenes", ".svg": "Imágenes", ".webp": "Imágenes",
    # Archivos
    ".doc": "Archivos", ".docx": "Archivos",
    # Documentos
    ".pdf": "Documentos", ".docx": "Documentos", ".txt": "Documentos", ".xlsx": "Documentos", ".pptx": "Documentos",
    # Instaladores y Comprimidos
    ".exe": "Instaladores", ".msi": "Instaladores", ".zip": "Comprimidos", ".rar": "Comprimidos", ".7z": "Comprimidos",
    # Audio/Video
    ".mp3": "Audio", ".mp4": "Video", ".mov": "Video"
}

def organizar_archivos():
    console.print(Panel(f"[bold blue]🚀 Iniciando Digital Declutterer en:[/bold blue] {DOWNLOADS_PATH}"))

    # Verificamos que la carpeta exista
    if not DOWNLOADS_PATH.exists():
        console.print("[bold red]❌ Error:[/bold red] La carpeta de descargas no se encuentra.")
        return

    # Obtenemos todos los archivos (ignorando carpetas)
    archivos = [f for f in DOWNLOADS_PATH.iterdir() if f.is_file() and f.name != "organizador.py"]

    if not archivos:
        console.print("[yellow]📂 La carpeta ya está limpia. ¡Buen trabajo![/yellow]")
        return

    movidos_count = 0

    # 3. EL BUCLE PRINCIPAL (Con barra de carga para UX)
    for archivo in track(archivos, description="[green]Organizando...[/green]"):
        ext = archivo.suffix.lower()
        
        # Si la extensión está en nuestro diccionario
        if ext in EXTENSIONES:
            nombre_carpeta = EXTENSIONES[ext]
            carpeta_destino = DOWNLOADS_PATH / nombre_carpeta
            
            # Crear carpeta si no existe (Automático)
            carpeta_destino.mkdir(exist_ok=True)
            
            ruta_final = carpeta_destino / archivo.name
            
            # UX de Seguridad: Evitar sobrescribir si el archivo ya existe
            if ruta_final.exists():
                timestamp = int(os.path.getmtime(archivo)) # Usamos tiempo para hacerlo único
                nuevo_nombre = f"{archivo.stem}_{timestamp}{archivo.suffix}"
                ruta_final = carpeta_destino / nuevo_nombre

            # Mover el archivo
            try:
                shutil.move(str(archivo), str(ruta_final))
                movidos_count += 1
                sleep(0.05) # Pequeña pausa solo para apreciar la animación (puedes quitarla)
            except Exception as e:
                console.print(f"[red]Error moviendo {archivo.name}: {e}[/red]")

    # 4. RESUMEN FINAL (Feedback de cierre)
    console.print(f"\n[bold green]✅ ¡Listo![/bold green] Se movieron [bold cyan]{movidos_count}[/bold cyan] archivos.")
    console.print("[dim]Tu carpeta de Descargas ahora respira.[/dim]")

if __name__ == "__main__":
    organizar_archivos()