import tkinter as tk
import customtkinter 
from tkinter import *
from tkinter import ttk 
from login import LoginPage
from PIL import Image, ImageTk
import sv_ttk

# FINANCE PAGES
from finances.finances import FinancePage

# RESEARCH PAGES
from research.research import ResearchPage
from research.history import HistoryPage, TimePeriods, time_periods

# STUDY PAGES
from study.study import StudyPage

# UI
import sv_ttk.theme
from ui import main_button_styles

class TheApp(tk.Tk): 
    def __init__(self, *args, **kwargs): 
        
        tk.Tk.__init__(self, *args, **kwargs)

        # create the app container 
        container = tk.Frame(self, width = 300, height = 400, padx=100, pady = 30)
        container.pack(side = "top", fill = "both", expand = "true") 

        container.grid_rowconfigure(0, weight = 1)
        container.grid_columnconfigure(0, weight = 1)

        self.frames = {} # intializing the frames into an empty array 

        for F in (LoginPage, MainPage, FinancePage, ResearchPage, StudyPage, HistoryPage):
 
            frame = F(container, self)  
            
            self.frames[F.__name__] = frame 

            frame.grid(row = 0, column = 0, sticky ="nsew")

        for T in time_periods: 
            print(T) 
            frame = TimePeriods(container, self, T)
            self.frames[T] = frame
            frame.grid(row = 0, column = 0, sticky ="nsew")


        self.show_frame("LoginPage")

    def show_frame(self, cont): 
        frame = self.frames[cont]
        frame.tkraise() 


class MainPage(tk.Frame):
    def __init__(self, parent,  controller): 
        tk.Frame.__init__(self, parent) 
        center_frame = tk.Frame(self) 
        center_frame.pack(expand = True, fill = 'none')

        label = ttk.Label(center_frame, text = "", font = ("Arial", 32, "bold")) 
        label.pack()
        print("Debug: welcome function exectued")

        # MAIN MENU OPTIONS
        # 1. Finances  
        fin_btn = customtkinter.CTkButton(center_frame, **main_button_styles,      
                                           text = "Finances     💵", command = lambda: controller.show_frame("FinancePage")) 
        fin_btn.pack(pady = 10) 

        # 2. Research     
        research_btn = customtkinter.CTkButton(center_frame, **main_button_styles, 
                                               text = "Reasearch    🔍", command = lambda: controller.show_frame("ResearchPage")) 

        research_btn.pack(pady = 10)  

        # 3. Study
        # 2. Research     
        study_btn = customtkinter.CTkButton(center_frame, **main_button_styles,    
                                            text = "Study           🧠", command = lambda: controller.show_frame("StudyPage")) 

        study_btn.pack(pady = 10)  
        




if __name__ == "__main__":

    app = TheApp() 
    sv_ttk.set_theme("dark")
    app.mainloop()
