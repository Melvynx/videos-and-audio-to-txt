from moviepy.editor import AudioFileClip, ColorClip, concatenate_videoclips
from pydub import AudioSegment
import numpy as np

def create_audio_visualizer(audio_path, output_path, duration=10):
    # Charger l'audio
    audio = AudioSegment.from_file(audio_path)
    audio = audio.set_channels(1)  # Mono pour simplifier l'analyse
    sample_rate = audio.frame_rate

    # Prendre des échantillons de l'audio
    max_amplitudes = []
    chunk_size = int(sample_rate / 10)  # 10 échantillons par seconde
    

    for i in range(0, len(audio), chunk_size):


        chunk = audio[i:i+chunk_size]
        max_amplitudes.append(np.max(chunk.get_array_of_samples()))

    # Normaliser les amplitudes
    max_amplitude = max(max_amplitudes)
    normalized_amplitudes = [x / max_amplitude for x in max_amplitudes]

    # Créer les clips vidéo pour chaque échantillon
    clips = []
    for amplitude in normalized_amplitudes:
        bar_height = int(amplitude * 200)  # Taille de la barre
        clip = ColorClip(size=(640, bar_height), color=(255, 255, 255))
        clips.append(clip.set_duration(0.1))

    # Assembler la vidéo
    video = concatenate_videoclips(clips, method="compose")
    video = video.set_audio(AudioFileClip(audio_path))

    # Exporter la vidéo
    video.write_videofile(output_path, fps=10)

# Utilisation de la fonction
create_audio_visualizer("audios/6.mp3", "output_video.mp4")
