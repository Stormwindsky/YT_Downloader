import yt_dlp
import os

# License: CC0 1.0 Universal (CC0 1.0) Public Domain Dedication

def main():
    # 1. Choix de la langue
    print("Select your language / Seleccione votre langue / Seleccione su idioma:")
    print("1. English")
    print("2. Español (España)")
    print("3. Español (América Latina)")
    print("4. Français (France)")
    print("5. Français (Canadien)")

    lang_choice = input("Choice (1-5) [Default: 1]: ") or "1"

    messages = {
        "1": {
            "format": "Choose format: 1 for MP4 (Video) / 2 for MP3 (Audio): ",
            "url": "Enter YouTube URL: ",
            "path": "Enter the destination folder path: ",
            "success": "Download completed successfully!",
            "error": "An error occurred: "
        },
        "2": {
            "format": "Elija el formato: 1 para MP4 (Vídeo) / 2 para MP3 (Audio): ",
            "url": "Introduzca la URL de YouTube: ",
            "path": "Introduzca la ruta de la carpeta de destino: ",
            "success": "¡Descarga completada con éxito!",
            "error": "Ocurrió un error: "
        },
        "3": {
            "format": "Elija el formato: 1 para MP4 (Video) / 2 para MP3 (Audio): ",
            "url": "Ingrese la URL de YouTube: ",
            "path": "Ingrese la ruta de la carpeta de destino: ",
            "success": "¡Descarga completada con éxito!",
            "error": "Ocurrió un error: "
        },
        "4": {
            "format": "Choisissez le format : 1 pour MP4 (Vidéo) / 2 pour MP3 (Audio) : ",
            "url": "Entrez l'URL YouTube : ",
            "path": "Entrez le chemin du dossier de destination : ",
            "success": "Téléchargement terminé avec succès !",
            "error": "Une erreur est survenue : "
        },
        "5": {
            "format": "Choisissez le format : 1 pour MP4 (Vidéo) / 2 pour MP3 (Audio) : ",
            "url": "Entrez l'URL YouTube : ",
            "path": "Entrez le chemin du dossier de destination : ",
            "success": "Téléchargement terminé avec succès !",
            "error": "Une erreur est survenue : "
        }
    }

    # Sélection du pack de langue (anglais par défaut si erreur)
    msg = messages.get(lang_choice, messages["1"])

    # 2. Paramètres de téléchargement
    url = input(msg["url"])
    fmt_choice = input(msg["format"])
    
    # 3. Chemin du dossier (Compatibilité Windows/Linux)
    download_path = input(msg["path"]).strip()
    
    # Nettoyage des guillemets si l'utilisateur a fait un copier-coller du chemin
    download_path = download_path.replace('"', '').replace("'", "")

    ydl_opts = {
        'outtmpl': os.path.join(download_path, '%(title)s.%(ext)s'),
    }

    if fmt_choice == "2":  # MP3
        ydl_opts.update({
            'format': 'bestaudio/best',
            'postprocessors': [{
                'key': 'FFmpegExtractAudio',
                'preferredcodec': 'mp3',
                'preferredquality': '192',
            }],
        })
    else:  # MP4
        ydl_opts.update({
            'format': 'bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best',
        })

    # 4. Exécution
    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\n{msg['success']}")
    except Exception as e:
        print(f"\n{msg['error']}{e}")

if __name__ == "__main__":
    main()