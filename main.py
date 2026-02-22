import customtkinter as ctk
from tkinter import filedialog


from reportlab.lib.pagesizes import landscape
from reportlab.pdfgen import canvas
from num2words import num2words
from datetime import datetime
import pandas as pd
import subprocess
import time
import os

# Constants size,values,names and path
PRINTER_NAME = "EPSON L380 Series" 
PRINTER_PATH = r'C:\Program Files\Adobe\Acrobat DC\Acrobat\Acrobat.exe'
# OUTPUT_PATH = f"F:/Printer_software/pdf_output"

# Cheque Sizes 
CHEQUE_WIDTH = 600
CHEQUE_HEIGHT = 250

# Positions
NAME_X = 60
NAME_Y = 180

AMOUNT_NUM_X = 450
AMOUNT_NUM_Y = 180

AMOUNT_WORDS_X = 60
AMOUNT_WORDS_Y = 150

PROGRAMER_NAME = "Prince vaishnav"

win = ctk.CTk()
win.title("Auto Cheque print")
win.geometry("300x300+700+200")
win.maxsize(height=500,width=500)
win.minsize(height=500,width=500)
win.resizable(True,True)

name_capital = ctk.StringVar()

def makeUpper(*args):
    curr = name_capital.get()
    name_capital.set(curr.upper())

name_capital.trace_add("write",makeUpper)


amount_var =ctk.StringVar()
def convert(*args):
    value = amount_var.get()
    if value.isdigit():
        number = int(value)
        global word
        word = num2words(number, lang ='en').upper() + " ONLY"
        numToword_label.configure(text=word)
    else:
        numToword_label.columnconfigure(text="")

amount_var.trace_add("write",convert)

def print_pdf():
     name = userName_input.get()
     amount = amount_input.get()
     file_name = f"F:/Printer_software/pdf_output/Cheq451.pdf"
     c = canvas.Canvas(file_name, pagesize=(CHEQUE_WIDTH,CHEQUE_HEIGHT))
     c.drawString(NAME_X, NAME_Y, name)
     c.drawString(AMOUNT_NUM_X, AMOUNT_NUM_Y,str(amount))
     c.drawString(AMOUNT_WORDS_X,AMOUNT_WORDS_Y,word)
     c.save()
     print(f"Cheque generated for {name} .......")
     print(" Cheques genrated successfully !\n")
     # Use subprocess.Popen() /subprocess.run to terminate automatic 
     subprocess.Popen([
        PRINTER_PATH,'/t',file_name,PRINTER_NAME
     ])  

def self():
    name = userName_input.get()
    amount = amount_input.get()
    print(name)
    print(amount)
    print(word)
    print(amount_var)

nameLabel = ctk.CTkLabel(win, text = "Pay to : ",font=("segoe ui",20,"bold"),
                         text_color="black")
nameLabel.place(relx=0.1, rely=0.2)

userName_input = ctk.CTkEntry(win,placeholder_text="Enter name..... ",
                        width=300 ,textvariable=name_capital,
                        font=("segoe ui",18),
                        border_width=1,
                        text_color="black")
userName_input.place(relx=0.3, rely=0.2)


amountLabel = ctk.CTkLabel(win,text="Amount : ",font=("segoe ui",20,"bold"),
                         text_color="black")
amountLabel.place(relx=0.1, rely=0.3)

amount_input = ctk.CTkEntry(win,textvariable=amount_var,
                        placeholder_text="Enter amount ..... ",
                        width=300 ,
                        font=("segoe ui",18),
                        border_width=1,
                        text_color="black")
amount_input.place(relx=0.3, rely=0.3)


numToword_label = ctk.CTkLabel(win,text="IN WORDS : ",
                            font=("segoe ui",14,"bold"),
                            text_color="black")
numToword_label.place(relx=0.1, rely=0.4)

numToword_label = ctk.CTkLabel(win, text="",
                               wraplength=350,
                               font=("segoe ui",14,"bold"),
                         text_color="black")
numToword_label.place(relx=0.3, rely=0.4)

print_button = ctk.CTkButton(win,text="Print Cheques",
                       width=150,height=40,
                       font=("",20),
                       command=print_pdf)
print_button.place(x=320,y=420)

close_button = ctk.CTkButton(win,text="Close",
                       width=100,height=40,
                       font=("",20),
                       text_color="black",
                       fg_color="red",
                       command=win.destroy)
close_button.place(x=200,y=420)

win.mainloop()





        
        
