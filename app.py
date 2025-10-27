from flask import Flask, render_template, request
import yt_dlp

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    if request.method == 'POST':
        video_url = request.form['url']
        try:
            # Options pour yt-dlp: on veut juste les infos, pas télécharger
            ydl_opts = {'quiet': True, 'no_warnings': True}
            
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info_dict = ydl.extract_info(video_url, download=False)
                
                # On filtre et formate les informations dont on a besoin
                formats = []
                for f in info_dict.get('formats', []):
                    # On ne prend que les formats avec une taille estimée
                    if f.get('filesize'):
                        formats.append({
                            'format_id': f.get('format_id'),
                            'ext': f.get('ext'),
                            'resolution': f.get('resolution'),
                            'note': f.get('format_note'),
                            # Convertir la taille en Mo pour une meilleure lecture
                            'filesize_mb': round(f.get('filesize') / (1024 * 1024), 2)
                        })
                
                return render_template('index.html', formats=formats, video_title=info_dict.get('title'))

        except Exception as e:
            # En cas d'erreur (URL invalide, etc.), on affiche un message
            error_message = f"Une erreur est survenue : {str(e)}"
            return render_template('index.html', error=error_message)

    # Si la méthode est GET, on affiche simplement la page
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)