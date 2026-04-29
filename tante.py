import time
from threading import Thread
import sys

def animate_text(text, delay=0.05):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()

def sing_lyric(Lyric, delay, speed, Line_delay=0):
    time.sleep(delay)
    animate_text(Lyric, speed)
    time.sleep(Line_delay)

def sing_song():
    lyrics = [
        ("Tante...", 0.08),
        ("Sudah terbiasa terjadi tante...", 0.09),
        ("Teman datang cuma kalo butuh saja...", 0.08),
        ("Coba kalo lagi susah...", 0.15),
        ("Mereka semua menghilaaaangggg...", 0.15)
    ]
    delays = [0.3, 2.5, 5.8, 9.5, 13.5]

    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()
    for thread in threads:
        thread.join()

sing_song()