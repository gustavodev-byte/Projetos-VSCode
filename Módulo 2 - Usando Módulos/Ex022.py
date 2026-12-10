#Fazer um programa que abra e reporduza o áudio de um arquivo MP3

import pygame
pygame.init()

pygame.mixer.music.load("Caminho do arquivo")
pygame.mixer.music.play()
pygame.event.wait()