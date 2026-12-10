import customtkinter as ctk
from tkinter import filedialog
import wave
import os

def choose_file():
    file = filedialog.askopenfilename(
        filetypes=[("WAV Files", "*.wav")]
    )

    if file:
        try:
            with wave.open(file, "rb") as audio:
                sample_rate = audio.getframerate()
                bit_depth = audio.getsampwidth() * 8
                channels = audio.getnchannels()
                duration = audio.getnframes() / sample_rate

            file_label.configure(text=os.path.basename(file))
            sample_label.configure(text=f"Sample Rate: {sample_rate} Hz")
            bit_label.configure(text=f"Bit Depth: {bit_depth} bits")
            channel_label.configure(text=f"Channels: {channels}")
            duration_label.configure(text=f"Duration: {duration:.2f} seconds")

        except (wave.Error, OSError, EOFError):
            clear()
            file_label.configure(text="Could not read WAV file")

def clear():
    file_label.configure(text="No file selected")
    sample_label.configure(text="Sample Rate:")
    bit_label.configure(text="Bit Depth:")
    channel_label.configure(text="Channels:")
    duration_label.configure(text="Duration:")

app = ctk.CTk()
app.geometry("400x400")
app.title("Audio File Reader")

title = ctk.CTkLabel(app, text="Audio File Reader",
                     font=("Arial", 22))
title.pack(pady=20)

choose_button = ctk.CTkButton(app, text="Choose File",
                             command=choose_file)
choose_button.pack(pady=10)

file_label = ctk.CTkLabel(app, text="No file selected")
file_label.pack(pady=5)

sample_label = ctk.CTkLabel(app, text="Sample Rate:")
sample_label.pack(pady=5)

bit_label = ctk.CTkLabel(app, text="Bit Depth:")
bit_label.pack(pady=5)

channel_label = ctk.CTkLabel(app, text="Channels:")
channel_label.pack(pady=5)

duration_label = ctk.CTkLabel(app, text="Duration:")
duration_label.pack(pady=5)

clear_button = ctk.CTkButton(app, text="Clear",
                            command=clear)
clear_button.pack(pady=20)

app.mainloop()