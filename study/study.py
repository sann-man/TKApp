import tkinter as tk 
from tkinter import ttk 
from tkinter import * 
import customtkinter 
import time 
from ui import button_styles, back_button_styles


class StudyPage(tk.Frame): 
    def __init__(self, parent, controller): 

        tk.Frame.__init__(self, parent)
        study_label = tk.Label(self, text = "Study", font= ("Times New Roamn", 16, "bold"), pady = 10 )
            

        home_button =  customtkinter.CTkButton(self, text = "◄", command = lambda : controller.show_frame("MainPage"), **back_button_styles)

        pomodoro_button =  customtkinter.CTkButton(self, text = "Pomodoro ⏲️", **button_styles) 
        
        # pack everything 
        home_button.pack(pady = 10, side = tk.TOP, anchor  = NW) 
        study_label.pack() 
        pomodoro_button.pack() 




