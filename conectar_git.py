import os
import subprocess
import sys

# --- CONFIGURACIÓN ---
REPO_URL = "https://github.com/naps17/ia-class.git"
RAMA = "test"
MENSAJE_COMMIT = "Carga inicial del proyecto OCR Validador"

def ejecutar_comando(comando):
    try:
        print(f"Ejecutando: {comando}...")
        subprocess.check_call(comando, shell=True)
        print("✅ Éxito.\n")
    except subprocess.CalledProcessError as e:
        print(f"❌ Error al ejecutar: {comando}")
        print("Es posible que el repositorio ya esté iniciado o la rama exista.")
        # No detenemos el script, intentamos seguir por si acaso
        pass

def main():
    print("--- INICIANDO CONEXIÓN AUTOMÁTICA CON GIT ---\n")

    # 1. Inicializar Git
    if not os.path.exists(".git"):
        ejecutar_comando("git init")
    else:
        print("ℹ️  Git ya estaba inicializado localmente.\n")

    # 2. Agregar el remoto (origin)
    # Intentamos eliminarlo primero por si apuntaba a otro lado, luego lo agregamos
    try:
        subprocess.run("git remote remove origin", shell=True, stderr=subprocess.DEVNULL)
    except:
        pass
    ejecutar_comando(f"git remote add origin {REPO_URL}")

    # 3. Crear y cambiar a la rama 'test'
    # '-B' crea la rama si no existe, o la reinicia si ya existe
    ejecutar_comando(f"git checkout -B {RAMA}")

    # 4. Agregar archivos
    ejecutar_comando("git add .")

    # 5. Realizar Commit
    ejecutar_comando(f'git commit -m "{MENSAJE_COMMIT}"')

    # 6. Subir a GitHub (Push)
    print(f"⏳ Intentando subir a {REPO_URL} en la rama '{RAMA}'...")
    print("⚠️  ATENCIÓN: Si se abre una ventana emergente, inicia sesión en GitHub.")
    print("⚠️  Si te pide contraseña en la terminal, usa tu TOKEN de acceso personal, no tu contraseña de email.\n")
    
    ejecutar_comando(f"git push -u origin {RAMA}")

    print("--- PROCESO FINALIZADO ---")

if __name__ == "__main__":
    main()