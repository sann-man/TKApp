import tkinter as tk 
from tkinter import ttk 
from tkinter import * 
import customtkinter
from ui import button_styles, back_button_styles
from ui import history_header_quote


time_periods = [1600, 1650, 1700, 1750, 1800, 1850, 1900, 1950, 2000, 2025]     


class HistoryPage(tk.Frame): 
    def __init__(self, parent, controller):
        tk.Frame.__init__(self, parent) 

        home_button = customtkinter.CTkButton(self, text = "◄", 
                                              command = lambda : controller.show_frame("ResearchPage"), 
                                              **back_button_styles) 
        home_button.pack(side = tk.TOP, anchor = tk.NW) 
       
        history_label = Label(self, text = "History 🌎", font = ("Arial", 24, "bold"))
        history_label.pack()

        quote = Label(self, width = 100, wraplength= 500, justify = 'left', text = history_header_quote) 
        quote.pack() 
        
        # Time periods 

        g_col = 0
        g_row = 0
        history_buttons_frame = Frame(self)

        for t in time_periods: 
            tp_button = customtkinter.CTkButton(history_buttons_frame, text = t, command = lambda i=t : controller.show_frame(i), width = 75, height = 30,  
                                                    corner_radius = 5, fg_color = 'black', text_color = 'white', 
                                                    border_width = 1, border_color = 'gray', hover_color = 'gray', font = ("Arial", 16, "bold") ) 

            tp_button.grid(row = g_row, column = g_col, padx = 5, pady = 10)
            if(g_col >= 5): 
                g_col = 0
                g_row += 1
            else: 
                g_col += 1

            # Create pages (FRAME) for each 

        history_buttons_frame.pack()
        


class TimePeriods(tk.Frame): 
    def __init__(self, parent, controller, time_period): 
        tk.Frame.__init__(self, parent)

        home_button = customtkinter.CTkButton(self, text = "◄", 
                                              command = lambda : controller.show_frame("ResearchPage"), 
                                              **back_button_styles) 
        home_button.pack(side = tk.TOP, anchor = tk.NW) 
       
        period_label = Label(self, text = f"{time_period} - {time_period + 50}", font = ("Arial", 24, "bold")) 
        period_label.pack() 

        # ADD NEW EVENT 

        # EVENT Gets year  
            # Add Year to chronological orderered list (vertical) 
            # Event description
            # Clickable pop up window instead of different page 
        


