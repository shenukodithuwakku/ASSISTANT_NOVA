import multiprocessing
from playsound3 import playsound


def startNova():
        print("Process 1 is running.")
        from Main import start
        start()

def listenHotword():
        print("Process 2 is running.")
        from engine.features import hotword
        hotword()

def playAssistantSound():
    music_dir = r"www\\assets\\audio\\audio.mp3"
    playsound(music_dir)

if __name__ == '__main__':
        playAssistantSound()

        p1 = multiprocessing.Process(target=startNova)
        p2 = multiprocessing.Process(target=listenHotword)
        p1.start()
        p2.start()
        p1.join()

        if p2.is_alive():
            p2.terminate()
            p2.join()

        print("system stop")