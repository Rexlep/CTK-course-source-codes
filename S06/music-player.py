import customtkinter as ctk
import pygame

pygame.mixer.init()

def play_music():
    pygame.mixer.music.load('music.mp3')
    pygame.mixer.music.play()
    result_label.configure(text='Music is playing')


def stop_music():
    pygame.mixer.music.stop()
    result_label.configure(text='Music has been stoped')



app = ctk.CTk()
app.title('Music player')
app.geometry('300x200')

title_label = ctk.CTkLabel(app, text='Simple music player')
title_label.pack(pady=15)

play_btn = ctk.CTkButton(app, text='Play', command=play_music)
play_btn.pack(pady=10)

stop_btn = ctk.CTkButton(app, text='Sotp', command=stop_music)
stop_btn.pack(pady=10)

result_label = ctk.CTkLabel(app, text='No music playing')
result_label.pack(pady=15)

app.mainloop()