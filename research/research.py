import tkinter as tk 
from tkinter import ttk
from tkinter import *
import customtkinter
from ui import button_styles, back_button_styles, main_button_styles


# Research will allow me to Research thing like
    # History 
    # GeoPolitics 
    # Investing 



class ResearchPage(tk.Frame):
    def __init__(self, parent, controller): 

        tk.Frame.__init__(self, parent)  
        # HOME BUTTON 
        home_button = customtkinter.CTkButton(self, text = "◄", command = lambda : controller.show_frame("MainPage"), **back_button_styles) 
        home_button.pack(side = tk.TOP, anchor = tk.NW) 


        r_label = Label(self, text = "Research 🔎", font = ("Arial", 24, "bold"))
        r_label.pack(pady = 10) 
        # Options 

        # History 
        history_button = customtkinter.CTkButton(self, text = "History          🌎", command = lambda : controller.show_frame("HistoryPage"), 
                                                **main_button_styles)

        history_button.pack(pady = 20) 
        # Geo-politics 
        geo_button = customtkinter.CTkButton(self, text     = "Geo-Politics    🗺️", command = lambda : controller.show_frame("HistoryPage"), 
                                                **main_button_styles)

        geo_button.pack(pady = 10) 






    
