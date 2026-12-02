# Rg, DEV128, Fall 2026
# Lab 4 - Exercise 18-1: Future Value GUI Program

import tkinter as tk
from tkinter import ttk, messagebox 
import locale

from business import Investment

class FutureValueFrames(ttk.Frame):
    def __init__(self, parent):
        ttk.Frame.__init__(self, parent, padding="10 10 10 10")
        self.parent = parent
        self.pack()

        # Display two FutureValueFrame objects side by side
        FutureValueFrame(self).grid(column=0, row=0)
        FutureValueFrame(self).grid(column=1, row=0)

        # Add a single Exit button below both frames
        ttk.Button(self, text="Exit", command=self.parent.destroy).grid(
            column=0, row=1, columnspan=2, sticky=tk.E, padx=15, pady=5)

class FutureValueFrame(ttk.Frame):
    def __init__(self, parent):
        ttk.Frame.__init__(self, parent, padding="10 10 10 10")
        self.parent = parent
        self.investment = Investment()
        self.message = ""
        
        locale.setlocale(locale.LC_ALL, 'en_US')        

        self.monthlyInvestment = tk.StringVar()
        self.yearlyInterestRate = tk.StringVar()
        self.years = tk.StringVar()
        self.futureValue = tk.StringVar()

        self.initComponents()

    def initComponents(self):
        ttk.Label(self, text="Monthly Investment:").grid(column=0, row=0, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.monthlyInvestment).grid(column=1, row=0)

        ttk.Label(self, text="Yearly Interest Rate:").grid(column=0, row=1, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.yearlyInterestRate).grid(column=1, row=1)

        ttk.Label(self, text="Years:").grid(column=0, row=2, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.years).grid(column=1, row=2)

        ttk.Label(self, text="Future Value:").grid(column=0, row=3, sticky=tk.E)
        ttk.Entry(self, width=25, textvariable=self.futureValue, state="readonly").grid(column=1, row=3)

        self.makeButtons()

        for child in self.winfo_children():
            child.grid_configure(padx=5, pady=3)

    def makeButtons(self):
        buttonFrame = ttk.Frame(self)
        buttonFrame.grid(column=0, row=4, columnspan=2, sticky=tk.E)

        ttk.Button(buttonFrame, text="Calculate", command=self.calculate).grid(column=0, row=0, padx=5)
        ttk.Button(buttonFrame, text="Clear", command=self.clear).grid(column=1, row=0)

    def clear(self):
        self.monthlyInvestment.set("")
        self.yearlyInterestRate.set("")
        self.years.set("")
        self.futureValue.set("")

    def get_float(self, val, fieldName):
        try:
            return float(val)
        except ValueError:
            self.message += f"{fieldName} must be a valid number.\n"

    def get_int(self, val, fieldName):
        try:
            return int(val)
        except ValueError:
            self.message += f"{fieldName} must be a valid whole number.\n"

    def calculate(self):
        self.message = "" 
        self.investment.monthlyInvestment = self.get_float(self.monthlyInvestment.get(), "Monthly investment")
        self.investment.yearlyInterestRate = self.get_float(self.yearlyInterestRate.get(), "Yearly interest rate")
        self.investment.years = self.get_int(self.years.get(), "Years")

        if self.message == "":
            self.futureValue.set(locale.currency(self.investment.calculateFutureValue(), grouping=True))
        else:
            messagebox.showerror("Error", self.message)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("Future Value Calculator")
    FutureValueFrames(root)
    root.mainloop()
