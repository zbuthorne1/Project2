from tkinter import *
from logic import Logic
class Gui:
    def __init__(self, window):
        self.window = window
        self.logic = Logic(self)
        self.frame_name = Frame(self.window)
        self.label_title = Label(self.frame_name, text='Grade App')
        self.label_title.pack(padx=20, anchor='n')
        self.label_name = Label(self.frame_name, text='Student Name')
        self.entry_name = Entry(self.frame_name, width=40)
        self.label_name.pack(padx=20, side='left')
        self.entry_name.pack(padx=20, side='left')
        self.frame_name.pack(anchor='w', pady=5)
        #Label Number Grades
        self.frame_attempt = Frame(self.window)
        self.label_attempt = Label(self.frame_attempt, text='Attempts')
        self.entry_attempt = Entry(self.frame_attempt, width=40)
        self.label_attempt.pack(padx=20, side='left')
        self.entry_attempt.bind("<Return>", self.logic.grade)
        self.entry_attempt.pack(padx=20, side='left')
        self.frame_attempt.pack(anchor='w', pady=10)

        # Grade 1
        self.frame_one = Frame(self.window)
        self.label_one = Label(self.frame_one, text='Grade 1')
        self.entry_one = Entry(self.frame_one, width=40)
        self.label_one.pack(padx=20, side='left')
        self.entry_one.pack(padx=20, side='left')


        # Grade 2
        self.frame_two = Frame(self.window)
        self.label_two = Label(self.frame_two, text='Grade 2')
        self.entry_two = Entry(self.frame_two, width=40)
        self.label_two.pack(padx=20, side='left')
        self.entry_two.pack(padx=20, side='left')


        # Grade 3
        self.frame_three = Frame(self.window)
        self.label_three = Label(self.frame_three, text='Grade 3')
        self.entry_three = Entry(self.frame_three, width=40)
        self.label_three.pack(padx=20, side='left')
        self.entry_three.pack(padx=20, side='left')


        # Grade 4
        self.frame_four = Frame(self.window)
        self.label_four = Label(self.frame_four, text='Grade 4')
        self.entry_four = Entry(self.frame_four, width=40)
        self.label_four.pack(padx=20, side='left')
        self.entry_four.pack(padx=20, side='left')


        # Results label
        self.frame_result = Frame(self.window)
        self.label_result = Label(self.frame_result, text='')
        self.label_result.pack(pady=10)
        self.frame_result.pack()


        self.label_result = Label(self.window, text='')
        self.label_result.pack(pady=10)

        self.button_compute = Button(self.window, text='SUBMIT', command=self.logic.name)
        self.button_compute.pack(pady=10)





