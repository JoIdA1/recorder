import sounddevice as sd
import scipy.io.wavfile as wav
from customtkinter import *
window = CTk(fg_color = "grey")
window.geometry("400x600")
window.title("Recorder")

FS = 44100
SECONDS = 5
def record():
    
    print("Запис почався")
    data = sd.rec(int(SECONDS*FS),samplerate = FS,channels = 1,dtype="int16")
    sd.wait()
    wav.write("sound.wav",FS,data)
    print("Запис завершено")
    
def start_sound():
    sample_rate,new_data = wav.read("Sound.wav")
    sd.play(new_data,15000)
    sd.wait()
    print("Відтворення завершено")

rec_btn = CTkButton(window,text = "Запис",command = record)
rec_btn.pack(padx=20,pady=20)
play_btn = CTkButton(window,text = "відворити",command = start_sound)
play_btn.pack(padx=20,pady=20)










window.mainloop()