import tkinter as tk
from tkinter import ttk
from PIL import Image
from PIL import ImageTk
import pygame
from bvPlayer import bvPlayer

import os
import time
from time import strftime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

THEME_BG = "#3A6EA5"
THEME_FG = "#1a1a1a"
THEME_ACCENT = "#2a7de1"
THEME_ACCENT_FG = "#ffffff"
THEME_FIELD_BG = "#ffffff"
THEME_FONT = ("Helvetica", 10)

startmenuopen = False
startmanualclose = False

def bluescreen(bluescreentext, followingornot):
    if followingornot == True:
        bluescreenframe = tk.Frame(root, bg="#000080")
        bluescreenframe.place(x=0, y=0, width=600, height=400)
        windowstext = tk.Label(bluescreenframe, text="WINDOWS", fg="#ffffff", bg="#000080")
        windowstext.place(x=255, y=90, width=90, height=26)
        errortext = tk.Label(bluescreenframe, text=bluescreentext, fg="#ffffff", bg="#000080", wraplength=370)
        errortext.place(x=115, y=130, width=370, height=140)
        instructions = tk.Label(bluescreenframe, text="CLICK ANYWHERE TO CONTINUE", fg="#ffffff", bg="#000080")
        instructions.place(x=135, y=290, width=330, height=30)
        for widget in [bluescreenframe] + bluescreenframe.winfo_children():
            widget.bind("<Button-1>", lambda event: bluescreenframe.destroy())
    else:
        bluescreenframe = tk.Frame(root, bg="#000080")
        bluescreenframe.place(x=0, y=0, width=600, height=400)
        windowstext = tk.Label(bluescreenframe, text="WINDOWS", fg="#ffffff", bg="#000080")
        windowstext.place(x=255, y=90, width=90, height=26)
        errortext = tk.Label(bluescreenframe, text=bluescreentext, fg="#ffffff", bg="#000080", wraplength=370)
        errortext.place(x=115, y=130, width=370, height=140)
        instructions = tk.Label(bluescreenframe, text="CLICK ANYWHERE TO CONTINUE", fg="#ffffff", bg="#000080")
        instructions.place(x=135, y=290, width=330, height=30)
        for widget in [bluescreenframe] + bluescreenframe.winfo_children():
            widget.bind("<Button-1>", lambda event: [bluescreenframe.destroy(), loadscreen2()])

def adrive1():
    global explorerwindow
    global explorerthing
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), mycomputer()])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Drive A: is not accessible.\nPlease ensure there is a disk in drive A: and try again.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), mycomputer()])
    okbutton1.place(x=55, y=100, width=70, height=20)

def adrive():
    global explorerwindow
    global explorerthing
    for widget in explorerthing.winfo_children():
        widget.destroy()
    drive = tk.Label(explorerthing, text="(A:)", bg="#ffffff")
    drive.place(x=0, y=6, width=50, height=30)
    sometext = tk.Label(explorerthing, text="Please wait...", wraplength=90, bg="#ffffff")
    sometext.place(x=10, y=36, width=90, height=30)
    root.update()
    root.after(3000, adrive1)

def sys32one():
    global explorerwindow
    global explorerthing
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="The password you entered was incorrect. Please take your goofy stanky ass and go away.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    okbutton1.place(x=55, y=100, width=70, height=20)


def sys32():
    global explorerwindow
    global explorerthing
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), sys32one()])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="system32 is a protected folder.\nPlease enter administrator password to continue.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), sys32one()])
    okbutton1.place(x=55, y=100, width=70, height=20)
    entry = tk.Entry(trollwindow1)
    entry.place(x=20, y=80, width=150, height=20)

def ndrive():
    global explorerwindow
    global explorerthing
    for widget in explorerthing.winfo_children():
        widget.destroy()
    drive = tk.Label(explorerthing, text="(N:)", bg="#ffffff")
    drive.place(x=10, y=10, width=30, height=30)
    sometext = tk.Label(explorerthing, text="Capacity: 15GB\nUsed: 14.9GB\nFree: 0.0GB", wraplength=90, bg="#ffffff")
    sometext.place(x=10, y=50, width=90, height=60)
    mydocspath = os.path.join(BASE_DIR, "assets", "mydocuments.png")
    binpath = os.path.join(BASE_DIR, "assets", "recyclebin.png")
    sys32path = os.path.join(BASE_DIR, "assets", "sys32.png")
    diskpath = os.path.join(BASE_DIR, "assets", "disk.png")
    explorerthing.mydocs_img = ImageTk.PhotoImage(Image.open(mydocspath).resize((50, 50)))
    explorerthing.bin_img = ImageTk.PhotoImage(Image.open(binpath).resize((50, 50)))
    explorerthing.sys32_img = ImageTk.PhotoImage(Image.open(sys32path).resize((50, 50)))
    explorerthing.disk_img = ImageTk.PhotoImage(Image.open(diskpath).resize((80, 80)))
    diskimg = tk.Label(explorerthing, image=explorerthing.disk_img, bg="#ffffff")
    diskimg.place(x=10, y=120, width=80, height=80)
    mydocsbtn = tk.Button(explorerthing, image=explorerthing.mydocs_img, bg="#ffffff", command=mydocuments)
    mydocsbtn.place(x=140, y=20, width=50, height=50)
    binbtn = tk.Button(explorerthing, image=explorerthing.bin_img, bg="#ffffff", command=recyclebin)
    binbtn.place(x=220, y=20, width=50, height=50)
    sys32btn = tk.Button(explorerthing, image=explorerthing.sys32_img, bg="#ffffff", command=sys32)
    sys32btn.place(x=300, y=20, width=50, height=50)
        
def rdrive():
    global explorerwindow
    global explorerthing
    for widget in explorerthing.winfo_children():
        widget.destroy()
    drive = tk.Label(explorerthing, text="(R:)", bg="#ffffff")
    drive.place(x=0, y=6, width=50, height=30)
    sometext = tk.Label(explorerthing, text="Please wait...", wraplength=90, bg="#ffffff")
    sometext.place(x=10, y=36, width=90, height=30)
    root.update()
    root.after(3000, lambda: [bluescreen("COULD NOT FIND CD WITH LABEL:\nHATSUNE MIKU MAGICAL MIRAI 2026\n \nIF THE CD IS STILL IN THE DRIVE, IT MAY REQUIRE SHOOTING, HEATING, COVERING IN CLINGFILM, DESTROYING, EATING, SMILING OR CLEANING", False)])
    

def mycomputer():
    global explorerwindow
    global explorerthing
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    explorerwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    explorerwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(explorerwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="My Computer", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    explorerthing = tk.Frame(explorerwindow, bg="#ffffff", relief="groove", bd=2)
    explorerthing.place(x=10, y=40, width=580, height=310)
    mycpt = tk.Label(explorerthing, text="My Computer", bg="#ffffff")
    mycpt.place(x=10, y=10, width=90, height=26)
    sometext = tk.Label(explorerthing, text="From here you can break your computer.", bg="#ffffff", wraplength=90)
    sometext.place(x=10, y=50, width=90, height=60)
    apath = os.path.join(BASE_DIR, "assets", "adrive.png")
    npath = os.path.join(BASE_DIR, "assets", "ndrive.png")
    rpath = os.path.join(BASE_DIR, "assets", "rdrive.png")
    explorerthing.a_img = ImageTk.PhotoImage(Image.open(apath).resize((50, 50)))
    explorerthing.n_img = ImageTk.PhotoImage(Image.open(npath).resize((50, 50)))
    explorerthing.r_img = ImageTk.PhotoImage(Image.open(rpath).resize((50, 50)))
    abtn = tk.Button(explorerthing, image=explorerthing.a_img, bg="#ffffff", command=adrive)
    abtn.place(x=140, y=20, width=50, height=50)
    nbtn = tk.Button(explorerthing, image=explorerthing.n_img, bg="#ffffff", command=ndrive)
    nbtn.place(x=220, y=20, width=50, height=50)
    nbtn = tk.Button(explorerthing, image=explorerthing.r_img, bg="#ffffff", command=rdrive)
    nbtn.place(x=300, y=20, width=50, height=50)

def mydocuments1():
    global explorerwindow
    global explorerthing
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="explorer.exe has performed an illegal operation (cooked up 99.2% pure blue crystal methamphetamine) and will now be arrested, and for that reason closed.", wraplength=105, font=("Helvetica", 6), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    okbutton1.place(x=55, y=100, width=70, height=20)

def mydocuments():
    global explorerwindow
    global explorerthing
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    explorerwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    explorerwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(explorerwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="My Documents", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    explorerthing = tk.Frame(explorerwindow, bg="#ffffff", relief="groove", bd=2)
    explorerthing.place(x=10, y=40, width=580, height=310)
    mycpt = tk.Label(explorerthing, text="My Documents", bg="#ffffff")
    mycpt.place(x=10, y=10, width=90, height=26)
    sometext = tk.Label(explorerthing, text="Nothing to see here... totally", bg="#ffffff", wraplength=90)
    sometext.place(x=10, y=50, width=90, height=60)
    root.update()
    root.after(5000, mydocuments1)

def recyclebin():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    bluescreen("WINDOWS RAN INTO A PROBLEM FOR NO REASON", False)

def openwmplayer():
    closestart()
    bluescreen("WINDOWS RAN INTO A PROBLEM FOR NO REASON", False)

def word7():
    global wordwindow
    global wordbox
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    worderrorwindow2 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    worderrorwindow2.place(x=210, y=135, width=180, height=130)
    worderrorblue2 = tk.Frame(worderrorwindow2, bg="#2a7de1", relief="raised")
    worderrorblue2.place(x=0, y=0, width=180, height=20)
    closebutton2 = tk.Button(worderrorblue2, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [worderrorwindow2.destroy(), loadscreen2()])
    closebutton2.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    worderrorwindow2.mark2_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark2img = tk.Label(worderrorwindow2, image=worderrorwindow2.mark2_img, bg="#D4D0C8")
    mark2img.place(x=10, y=40, width=40, height=40)
    trolltext2 = tk.Label(worderrorwindow2, text="word.exe has performed an illegal operation (shot a paperclip) and will now be arrested, and for that reason, closed.", wraplength=110, fg="#1a1a1a", bg="#D4D0C8", font=("Helvetica", 6))
    trolltext2.place(x=60, y=20, width=110, height=80)
    okbutton2 = tk.Button(worderrorwindow2, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [worderrorwindow2.destroy(), loadscreen2()])
    okbutton2.place(x=55, y=100, width=70, height=20)

def word6():
    global wordwindow
    global wordbox
    global clippy
    clippy.destroy()
    clippypath = os.path.join(BASE_DIR, "assets", "clippy5.png")
    wordwindow.clippy_img = ImageTk.PhotoImage(Image.open(clippypath).resize((180, 200)))
    clippy = tk.Label(wordwindow, image=wordwindow.clippy_img, bg="#ffffff")
    clippy.place(x=410, y=150, width=180, height=200)
    root.after(3000, word7)

def word5():
    global wordwindow
    global wordbox
    global clippy
    clippy.destroy()
    clippypath = os.path.join(BASE_DIR, "assets", "clippy4.png")
    wordwindow.clippy_img = ImageTk.PhotoImage(Image.open(clippypath).resize((180, 200)))
    clippy = tk.Label(wordwindow, image=wordwindow.clippy_img, bg="#ffffff")
    clippy.place(x=410, y=150, width=180, height=200)
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    worderrorwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    worderrorwindow1.place(x=210, y=135, width=180, height=130)
    worderrorblue1 = tk.Frame(worderrorwindow1, bg="#2a7de1", relief="raised")
    worderrorblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(worderrorblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [worderrorwindow1.destroy(), word6()])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    worderrorwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(worderrorwindow1, image=worderrorwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(worderrorwindow1, text="lockpickingimplement.exe has performed 39, 390 illegal operations and will now be shot.", wraplength=110, fg="#1a1a1a", bg="#D4D0C8", font=("Helvetica", 6))
    trolltext1.place(x=60, y=20, width=110, height=80)
    okbutton1 = tk.Button(worderrorwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [worderrorwindow1.destroy(), word6()])
    okbutton1.place(x=55, y=100, width=70, height=20)

def word4():
    global wordwindow
    global wordbox
    global clippy
    clippy.destroy()
    clippypath = os.path.join(BASE_DIR, "assets", "clippy3.png")
    wordwindow.clippy_img = ImageTk.PhotoImage(Image.open(clippypath).resize((180, 200)))
    clippy = tk.Label(wordwindow, image=wordwindow.clippy_img, bg="#ffffff")
    clippy.place(x=410, y=150, width=180, height=200)
    wordbox.insert(tk.END, " stars")
    root.after(5000, word5)

def word3():
    global wordwindow
    global wordbox
    global clippy
    clippy.destroy()
    clippypath = os.path.join(BASE_DIR, "assets", "clippy2.png")
    wordwindow.clippy_img = ImageTk.PhotoImage(Image.open(clippypath).resize((180, 200)))
    clippy = tk.Label(wordwindow, image=wordwindow.clippy_img, bg="#ffffff")
    clippy.place(x=410, y=150, width=180, height=200)
    wordbox.insert(tk.END, "Flugabwehrraketensystem Roland Auf Radkraftfahrzeug")
    root.after(5000, word4)

def word2():
    global wordwindow
    global wordbox
    global clippy
    clippypath = os.path.join(BASE_DIR, "assets", "clippy1.png")
    wordwindow.clippy_img = ImageTk.PhotoImage(Image.open(clippypath).resize((180, 200)))
    clippy = tk.Label(wordwindow, image=wordwindow.clippy_img, bg="#ffffff")
    clippy.place(x=410, y=150, width=180, height=200)
    root.after(5000, word3)

def word1():
    global wordwindow
    global wordbox
    for widget in wordwindow.winfo_children():
        widget.destroy()
    wordwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    wordwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(wordwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Microsoft Word RG", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    wordbox = tk.Text(wordwindow, bg="#ffffff")
    wordbox.place(x=10, y=50, width=580, height=300)
    root.update()
    root.after(5000, word2)

def openword():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    global wordwindow
    wordwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    wordwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(wordwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Microsoft Word RFG", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    wordpath = os.path.join(BASE_DIR, "assets", "word.png")
    wordwindow.word_img = ImageTk.PhotoImage(Image.open(wordpath).resize((560, 300)))
    word = tk.Label(wordwindow, image=wordwindow.word_img)
    word.place(x=20, y=50, width=560, height=300)
    root.after(7000, word1)

def updateerror2():
    global updateerrorwindow1
    global updateerrorwindow2
    updateerrorwindow1.destroy()
    root.update()
    root.after(3000)
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    updateerrorwindow2 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    updateerrorwindow2.place(x=210, y=135, width=180, height=130)
    updateerrorblue2 = tk.Frame(updateerrorwindow2, bg="#2a7de1", relief="raised")
    updateerrorblue2.place(x=0, y=0, width=180, height=20)
    closebutton2 = tk.Button(updateerrorblue2, text="X", bg="#D4D0C8", command=lambda: [updateerrorwindow2.destroy(), updatewindow.destroy(), bluescreen("WINDOWS IS BROKEN\nPLEASE REINSTALL WINDOWS", False), bluescreen("WINDOWS HAS CAUSED A GENERAL PROTECTION FAULT IN UPDATE.EXE\nPLEASE DELETE THIS FILE QUICKLY", True)])
    closebutton2.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    updateerrorwindow2.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark2img = tk.Label(updateerrorwindow2, image=updateerrorwindow2.mark1_img, bg="#D4D0C8")
    mark2img.place(x=10, y=40, width=40, height=40)
    trolltext2 = tk.Label(updateerrorwindow2, text="Unable to connect.\nPlease try again later.", wraplength=105, fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT)
    trolltext2.place(x=60, y=30, width=110, height=70)
    okbutton2 = tk.Button(updateerrorwindow2, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [updateerrorwindow2.destroy(), updatewindow.destroy(), bluescreen("WINDOWS IS BROKEN\nPLEASE REINSTALL WINDOWS", False), bluescreen("WINDOWS HAS CAUSED A GENERAL PROTECTION FAULT IN UPDATE.EXE\nPLEASE DELETE THIS FILE QUICKLY", True)])
    okbutton2.place(x=55, y=100, width=70, height=20)

def updateerror1():
    global updateerrorwindow1
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    updateerrorwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    updateerrorwindow1.place(x=210, y=135, width=180, height=130)
    updateerrorblue1 = tk.Frame(updateerrorwindow1, bg="#2a7de1", relief="raised")
    updateerrorblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(updateerrorblue1, text="X", bg="#D4D0C8", command=updateerror2)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    updateerrorwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(updateerrorwindow1, image=updateerrorwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(updateerrorwindow1, text="Unable to connect.\nThis could be for a few reasons:\n1. You are on the naughty list.\n2. You do not live in a lavender-coloured house.\n3. Your city has terrible trains.", wraplength=110, fg="#1a1a1a", bg="#D4D0C8", font=("Helvetica", 5))
    trolltext1.place(x=60, y=20, width=110, height=80)
    okbutton1 = tk.Button(updateerrorwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=updateerror2)
    okbutton1.place(x=55, y=100, width=70, height=20)

def update1():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global updatewindow
    updatewindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    updatewindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(updatewindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Windows RFG update", fg="#ffffff")
    windowname.place(x=0, y=0, width=160, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgupdatepath = os.path.join(BASE_DIR, "assets", "winrfgupdate.png")
    updatewindow.windowsrfgupdate_img = ImageTk.PhotoImage(Image.open(windowsrfgupdatepath).resize((420, 200)))
    windowsrfgupdate = tk.Label(updatewindow, image=updatewindow.windowsrfgupdate_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=420, height=200)
    textthing = tk.Label(updatewindow, text="Windows is checking for available updates.", bg="#D4D0C8")
    textthing.place(x=20, y=250, width=260, height=30)
    textthing2 = tk.Label(updatewindow, text="This is done by draining your bank account to fund Bill Gates' island hopping adventures", bg="#D4D0C8")
    textthing2.place(x=20, y=270, width=540, height=30)
    root.update()
    root.after(7000, updateerror1)

def openupdate():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    global updatewindow
    updatewindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    updatewindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(updatewindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Windows RFG update", fg="#ffffff")
    windowname.place(x=0, y=0, width=160, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgupdatepath = os.path.join(BASE_DIR, "assets", "winrfgupdate.png")
    updatewindow.windowsrfgupdate_img = ImageTk.PhotoImage(Image.open(windowsrfgupdatepath).resize((420, 200)))
    windowsrfgupdate = tk.Label(updatewindow, image=updatewindow.windowsrfgupdate_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=420, height=200)
    textthing = tk.Label(updatewindow, text="Welcome to the Windows RFG update wizard!", bg="#D4D0C8")
    textthing.place(x=20, y=250, width=290, height=30)
    textthing2 = tk.Label(updatewindow, text="Press next to continue", bg="#D4D0C8")
    textthing2.place(x=20, y=270, width=150, height=30)
    nextbutton = tk.Button(updatewindow, text="Next", command=update1, fg="#1a1a1a", bg="#D4D0C8")
    nextbutton.place(x=450, y=320, width=130, height=30)

def opencrash():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    for widget in taskbar.winfo_children():
        widget.destroy()
    taskbar.destroy()

def opensolitaire():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    bluescreen("WINDOWS RAN INTO A PROBLEM FOR NO REASON", False)

def food5():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global foodwindow
    foodwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    foodwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(foodwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Order food", fg="#ffffff")
    windowname.place(x=0, y=0, width=100, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgfoodpath = os.path.join(BASE_DIR, "assets", "winrfgfood.png")
    foodwindow.windowsrfgfood_img = ImageTk.PhotoImage(Image.open(windowsrfgfoodpath).resize((290, 60)))
    windowsrfgupdate = tk.Label(foodwindow, image=foodwindow.windowsrfgfood_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=290, height=60)
    sometext = tk.Label(foodwindow, text="Thanks for visiting! Come back again soon!", fg="#1a1a1a", bg="#D4D0C8")
    sometext.place(x=20, y=110, width=550, height=30)
    somemoretext = tk.Label(foodwindow, text="There is definitely always enough food for everyone TM", fg="#1a1a1a", bg="#D4D0C8")
    somemoretext.place(x=20, y=140, width=550, height=150)
    root.after(5000, loadscreen2)

def food4():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global foodwindow
    foodwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    foodwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(foodwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Order food", fg="#ffffff")
    windowname.place(x=0, y=0, width=100, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgfoodpath = os.path.join(BASE_DIR, "assets", "winrfgfood.png")
    foodwindow.windowsrfgfood_img = ImageTk.PhotoImage(Image.open(windowsrfgfoodpath).resize((290, 60)))
    windowsrfgupdate = tk.Label(foodwindow, image=foodwindow.windowsrfgfood_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=290, height=60)
    sometext = tk.Label(foodwindow, text="Sorry, the food you ordered has sold out.", fg="#1a1a1a", bg="#D4D0C8")
    sometext.place(x=20, y=110, width=290, height=30)
    somemoretext = tk.Label(foodwindow, text="We will restock it shortly!\nWould you like to try again?", fg="#1a1a1a", bg="#D4D0C8")
    somemoretext.place(x=20, y=140, width=470, height=150)
    trybutton = tk.Button(foodwindow, text="Try again", command=food3, fg="#1a1a1a", bg="#D4D0C8")
    trybutton.place(x=310, y=320, width=130, height=30)
    quitbutton = tk.Button(foodwindow, text="Quit", command=food5, fg="#1a1a1a", bg="#D4D0C8")
    quitbutton.place(x=450, y=320, width=130, height=30)

def food3():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global foodwindow
    foodwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    foodwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(foodwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Order food", fg="#ffffff")
    windowname.place(x=0, y=0, width=100, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgfoodpath = os.path.join(BASE_DIR, "assets", "winrfgfood.png")
    foodwindow.windowsrfgfood_img = ImageTk.PhotoImage(Image.open(windowsrfgfoodpath).resize((290, 60)))
    windowsrfgupdate = tk.Label(foodwindow, image=foodwindow.windowsrfgfood_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=290, height=60)
    availablefood = tk.Label(foodwindow, text="Available food:", fg="#1a1a1a", bg="#D4D0C8")
    availablefood.place(x=390, y=67, width=90, height=26)
    sometext = tk.Label(foodwindow, text="Click the button next to anything you want.", fg="#1a1a1a", bg="#D4D0C8")
    sometext.place(x=20, y=110, width=290, height=30)
    moajanat = tk.Label(foodwindow, text="Bebberoni Moajanat", fg="#1a1a1a", bg="#D4D0C8")
    moajanat.place(x=60, y=170, width=170, height=30)
    karaage = tk.Label(foodwindow, text="Karaage Chicken Bones", fg="#1a1a1a", bg="#D4D0C8")
    karaage.place(x=60, y=215, width=170, height=30)
    coffee = tk.Label(foodwindow, text="Ersatz Ersatz Coffee", fg="#1a1a1a", bg="#D4D0C8")
    coffee.place(x=60, y=260, width=170, height=30)
    moajanatbtn = tk.Button(foodwindow, text="Order", command=food4, fg="#1a1a1a", bg="#D4D0C8")
    moajanatbtn.place(x=440, y=170, width=100, height=30)
    karaagebtn = tk.Button(foodwindow, text="Order", command=food4, fg="#1a1a1a", bg="#D4D0C8")
    karaagebtn.place(x=440, y=215, width=100, height=30)
    coffeebtn = tk.Button(foodwindow, text="Order", command=food4, fg="#1a1a1a", bg="#D4D0C8")
    coffeebtn.place(x=440, y=260, width=100, height=30)
    quitbutton = tk.Button(foodwindow, text="Quit", command=food5, fg="#1a1a1a", bg="#D4D0C8")
    quitbutton.place(x=450, y=320, width=130, height=30)

def food2():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global foodwindow
    foodwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    foodwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(foodwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Order food", fg="#ffffff")
    windowname.place(x=0, y=0, width=100, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgfoodpath = os.path.join(BASE_DIR, "assets", "winrfgfood.png")
    foodwindow.windowsrfgfood_img = ImageTk.PhotoImage(Image.open(windowsrfgfoodpath).resize((290, 60)))
    windowsrfgupdate = tk.Label(foodwindow, image=foodwindow.windowsrfgfood_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=290, height=60)
    textthing = tk.Label(foodwindow, text="Files downloaded, please wait for a while more so we can waste your time.", wraplength=200, bg="#D4D0C8")
    textthing.place(x=20, y=110, width=550, height=200)
    root.update()
    root.after(10000, food3)

def food1():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global foodwindow
    foodwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    foodwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(foodwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Order food", fg="#ffffff")
    windowname.place(x=0, y=0, width=100, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgfoodpath = os.path.join(BASE_DIR, "assets", "winrfgfood.png")
    foodwindow.windowsrfgfood_img = ImageTk.PhotoImage(Image.open(windowsrfgfoodpath).resize((290, 60)))
    windowsrfgupdate = tk.Label(foodwindow, image=foodwindow.windowsrfgfood_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=290, height=60)
    textthing = tk.Label(foodwindow, text="Please wait while we connect to our online database and retrieve all available meals. This may take a few minutes.", wraplength=200, bg="#D4D0C8")
    textthing.place(x=20, y=110, width=550, height=200)
    root.update()
    root.after(10000, food2)

def openfood():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    global foodwindow
    foodwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    foodwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(foodwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Order food", fg="#ffffff")
    windowname.place(x=0, y=0, width=100, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    windowsrfgfoodpath = os.path.join(BASE_DIR, "assets", "winrfgfood.png")
    foodwindow.windowsrfgfood_img = ImageTk.PhotoImage(Image.open(windowsrfgfoodpath).resize((290, 60)))
    windowsrfgupdate = tk.Label(foodwindow, image=foodwindow.windowsrfgfood_img, bg="#D4D0C8")
    windowsrfgupdate.place(x=20, y=50, width=290, height=60)
    textthing = tk.Label(foodwindow, text="One of the newest features in Windows RFG is the ability to order food online.\nYou can order from a huge selection of quality goods and they will be delivered to your door within 39 hours (38 off-peak).\nPress next to continue.", wraplength=200, bg="#D4D0C8")
    textthing.place(x=20, y=110, width=550, height=200)
    nextbutton = tk.Button(foodwindow, text="Next", command=food1, fg="#1a1a1a", bg="#D4D0C8")
    nextbutton.place(x=450, y=320, width=130, height=30)

def ie3():
    global ieerrorwindow1
    ieerrorwindow1.destroy()
    root.update()
    time.sleep(3)
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    ieerrorwindow2 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    ieerrorwindow2.place(x=210, y=135, width=180, height=130)
    ieerrorblue2 = tk.Frame(ieerrorwindow2, bg="#2a7de1", relief="raised")
    ieerrorblue2.place(x=0, y=0, width=180, height=20)
    closebutton2 = tk.Button(ieerrorblue2, text="X", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    closebutton2.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    ieerrorwindow2.mark2_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark2img = tk.Label(ieerrorwindow2, image=ieerrorwindow2.mark2_img, bg="#D4D0C8")
    mark2img.place(x=10, y=40, width=40, height=40)
    trolltext2 = tk.Label(ieerrorwindow2, text="iexplorer.exe performed an illegal operation for no reason. Probably because you have a skill issue.", wraplength=110, fg="#1a1a1a", bg="#D4D0C8", font=("Helvetica", 6))
    trolltext2.place(x=60, y=20, width=110, height=80)
    okbutton2 = tk.Button(ieerrorwindow2, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    okbutton2.place(x=55, y=100, width=70, height=20)

def ie2():
    global ieerrorwindow1
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    ieerrorwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    ieerrorwindow1.place(x=210, y=135, width=180, height=130)
    ieerrorblue1 = tk.Frame(ieerrorwindow1, bg="#2a7de1", relief="raised")
    ieerrorblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(ieerrorblue1, text="X", bg="#D4D0C8", command=ie3)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    ieerrorwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(ieerrorwindow1, image=ieerrorwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(ieerrorwindow1, text="Unable to connect.\nThis could be for a few reasons:\n1. You do not have an ISP.\n 2. The internet is broken.\n3. Internet Explorer did not like your guts.", wraplength=110, fg="#1a1a1a", bg="#D4D0C8", font=("Helvetica", 5))
    trolltext1.place(x=60, y=20, width=110, height=80)
    okbutton1 = tk.Button(ieerrorwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=ie3)
    okbutton1.place(x=55, y=100, width=70, height=20)


def ie1():
    for widget in main_frame.winfo_children():
        widget.destroy()
    global iewindow
    iewindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    iewindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(iewindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Internet Explorer", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    sometext = tk.Label(iewindow, text="Connecting...", fg="#1a1a1a", bg="#D4D0C8")
    sometext.place(x=0, y=344, width=90, height=26)
    root.after(5000, ie2)

def openie():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    global iewindow
    iewindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    iewindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(iewindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Internet Explorer", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    iepath = os.path.join(BASE_DIR, "assets", "ie.png")
    iewindow.ie_img = ImageTk.PhotoImage(Image.open(iepath).resize((560, 300)))
    ie = tk.Label(iewindow, image=iewindow.ie_img)
    ie.place(x=20, y=50, width=560, height=300)
    root.after(5000, ie1)

def paint1():
    paintwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove")
    paintwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(paintwindow, relief="groove")
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(bluething, text="Paint", fg="#ffffff")
    windowname.place(x=0, y=0, width=120, height=30)
    closebutton = tk.Button(bluething, text="X", command=loadscreen2, fg="#1a1a1a", bg="#D4D0C8")
    closebutton.place(x=570, y=6, width=18, height=18)
    paintcanvas = tk.Canvas(paintwindow, bg="#ffffff", highlightthickness=1, highlightbackground="#828282")
    paintcanvas.place(x=10, y=50, width=580, height=300)
    sometext = tk.Label(paintwindow, text="No.", fg="#1a1a1a", bg="#ffffff", font=("Helvetica", 40))
    sometext.place(x=160, y=95, width=260, height=110)

def openpaint():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    paintpath = os.path.join(BASE_DIR, "assets", "paint.png")
    main_frame.paint_img = ImageTk.PhotoImage(Image.open(paintpath).resize((560, 300)))
    paint = tk.Label(main_frame, image=main_frame.paint_img)
    paint.place(x=20, y=30, width=560, height=300)
    root.update()
    root.after(5000, paint1)

def help4():
    for widget in helpwindow.winfo_children():
        widget.destroy()
    bluething = tk.Frame(helpwindow, relief="groove", bd=2)
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(helpwindow, text="Windows RFG Help", fg="#ffffff")
    windowname.place(x=0, y=0, width=140, height=30)
    closebutton = tk.Button(bluething, text="X", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    closebutton.place(x=570, y=6, width=18, height=18)
    helpimagepath = os.path.join(BASE_DIR, "assets", "helplogo.png")
    helpwindow.helplogo_img = ImageTk.PhotoImage(Image.open(helpimagepath).resize((550, 110)))
    helplogo = tk.Label(helpwindow, image=helpwindow.helplogo_img, bg="#D4D0C8")
    helplogo.place(x=20, y=50, width=550, height=110)
    textthing = tk.Label(helpwindow, text=f"Please wait.", fg="#1a1a1a", bg="#D4D0C8")
    textthing.place(x=20, y=160, width=550, height=50)
    root.update()
    root.after(5000, lambda: [bluescreen("WINDOWS HAS CAUSED A GENERAL PROTECTION FAULT IN WINHELP.EXE", False)])

def help3():
    for widget in helpwindow.winfo_children():
        widget.destroy()
    bluething = tk.Frame(helpwindow, relief="groove", bd=2)
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(helpwindow, text="Windows RFG Help", fg="#ffffff")
    windowname.place(x=0, y=0, width=140, height=30)
    closebutton = tk.Button(bluething, text="X", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    closebutton.place(x=570, y=6, width=18, height=18)
    helpimagepath = os.path.join(BASE_DIR, "assets", "helplogo.png")
    helpwindow.helplogo_img = ImageTk.PhotoImage(Image.open(helpimagepath).resize((550, 110)))
    helplogo = tk.Label(helpwindow, image=helpwindow.helplogo_img, bg="#D4D0C8")
    helplogo.place(x=20, y=50, width=550, height=110)
    textthing = tk.Label(helpwindow, text=f"You searched for:\n{searchterm}", fg="#1a1a1a", bg="#D4D0C8")
    textthing.place(x=20, y=160, width=550, height=50)
    moretext = tk.Label(helpwindow, text="Possible matches:", fg="#1a1a1a", bg="#D4D0C8")
    moretext.place(x=20, y=210, width=150, height=30)
    flanker = tk.Label(helpwindow, text="How do I acquire a 1991 Sukhoi Su-27P Flanker-B?", wraplength=320, fg="#1a1a1a", bg="#D4D0C8")
    flanker.place(x=50, y=240, width=320, height=30)
    jschlatt = tk.Label(helpwindow, text="What were jschlatt's crimes in '99?", wraplength=220, fg="#1a1a1a", bg="#D4D0C8")
    jschlatt.place(x=50, y=280, width=220, height=30)
    nilered = tk.Label(helpwindow, text="How much piranha solution would I need to dissolve a chicken roughly 78 kilograms in mass?", wraplength=310, fg="#1a1a1a", bg="#D4D0C8")
    nilered.place(x=50, y=320, width=310, height=40)
    flankerbtn = tk.Button(helpwindow, text="View", fg="#1a1a1a", bg="#D4D0C8", command=help4)
    flankerbtn.place(x=460, y=240, width=100, height=30)
    jschlattbtn = tk.Button(helpwindow, text="View", fg="#1a1a1a", bg="#D4D0C8", command=help4)
    jschlattbtn.place(x=460, y=280, width=100, height=30)
    nileredbtn = tk.Button(helpwindow, text="View", fg="#1a1a1a", bg="#D4D0C8", command=help4)
    nileredbtn.place(x=460, y=320, width=100, height=30)

def help2():
    for widget in helpwindow.winfo_children():
        widget.destroy()
    bluething = tk.Frame(helpwindow, relief="groove", bd=2)
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(helpwindow, text="Windows RFG Help", fg="#ffffff")
    windowname.place(x=0, y=0, width=140, height=30)
    closebutton = tk.Button(bluething, text="X", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    closebutton.place(x=570, y=6, width=18, height=18)
    helpimagepath = os.path.join(BASE_DIR, "assets", "helplogo.png")
    helpwindow.helplogo_img = ImageTk.PhotoImage(Image.open(helpimagepath).resize((550, 110)))
    helplogo = tk.Label(helpwindow, image=helpwindow.helplogo_img, bg="#D4D0C8")
    helplogo.place(x=20, y=50, width=550, height=110)
    textthing = tk.Label(helpwindow, text=f"You searched for:\n{searchterm}", fg="#1a1a1a", bg="#D4D0C8")
    textthing.place(x=20, y=160, width=550, height=50)
    moretext = tk.Label(helpwindow, text="Sorry - Windows did not find any matches. However, it found 3 possible matches.", fg="#1a1a1a", bg="#D4D0C8")
    moretext.place(x=20, y=230, width=550, height=50)
    nextbutton = tk.Button(helpwindow, text="View Possible Matches", fg="#1a1a1a", bg="#D4D0C8", command=help3)
    nextbutton.place(x=430, y=310, width=150, height=30)

def help1():
    global searchterm
    searchterm = helpentry.get().strip()
    for widget in helpwindow.winfo_children():
        widget.destroy()
    bluething = tk.Frame(helpwindow, relief="groove", bd=2)
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(helpwindow, text="Windows RFG Help", fg="#ffffff")
    windowname.place(x=0, y=0, width=140, height=30)
    closebutton = tk.Button(bluething, text="X", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    closebutton.place(x=570, y=6, width=18, height=18)
    helpimagepath = os.path.join(BASE_DIR, "assets", "helplogo.png")
    helpwindow.helplogo_img = ImageTk.PhotoImage(Image.open(helpimagepath).resize((550, 110)))
    helplogo = tk.Label(helpwindow, image=helpwindow.helplogo_img, bg="#D4D0C8")
    helplogo.place(x=20, y=50, width=550, height=110)
    sometext = tk.Label(helpwindow, text="Please wait while windows searches the help database...", wraplength=550, fg="#1a1a1a", bg="#D4D0C8")
    sometext.place(x=20, y=160, width=550, height=50)
    root.update()
    root.after(5000, help2)

def openhelp():
    global helpentry
    global helpwindow
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    helpwindow = tk.Frame(main_frame, bg="#D4D0C8", relief="groove", bd=2)
    helpwindow.place(x=0, y=0, width=600, height=370)
    bluething = tk.Frame(helpwindow, relief="groove", bd=2)
    bluething.place(x=0, y=0, width=600, height=30)
    windowname = tk.Label(helpwindow, text="Windows RFG Help", fg="#ffffff")
    windowname.place(x=0, y=0, width=140, height=30)
    closebutton = tk.Button(bluething, text="X", fg="#1a1a1a", bg="#D4D0C8", command=loadscreen2)
    closebutton.place(x=570, y=6, width=18, height=18)
    helpimagepath = os.path.join(BASE_DIR, "assets", "helplogo.png")
    helpwindow.helplogo_img = ImageTk.PhotoImage(Image.open(helpimagepath).resize((550, 110)))
    helplogo = tk.Label(helpwindow, image=helpwindow.helplogo_img, bg="#D4D0C8")
    helplogo.place(x=20, y=50, width=550, height=110)
    textthing = tk.Label(helpwindow, text="The updated Windows RFG help centre is easier than ever to use.\nType in some search terms regarding what you need help on and Windows RFG will be there to help.", wraplength=550, fg="#1a1a1a", bg="#D4D0C8")
    textthing.place(x=20, y=160, width=550, height=50)
    minortextthing = tk.Label(helpwindow, text="Search terms", fg="#1a1a1a", bg="#D4D0C8")
    minortextthing.place(x=20, y=240, width=110, height=30)
    searchbutton = tk.Button(helpwindow, text="Search", fg="#1a1a1a", bg="#D4D0C8", command=help1)
    searchbutton.place(x=460, y=240, width=110, height=30)
    helpentry = tk.Entry(helpwindow, fg="#1a1a1a", bg="#ffffff")
    helpentry.place(x=120, y=240, width=330, height=30)
    

def rebootactual():
    main_frame.destroy()
    taskbar.destroy()
    boot()

def reboot2():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), rebootactual()])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Windows is going to let you off this time... but dont think you'll get off so easy every time!", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), rebootactual()])
    okbutton1.place(x=55, y=100, width=70, height=20)
    root.update()

def reboot1():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, reboot2)])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="No... you're hiding something.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, reboot2)])
    okbutton1.place(x=55, y=100, width=70, height=20)
    root.update()

def reboot():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    root.update()
    time.sleep(3)
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, reboot1)])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Windows was unable to shut down. Please make sure there is no reason why this would happen and click OK.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, reboot1)])
    okbutton1.place(x=55, y=100, width=70, height=20)
    root.update()

def shutdownactual():
    for widget in root.winfo_children():
        widget.destroy()
    tk.Label(root, text="Windows RFG").pack(pady=5)
    tk.Label(root, text="Made by Aika").pack(pady=5)
    tk.Label(root, text="Original by James Cliffe").pack(pady=5)
    tk.Label(root, text="Hope you enjoyed!").pack(pady=5)
    tk.Button(root, text="Reboot", command=boot).pack(pady=5)

def shutdown6():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdownactual())])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Windows was unable to shut down.\nThis could be due to the buildup of limescale on your processor.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdownactual())])
    okbutton1.place(x=55, y=100, width=70, height=20)
    root.update()

def shutdown5():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown6())])
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Windows was unable to shut down.\nYou could have left a program on... is that what you've done? Is it?", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown6())])
    okbutton1.place(x=55, y=100, width=70, height=20)
    root.update()

def shutdown4():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Are you sure?\nFine... if you click yes now, Windows RFG will shut down now... honest.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    yesbutton1 = tk.Button(trollwindow1, text="Yes", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown5())])
    yesbutton1.place(x=15, y=100, width=70, height=20)
    nobutton1 = tk.Button(trollwindow1, text="No", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    nobutton1.place(x=100, y=100, width=70, height=20)
    root.update()

def shutdown3():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Are you sure?\nSurely you love Windows RFG more than this!", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    yesbutton1 = tk.Button(trollwindow1, text="Yes", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown4())])
    yesbutton1.place(x=15, y=100, width=70, height=20)
    nobutton1 = tk.Button(trollwindow1, text="No", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    nobutton1.place(x=100, y=100, width=70, height=20)
    root.update()

def shutdown2():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Are you sure?\nYou could go on paint and do some glorious artwork!", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    yesbutton1 = tk.Button(trollwindow1, text="Yes", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown3())])
    yesbutton1.place(x=15, y=100, width=70, height=20)
    nobutton1 = tk.Button(trollwindow1, text="No", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    nobutton1.place(x=100, y=100, width=70, height=20)
    root.update()
    
def shutdown1():
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Are you sure?\nWhy now, instead of shutting down, order some delicious food from our wide range?", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    yesbutton1 = tk.Button(trollwindow1, text="Yes", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown2())])
    yesbutton1.place(x=15, y=100, width=70, height=20)
    nobutton1 = tk.Button(trollwindow1, text="No", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    nobutton1.place(x=100, y=100, width=70, height=20)
    root.update()

def shutdown():
    closestart()
    for widget in main_frame.winfo_children():
        widget.destroy()
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Are you sure you want to quit this wonderful operating system? There is a high chance of your processor overheating.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    yesbutton1 = tk.Button(trollwindow1, text="Yes", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), root.after(3000, shutdown1())])
    yesbutton1.place(x=15, y=100, width=70, height=20)
    nobutton1 = tk.Button(trollwindow1, text="No", fg="#1a1a1a", bg="#D4D0C8", command=lambda: [trollwindow1.destroy(), loadscreen2()])
    nobutton1.place(x=100, y=100, width=70, height=20)
    root.update()

def openstart():
    global startmenu
    global startmenuopen
    startmenuopen = True
    startmenu = tk.Frame(root, bg="#D4D0C8")
    startmenu.place(x=0, y=70, width=240, height=300)
    startrfgimgpath = os.path.join(BASE_DIR, "assets", "startrfg.png")
    startmenu.startrfg_img = ImageTk.PhotoImage(Image.open(startrfgimgpath).resize((40, 300)))
    startmenurfg = tk.Label(startmenu, image=startmenu.startrfg_img, bg="#D4D0C8")
    startmenurfg.place(x=0, y=0, width=40, height=300)
    wordbtn = tk.Button(startmenu, text="Word", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=openword)
    wordbtn.place(x=40, y=0, width=200, height=30)
    updatebtn = tk.Button(startmenu, text="Windows Update", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=openupdate)
    updatebtn.place(x=40, y=30, width=200, height=30)
    crashbtn = tk.Button(startmenu, text="Crash", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=opencrash)
    crashbtn.place(x=40, y=60, width=200, height=30)
    solitairebtn = tk.Button(startmenu, text="Solitaire", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=opensolitaire)
    solitairebtn.place(x=40, y=90, width=200, height=30)
    foodbtn = tk.Button(startmenu, text="Order Food", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=openfood)
    foodbtn.place(x=40, y=120, width=200, height=30)
    iebtn = tk.Button(startmenu, text="Go Online", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=openie)
    iebtn.place(x=40, y=150, width=200, height=30)
    paintbtn = tk.Button(startmenu, text="Paint", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=openpaint)
    paintbtn.place(x=40, y=180, width=200, height=30)
    helpbtn = tk.Button(startmenu, text="Help", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=openhelp)
    helpbtn.place(x=40, y=210, width=200, height=30)
    rebootbtn = tk.Button(startmenu, text="Reboot", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=reboot)
    rebootbtn.place(x=40, y=240, width=200, height=30)
    shutdownbtn = tk.Button(startmenu, text="Shut Down", fg="#1a1a1a", bg="#D4D0C8", font=THEME_FONT, command=shutdown)
    shutdownbtn.place(x=40, y=270, width=200, height=30)
    root.update()

def closestart():
    global startmenu
    global startmenuopen
    startmenu.destroy()
    startmenuopen = False

def startbutton():
    if startmenuopen == False:
        openstart()
    else:
        closestart()

def troll10():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow10 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow10.place(x=240, y=240, width=180, height=130)
    trollblue10 = tk.Frame(trollwindow10, bg="#2a7de1", relief="raised")
    trollblue10.place(x=0, y=0, width=180, height=20)
    closebutton10 = tk.Button(trollblue10, text="X", fg="#1a1a1a", bg="#D4D0C8")
    closebutton10.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow10.mark10_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark10img = tk.Label(trollwindow10, image=trollwindow10.mark10_img, bg="#D4D0C8")
    mark10img.place(x=10, y=40, width=40, height=40)
    trolltext10 = tk.Label(trollwindow10, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext10.place(x=60, y=30, width=110, height=70)
    okbutton10 = tk.Button(trollwindow10, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow10.destroy)
    okbutton10.place(x=55, y=100, width=70, height=20)
    root.update()

def troll9():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow9 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow9.place(x=210, y=210, width=180, height=130)
    trollblue9 = tk.Frame(trollwindow9, bg="#2a7de1", relief="raised")
    trollblue9.place(x=0, y=0, width=180, height=20)
    closebutton9 = tk.Button(trollblue9, text="X", fg="#1a1a1a", bg="#D4D0C8")
    closebutton9.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow9.mark9_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark9img = tk.Label(trollwindow9, image=trollwindow9.mark9_img, bg="#D4D0C8")
    mark9img.place(x=10, y=40, width=40, height=40)
    trolltext9 = tk.Label(trollwindow9, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext9.place(x=60, y=30, width=110, height=70)
    okbutton9 = tk.Button(trollwindow9, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow9.destroy)
    okbutton9.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll10)

def troll8():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow8 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow8.place(x=180, y=180, width=180, height=130)
    trollblue8 = tk.Frame(trollwindow8, bg="#2a7de1", relief="raised")
    trollblue8.place(x=0, y=0, width=180, height=20)
    closebutton8 = tk.Button(trollwindow8, text="X", fg="#1a1a1a", bg="#D4D0C8")
    closebutton8.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow8.mark8_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark8img = tk.Label(trollwindow8, image=trollwindow8.mark8_img, bg="#D4D0C8")
    mark8img.place(x=10, y=40, width=40, height=40)
    trolltext8 = tk.Label(trollwindow8, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext8.place(x=60, y=30, width=110, height=70)
    okbutton8 = tk.Button(trollwindow8, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow8.destroy)
    okbutton8.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll9)

def troll7():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow7 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow7.place(x=150, y=150, width=180, height=130)
    trollblue7 = tk.Frame(trollwindow7, bg="#2a7de1", relief="raised")
    trollblue7.place(x=0, y=0, width=180, height=20)
    closebutton7 = tk.Button(trollblue7, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow7.destroy)
    closebutton7.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow7.mark7_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark7img = tk.Label(trollwindow7, image=trollwindow7.mark7_img, bg="#D4D0C8")
    mark7img.place(x=10, y=40, width=40, height=40)
    trolltext7 = tk.Label(trollwindow7, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext7.place(x=60, y=30, width=110, height=70)
    okbutton7 = tk.Button(trollwindow7, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow7.destroy)
    okbutton7.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll8)

def troll6():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow6 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow6.place(x=120, y=120, width=180, height=130)
    trollblue6 = tk.Frame(trollwindow6, bg="#2a7de1", relief="raised")
    trollblue6.place(x=0, y=0, width=180, height=20)
    closebutton6 = tk.Button(trollblue6, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow6.destroy)
    closebutton6.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow6.mark6_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark6img = tk.Label(trollwindow6, image=trollwindow6.mark6_img, bg="#D4D0C8")
    mark6img.place(x=10, y=40, width=40, height=40)
    trolltext6 = tk.Label(trollwindow6, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext6.place(x=60, y=30, width=110, height=70)
    okbutton6 = tk.Button(trollwindow6, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow6.destroy)
    okbutton6.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll7)

def troll5():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow5 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow5.place(x=90, y=90, width=180, height=130)
    trollblue5 = tk.Frame(trollwindow5, bg="#2a7de1", relief="raised")
    trollblue5.place(x=0, y=0, width=180, height=20)
    closebutton5 = tk.Button(trollblue5, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow5.destroy)
    closebutton5.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow5.mark5_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark5img = tk.Label(trollwindow5, image=trollwindow5.mark5_img, bg="#D4D0C8")
    mark5img.place(x=10, y=40, width=40, height=40)
    trolltext5 = tk.Label(trollwindow5, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8") 
    trolltext5.place(x=60, y=30, width=110, height=70)
    okbutton5 = tk.Button(trollwindow5, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow5.destroy)
    okbutton5.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll6)

def troll4():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow4 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow4.place(x=60, y=60, width=180, height=130)
    trollblue4 = tk.Frame(trollwindow4, bg="#2a7de1", relief="raised")
    trollblue4.place(x=0, y=0, width=180, height=20)
    closebutton4 = tk.Button(trollblue4, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow4.destroy)
    closebutton4.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow4.mark4_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark4img = tk.Label(trollwindow4, image=trollwindow4.mark4_img, bg="#D4D0C8")
    mark4img.place(x=10, y=40, width=40, height=40)
    trolltext4 = tk.Label(trollwindow4, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8") 
    trolltext4.place(x=60, y=30, width=110, height=70)
    okbutton4 = tk.Button(trollwindow4, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow4.destroy)
    okbutton4.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll5)

def troll3():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow3 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow3.place(x=30, y=30, width=180, height=130)
    trollblue3 = tk.Frame(trollwindow3, bg="#2a7de1", relief="raised")
    trollblue3.place(x=0, y=0, width=180, height=20)
    closebutton3 = tk.Button(trollblue3, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow3.destroy)
    closebutton3.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow3.mark3_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark3img = tk.Label(trollwindow3, image=trollwindow3.mark3_img, bg="#D4D0C8")
    mark3img.place(x=10, y=40, width=40, height=40)
    trolltext3 = tk.Label(trollwindow3, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext3.place(x=60, y=30, width=110, height=70)
    okbutton3 = tk.Button(trollwindow3, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow3.destroy)
    okbutton3.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll4)

def troll2():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow2 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow2.place(x=0, y=0, width=180, height=130)
    trollblue2 = tk.Frame(trollwindow2, bg="#2a7de1", relief="raised")
    trollblue2.place(x=0, y=0, width=180, height=20)
    closebutton2 = tk.Button(trollblue2, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow2.destroy)
    closebutton2.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow2.mark2_img = ImageTk.PhotoImage(Image.open(markpath).resize((40, 40)))
    mark2img = tk.Label(trollwindow2, image=trollwindow2.mark2_img, bg="#D4D0C8")
    mark2img.place(x=10, y=40, width=40, height=40)
    trolltext2 = tk.Label(trollwindow2, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext2.place(x=60, y=30, width=110, height=70)
    okbutton2 = tk.Button(trollwindow2, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow2.destroy)
    okbutton2.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(50, troll3)

def troll1():
    errorsoundpath = os.path.join(BASE_DIR, "assets", "error.mp3")
    pygame.mixer.music.load(errorsoundpath)
    pygame.mixer.music.play(loops=0)
    trollwindow1 = tk.Frame(main_frame, bg="#D4D0C8", relief="raised")
    trollwindow1.place(x=210, y=135, width=180, height=130)
    trollblue1 = tk.Frame(trollwindow1, bg="#2a7de1", relief="raised")
    trollblue1.place(x=0, y=0, width=180, height=20)
    closebutton1 = tk.Button(trollblue1, text="X", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    closebutton1.place(x=161, y=1, width=18, height=18)
    markpath = os.path.join(BASE_DIR, "assets", "mark.png")
    trollwindow1.mark1_img = ImageTk.PhotoImage(Image.open(markpath).resize((40,40)))
    mark1img = tk.Label(trollwindow1, image=trollwindow1.mark1_img, bg="#D4D0C8")
    mark1img.place(x=10, y=40, width=40, height=40)
    trolltext1 = tk.Label(trollwindow1, text="Required dll:\nwindows.dll\nhas been found. so windows has deleted it.", wraplength=105, font=("Helvetica", 7), fg="#1a1a1a", bg="#D4D0C8")
    trolltext1.place(x=60, y=30, width=110, height=70)
    okbutton1 = tk.Button(trollwindow1, text="OK", fg="#1a1a1a", bg="#D4D0C8", command=trollwindow1.destroy)
    okbutton1.place(x=55, y=100, width=70, height=20)
    root.update()
    root.after(4000, troll2)

def loadscreen2():
    global clock
    global taskbar
    global main_frame
    for widget in main_frame.winfo_children():
        widget.destroy()
    for widget in taskbar.winfo_children():
        widget.destroy()
    taskbar = tk.Frame(root, bg="#D4D0C8")
    taskbar.place(x=0, y=370, width=600, height=30)
    main_frame = tk.Frame(root, bg=THEME_BG)
    main_frame.place(x=0, y=0, width=600, height=370)
    startbtnimagepath = os.path.join(BASE_DIR, "assets", "startbutton.png")
    taskbar.startbtn_img = ImageTk.PhotoImage(Image.open(startbtnimagepath).resize((100, 20)))
    startbtn = tk.Button(taskbar, image=taskbar.startbtn_img, bg="#D4D0C8", command=startbutton)
    startbtn.place(x=10, y=5, width=100, height=20)
    clock = tk.Label(taskbar, text="6:39 PM", fg=THEME_FG, bg="#D4D0C8")
    clock.place(x=500, y=2, width=90, height=26)

    mycptimgpath = os.path.join(BASE_DIR, "assets", "mycomputer.png")
    main_frame.mycpt_img = ImageTk.PhotoImage(Image.open(mycptimgpath).resize((50, 50)))
    mycpt = tk.Button(main_frame, image=main_frame.mycpt_img, bg=THEME_BG, command=mycomputer)
    mycpt.place(x=10, y=10, width=50, height=50)

    mydocsimgpath = os.path.join(BASE_DIR, "assets", "mydocuments.png")
    main_frame.mydocs_img = ImageTk.PhotoImage(Image.open(mydocsimgpath).resize((50, 50)))
    mydocs = tk.Button(main_frame, image=main_frame.mydocs_img, bg=THEME_BG, command=mydocuments)
    mydocs.place(x=10, y=70, width=50, height=50)

    recycleimgpath = os.path.join(BASE_DIR, "assets", "recyclebin.png")
    main_frame.recycle_img = ImageTk.PhotoImage(Image.open(recycleimgpath).resize((50, 50)))
    recycle = tk.Button(main_frame, image=main_frame.recycle_img, bg=THEME_BG, command=recyclebin)
    recycle.place(x=10, y=130, width=50, height=50)

    wmpimgpath = os.path.join(BASE_DIR, "assets", "wmp.png")
    main_frame.wmp_img = ImageTk.PhotoImage(Image.open(wmpimgpath).resize((50, 50)))
    wmp = tk.Button(main_frame, image=main_frame.wmp_img, bg=THEME_BG, command=openwmplayer)
    wmp.place(x=10, y=190, width=50, height=50)

    updatetime()

def loadscreen1():
    global clock
    global taskbar
    global main_frame
    taskbar = tk.Frame(root, bg="#D4D0C8")
    taskbar.place(x=0, y=370, width=600, height=30)
    main_frame = tk.Frame(root, bg=THEME_BG)
    main_frame.place(x=0, y=0, width=600, height=370)
    for widget in main_frame.winfo_children():
        widget.destroy()
    for widget in taskbar.winfo_children():
        widget.destroy()

    bootsoundpath = os.path.join(BASE_DIR, "assets", "boot.mp3")
    pygame.mixer.music.load(bootsoundpath)
    pygame.mixer.music.play(loops=0)
    startbtnimagepath = os.path.join(BASE_DIR, "assets", "startbutton.png")
    taskbar.startbtn_img = ImageTk.PhotoImage(Image.open(startbtnimagepath).resize((100, 20)))
    startbtn = tk.Button(taskbar, image=taskbar.startbtn_img, bg="#D4D0C8", command=startbutton)
    startbtn.place(x=10, y=5, width=100, height=20)
    clock = tk.Label(taskbar, text="6:39 PM", fg=THEME_FG, bg="#D4D0C8")
    clock.place(x=500, y=2, width=90, height=26)

    mycptimgpath = os.path.join(BASE_DIR, "assets", "mycomputer.png")
    main_frame.mycpt_img = ImageTk.PhotoImage(Image.open(mycptimgpath).resize((50, 50)))
    mycpt = tk.Button(main_frame, image=main_frame.mycpt_img, bg=THEME_BG, command=mycomputer)
    mycpt.place(x=10, y=10, width=50, height=50)

    mydocsimgpath = os.path.join(BASE_DIR, "assets", "mydocuments.png")
    main_frame.mydocs_img = ImageTk.PhotoImage(Image.open(mydocsimgpath).resize((50, 50)))
    mydocs = tk.Button(main_frame, image=main_frame.mydocs_img, bg=THEME_BG, command=mydocuments)
    mydocs.place(x=10, y=70, width=50, height=50)

    recycleimgpath = os.path.join(BASE_DIR, "assets", "recyclebin.png")
    main_frame.recycle_img = ImageTk.PhotoImage(Image.open(recycleimgpath).resize((50, 50)))
    recycle = tk.Button(main_frame, image=main_frame.recycle_img, bg=THEME_BG, command=recyclebin)
    recycle.place(x=10, y=130, width=50, height=50)

    wmpimgpath = os.path.join(BASE_DIR, "assets", "wmp.png")
    main_frame.wmp_img = ImageTk.PhotoImage(Image.open(wmpimgpath).resize((50, 50)))
    wmp = tk.Button(main_frame, image=main_frame.wmp_img, bg=THEME_BG, command=openwmplayer)
    wmp.place(x=10, y=190, width=50, height=50)

    openstart()
    closestart()

    updatetime()
    root.update()
    root.after(6000, troll1)

def updatetime():
    global clock
    currenttime = strftime('%I:%M %p')
    clock.config(text=currenttime)
    clock.after(1000, updatetime)

def boot():
    bootsplashpath = os.path.join(BASE_DIR, "assets", "bootsplash.png")
    root.bootsplash_img = ImageTk.PhotoImage(Image.open(bootsplashpath).resize((600,400)))
    bootsplash = tk.Label(root, image=root.bootsplash_img)
    bootsplash.place(x=0, y=0, width=600, height=400)
    root.update()
    root.after(3000, loadscreen1)


root = tk.Tk()
root.geometry("600x400")
root.title("Windows RFG")
root.configure(bg=THEME_BG)
root.option_add("*background", THEME_BG)
root.option_add("*foreground", THEME_FG)
root.option_add("*font", THEME_FONT)
root.option_add("*Entry.background", THEME_FIELD_BG)
root.option_add("*Text.background", THEME_FIELD_BG)
root.option_add("*Listbox.background", THEME_FIELD_BG)
root.option_add("*Button.background", THEME_ACCENT)
root.option_add("*Button.foreground", THEME_ACCENT_FG)
style = ttk.Style()
try:
    style.theme_use("clam")
except tk.TclError:
    pass
style.configure(".", background=THEME_BG, foreground=THEME_FG, font=THEME_FONT)
pygame.mixer.init()
boot()
root.mainloop()
