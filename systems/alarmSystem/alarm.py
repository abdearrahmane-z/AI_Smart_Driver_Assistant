import pygame
from threading import Thread

class Alarm:
    def __init__(self):
        self._filePath = ""
        self.__threadSound = Thread(target=self.__play_sound) # init play sound thread

    def __play_sound(self):
        pygame.mixer.init()
        pygame.mixer.music.load(self._filePath)
        pygame.mixer.music.play()
        while pygame.mixer.music.get_busy(): # wait finsh sound
            pass

    def stop_sound(self):
        pygame.mixer.music.stop()

    def Play(self, soundPath):
        self._filePath = soundPath
        if not self.__threadSound.is_alive():
            self.__threadSound = Thread(target=self.__play_sound)
            self.__threadSound.start()

    def buzzer(self):
        pass

    def vibration(self):
        pass

    def LCD_write(self,String,line=1,row=0):
        pass

    def LCD_clear(self):
        pass

    def LCD_backlighte(self,statu):
        pass




