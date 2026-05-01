import csv
class Logic:
    def __init__(self, gui):
        self.gui = gui
    def grade(self, event=None):
        """
        Checks entry in number of grades
        function and packs the corresponding frame
        amounts
        """
        try:
            num = int(self.gui.entry_attempt.get())
            self.gui.frame_one.pack_forget()
            self.gui.frame_two.pack_forget()
            self.gui.frame_three.pack_forget()
            self.gui.frame_four.pack_forget()
            self.gui.button_compute.pack_forget()
            self.gui.label_result.pack_forget()

            if num >= 1:
                self.gui.frame_one.pack(anchor='w', pady=5)
            if num >= 2:
                self.gui.frame_two.pack(anchor='w', pady=5)
            if num >= 3:
                self.gui.frame_three.pack(anchor='w', pady=5)
            if num >= 4:
                self.gui.frame_four.pack(anchor='w', pady=5)
            self.gui.label_result.config(fg='red')
            self.gui.label_result.pack(pady=10)
            self.gui.button_compute.pack(pady=10)
        except ValueError:
            self.gui.label_result.config(text='Grade must be a number', fg="red")

    def name(self):
        try:
            """
            Checks validity of name entry
            """
            name = self.gui.entry_name.get().strip()
            if name == '':
                self.gui.label_result.config(text="Error: Student Name required", fg="red")
                return
            elif name.isdigit() == True:
                self.gui.label_result.config(text='Enter a Name With no Numbers', fg="red")
                return
            """
            Checks grade entry validity
            sets unentered grade value to 0
            """

            grade_1 = (self.gui.entry_one.get())
            if grade_1 == '':
                self.gui.label_result.config(text='Must enter attempts and press enter', fg="red")
                return
            else:
                grade_1 = int(grade_1)
            grade_2 = int(self.gui.entry_two.get() or 0)
            grade_3 = int(self.gui.entry_three.get() or 0)
            grade_4 = int(self.gui.entry_four.get() or 0)
            if grade_1 < 0 or grade_2 < 0 or grade_3 < 0 or grade_4 < 0:
                self.gui.label_result.config(text = 'Grade can not be negative', fg="red")
                return
            elif grade_1 > 100 or grade_2 > 100 or grade_3 > 100 or grade_4 > 100:
                self.gui.label_result.config(text = 'Grade can not be greater than 100', fg="red")
                return
            """
            Sends grade information to csv
            file if csv file doesn't
            exist creates a header row
            also determines highest grade
            """
            highest_grade = max(grade_1, grade_2, grade_3, grade_4)
            file_name = 'grade.csv'
            exists = True
            try:
                with open(file_name, 'r'):
                    pass
            except FileNotFoundError:
                exists = False

            with open(file_name, 'a', newline='') as file:
                writer = csv.writer(file)
                if not exists:
                    writer.writerow(['Name', 'Grade 1', 'Grade 2', 'Grade 3', 'Grade 4', 'Highest'])
                writer.writerow([name, grade_1, grade_2, grade_3, grade_4, highest_grade])
            self.gui.label_result.config(text='Grades successfully submitted', fg="green")
        except ValueError:
            self.gui.label_result.config(text='Grade must be a number', fg="red")