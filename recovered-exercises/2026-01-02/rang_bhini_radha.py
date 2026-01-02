import time
from threading import Thread, Lock
import sys

lock = Lock()

# DOUBLE SLOW TYPING SPEED
def animate_text(text, delay=0.16):
    with lock:
        for char in text:
            sys.stdout.write(char)
            sys.stdout.flush()
            time.sleep(delay)
        print()

def sing_lyric(lyric, delay, speed):
    time.sleep(delay)
    animate_text(lyric, speed * 2)

def sing_song():
    lyrics = [
        ("જામ્યો છે રંગ આજ, શરણાયુ સુર પખાજ,", 0.05),
        ("ધૈ તૈ ધૈ ઢોલ તાલ બાજે,", 0.05),
        ("સજ થ્યા ગોપી ગોવાળ, રાસે રમવાને કાજ,", 0.05),
        ("હૈયે ઉમંગ સૌના આજે,", 0.05),
        ("માધવની વાંહળીના, સાંભળીને સુર જીણા,", 0.05),
        ("રાધા ખીજાઇને થઇ છે નારાજ..!!\n", 0.05),

        ("રંગ ભીની રાધા ને લઇ બેઠી બાધા…", 0.06),
        ("મોરલીયુ બંધ કર માધા, કીયે છે એમ રંગ ભીની રાધા…\n", 0.06),

        ("ગોકુળનો પ્રાણ કાન ગોકુળને છોડી,", 0.05),
        ("મથુરાની ગલીયુમા ગ્યો દલડા તોડી,", 0.05),
        ("સુની આ ગલીયુમા ખાલીપો ખટકે,", 0.05),
        ("મોરલીના સુર સુણવા મન જો ને ભટકે,", 0.05),
        ("ગોપીયુના કાન હવે, નંદજીના લાલ તને,", 0.05),
        ("માતા જશોદા કરે છે પોકાર..!!\n", 0.05),

        ("અલગારી દાન કાન ગોકુળીયું ત્યાગી…", 0.06),
        ("પછી વનરાવન વેણુ નથી વાગી,", 0.06),
        ("કીયે છે એમ રંગ ભીની રાધા..", 0.06),
        ("(કવિ : અલગારી દાન)", 0.04),
    ]

    # Smooth incremental delays
    delays = [i * 3 for i in range(len(lyrics))]

    threads = []
    for i in range(len(lyrics)):
        lyric, speed = lyrics[i]
        t = Thread(target=sing_lyric, args=(lyric, delays[i], speed))
        threads.append(t)
        t.start()

    for thread in threads:
        thread.join()

if __name__ == "__main__":
    sing_song()
