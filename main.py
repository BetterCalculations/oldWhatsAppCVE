from tkinter import *
from tkinter import messagebox as msg

window = Tk()


class App:
    def __init__(self, m):
        self.window_master = m
        self.overline = Label(self.window_master, text="WhatsApp Loggtool old cve", font=("Arial", 20))
        self.number_label = Label(self.window_master,text="Target:", font=("Arial", 15))
        self.number_target = Entry(self.window_master, font=("Arial", 20))
        self.refence_1 = "Mobiltelefon vergessen oder gestohlen"
        self.sentence = "Guten Tag liebes Whatsteam.\nmein Telefon wurde geklaut, dies ist meine Nummer:"
        self.text = f"Betreff: {self.refence_1}" + "\n"*2 + self.sentence
        self.textbox_object = None
        self.button_create = Button(self.window_master, text="Create text", font=("Arial", 12))
        self.button_delete = Button(self.window_master, text="delete text", font=("Arial", 12))

    def reset_text(self):
        self.text = f"Betreff: {self.refence_1}" + "\n"*2 + self.sentence

    def draw_gui(self):
        self.overline.pack()
        self.number_label.pack()
        self.number_target.pack()
        self.button_create.config(command=self.create_log_text)
        self.button_delete.config(command=self.delete_log_text)
        self.button_create.pack()
        self.button_delete.pack()

    def run(self):
        self.draw_gui()
        
        self.window_master.mainloop()

    def create_log_text(self):
        if self.textbox_object is None:
            self.textbox_object = Text(self.window_master, font=("Arial", 12))
            self.textbox_object.insert(END, f"{self.text} {self.number_target.get()}")
            self.textbox_object.pack()

            self.reset_text()
        else:
            return

    def delete_log_text(self):
        if self.textbox_object is not None:
            self.textbox_object.destroy()
            self.textbox_object = None


app_window = App(window)
app_window.run()
