import tkinter as tk
from tkinter import ttk 
from tkinter import * 
import customtkinter

class LoginPage(tk.Frame): 
    def __init__(self, parent, controller): 
        tk.Frame.__init__(self, parent) 

        password = 'password'
        user_password = ''

        entry = customtkinter.CTkEntry(self, show = '•') 
        entry.pack(pady = 10) 

     
        def check_passwords_match(): 
            user_password = entry.get() 
            if password == user_password: 
                controller.show_frame("MainPage")
                print("Debug: Passwords match") 
            else:
                print("Debug: Passwords don't match")

        sub_button = customtkinter.CTkButton(self, text = "Submit", command = check_passwords_match)
        sub_button.pack() 