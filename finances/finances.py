import tkinter as tk
import customtkinter 
from tkinter import *
from tkinter import ttk 
from ui import button_styles, back_button_styles, background
import json 
import matplotlib.pyplot as plt 
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
from matplotlib.figure import Figure


class FinancePage(tk.Frame): 
   
    def __init__(self, parent, controller): 
        # from app import MainPage
        tk.Frame.__init__(self, parent) 
        # HOME BUTTON 
        home_button = customtkinter.CTkButton(self, text = "◄", command = lambda : controller.show_frame("MainPage"), **back_button_styles) 
        home_button.pack(side = tk.TOP, anchor = tk.NW) 

        label = Label(self, text = "Finances 💵", font = ("Arial", 24, "bold"))
        label.pack()

        # NETWORTH
        with open('finances/accounts.json', 'r') as accounts_f: 
            account_data = json.load(accounts_f) 

        print(account_data)

        nw = 0
        for value in account_data.values():
            print(value)
            nw += value
        nw_label = Label(self, text=f"Networth: ${nw}", font = ("Arial", 20, "bold")) 
        nw_label.pack(pady = 10) 


        # FINANCE FRAME
        finance_frame = Frame(self) 


        # BUDGET

        with open('finances/budget.json', 'r') as budget_f: 
            budget_data = json.load(budget_f) 

        budget_frame = customtkinter.CTkFrame(finance_frame, border_color='gray', border_width=1, fg_color='black', corner_radius=5)

            # Income 
        income_frame = tk.Frame(budget_frame, **background)
        income_title = Label(income_frame, text = "Income", font = ("Arial", 20, "underline", "bold"), 
                             anchor = "w", **background, fg = "lightgreen")

        income_title.pack(pady = 5, fill = "x")
        income_data = budget_data['income']
        total_income = 0
        for key, income_ammount in income_data.items(): 
            total_income += income_ammount
            income_type_label = Label(income_frame, text = f" {key}: ${income_ammount }", font = ("Arial", 12, "bold"), anchor="w", **background)
            income_type_label.pack(padx = 5, pady = 5, fill = "x")
        
        total_income_label = Label(income_frame, text = f"Total income: {total_income}", **background, 
                                                 font = ("Arial", 14, "bold"), fg = "lightgreen")
        total_income_label.pack()
        income_frame.grid(row = 0, column = 0, sticky="n", padx= 10, pady = 10)

            # EXPENSES
        expense_frame = Frame(budget_frame, **background)
        expense_title = Label(expense_frame, text = "Expense", font = ("Arial", 20, "underline", "bold"), 
                              anchor = "w", **background, fg = "#FF474D")
        expense_title.pack(pady = 5, fill = "x")
        expense_data = budget_data['expenses']

        total_expense = 0
        for key, expense_ammount in expense_data.items(): 
            total_expense += expense_ammount
            expense_type_label = Label(expense_frame, text = f" {key}: ${expense_ammount}", 
                                       font = ("Arial", 12, "bold"), anchor="w", **background)
            expense_type_label.pack(padx = 5, pady = 5, fill = "x")

        total_expense_label = Label(expense_frame, text = f"Total income: {total_expense}", **background, 
                                                 font = ("Arial", 14, "bold"), fg = "#FF474D")
        total_expense_label.pack()
        
        expense_frame.grid(row = 0, column = 1, sticky = "n", padx= 10, pady = 10)
        # budget_frame.pack(side = tk.LEFT, anchor = tk.W)
        budget_frame.grid(row = 0, column = 0)



        # ACCOUNTS 
        # create buttons dynamically based on the accounts in the json file 
        acc_btn_row = 0
        acc_btn_col = 0
        accounts = []
        ammounts = []

        account_frame = Frame(finance_frame)   

        for account, ammount in account_data.items(): 
            account_button_frame = customtkinter.CTkFrame(account_frame)
            account_button_name = customtkinter.CTkLabel(account_button_frame, text = f"{account}", anchor = "w", font = ("Arial", 18, "bold"), width= 100, height = 30)
            account_button_ammount = customtkinter.CTkLabel(account_button_frame, text = f"{ammount}", anchor='w', font = ("Arial", 16, "bold"), text_color = "lightgreen")
            account_button_name.pack(fill = "x", padx = 10, pady = 10) 
            account_button_ammount.pack(fill = "x", padx = 10, pady = 10)

            account_button_frame.grid(row = acc_btn_row, column = 0,  padx = 10, pady = 10, sticky = "w")
            accounts.append(account)
            ammounts.append(int(ammount)) 
            acc_btn_row += 1
            print(account) 

       
        account_frame.grid(row = 0, column = 1, padx = 10, pady = 10)

        



            # PIE CHART GRAPHICAL BREAKDOWN

        # fig = Figure(figsize = (5, 4))
        # acc_pie = fig.add_subplot(111)
        
        # print(ammounts, accounts)
        # acc_pie.pie(ammounts, labels = accounts, autopct='%1.1f%%', startangle=90 )
        # # acc_pie.title("Account breakdown")
        # acc_pie.axis("equal") 

        #         # creating the tkinter canvas
        # canvas = FigureCanvasTkAgg(fig, master = account_frame)
        # canvas.draw() 

        # canvas.get_tk_widget().grid(row = 0, column = 1)

        # PROJECTIONS 

    

        finance_frame.pack() 