import customtkinter as ctk
from tkinter import filedialog
import wave
import os

info = ""

def choose_file():
    global info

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

            name = os.path.basename(file)

            file_label.configure(text=name)
            sample_label.configure(text=f"Sample Rate: {sample_rate} Hz")
            bit_label.configure(text=f"Bit Depth: {bit_depth} bits")
            channel_label.configure(text=f"Channels: {channels}")
            duration_label.configure(text=f"Duration: {duration:.2f} seconds")

            info = (
                f"File: {name}\n"
                f"Sample Rate: {sample_rate} Hz\n"
                f"Bit Depth: {bit_depth} bits\n"
                f"Channels: {channels}\n"
                f"Duration: {duration:.2f} seconds"
            )

            status_label.configure(text="")

        except (wave.Error, OSError, EOFError):
            clear()
            status_label.configure(text="Could not read WAV file")


def save_info():
    if info:
        file = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Text Files", "*.txt")]
        )

        if file:
            try:
                with open(file, "w") as output:
                    output.write(info)

                status_label.configure(text="Info saved!")
            except OSError:
                status_label.configure(text="Could not save info")
    else:
        status_label.configure(text="Choose a file first")


def copy_info():
    if info:
        app.clipboard_clear()
        app.clipboard_append(info)
        status_label.configure(text="Info copied!")
    else:
        status_label.configure(text="Choose a file first")


def clear():
    global info
    info = ""

    file_label.configure(text="No file selected")
    sample_label.configure(text="Sample Rate:")
    bit_label.configure(text="Bit Depth:")
    channel_label.configure(text="Channels:")
    duration_label.configure(text="Duration:")
    status_label.configure(text="")


app = ctk.CTk()
app.geometry("400x500")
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

save_button = ctk.CTkButton(app, text="Save Info",
                           command=save_info)
save_button.pack(pady=5)

copy_button = ctk.CTkButton(app, text="Copy Info",
                           command=copy_info)
copy_button.pack(pady=5)

clear_button = ctk.CTkButton(app, text="Clear",
                            command=clear)
clear_button.pack(pady=5)

status_label = ctk.CTkLabel(app, text="")
status_label.pack(pady=5)

app.mainloop()