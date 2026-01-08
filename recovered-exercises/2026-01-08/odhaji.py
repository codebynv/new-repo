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
    animate_text(lyric, speed * 2)  # double slow

def sing_song():
    lyrics = [
        ("હે ઓધાજી મારા વ્હાલાને વઢીને કેજો જી", 0.05),
        ("હે મનાવી લેજો રે", 0.05),
        ("મારા વ્હાલાને વઢીને કેજો જી", 0.05),
        ("માને તો મનાવી લેજો રે", 0.05),
        ("મારા વ્હાલાને વઢીને કેજો જી\n", 0.05),

        ("મથુરા ના રાજા થયા છો", 0.05),
        ("ગોવાળો ને ભૂલી ગયા છો", 0.05),
        ("માનીતી ને ભૂલી ગયા છો રે", 0.05),
        ("હે ઓધાજી એ મારા વ્હાલાને વઢીને કેજો જી\n", 0.05),

        ("એક વાર ગોકુળ આવો", 0.05),
        ("માતાજી ને મોઢે થાવો", 0.05),
        ("ગાયો ને હમ્ભાડી જાઓ રે", 0.05),
        ("હે ઓધાજી એ મારા વ્હાલાને વઢીને કેજો જી\n", 0.05),

        ("વ્હાલાની મરજીમાં રહેશું", 0.05),
        ("જે કહેશે તે લાવી દેશું", 0.05),
        ("કુબજા ને પટરાણી કેશું રે", 0.05),
        ("એ ઓધાજી મારા વ્હાલાને વઢીને કેજો જી\n", 0.05),

        ("તમે છો ભક્તો ના તારણ", 0.05),
        ("એવી અમને હૈય્યા ધારણ", 0.05),
        ("એ ગુન્ડોગાય ભગોચારણ રે", 0.05),
        ("હે ઓધાજી એ મારા વ્હાલાને વઢીને કેજો જી\n", 0.05),

        ("માને તો મનાવી લેજો રે", 0.05),
        ("મારા વ્હાલાને વઢીને કેજો જી", 0.05),
    ]

    # Simple incremental delays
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
