from tkinter import *
from tkinter import ttk
import threading
import time

class TkinterApp:
    def __init__(self):
        self.root = Tk()
        self.root.title("Tkinter App")
        self.root.geometry("400x300")

        # Create a label widget
        self.label = Label(self.root, text="Hello, World!", anchor='n', font=("Arial", 16))
        self.label.pack()
        self.button = Button(self.root, text="Click me!", command=self.button_clicked)
        self.button.pack()
        self.clicked = False
        self.clickcount = 0
        
    def button_clicked(self):
        self.label.config(text=("Button clicked!" if not self.clicked else f"Button clicked x{self.clickcount} again!"))
        self.clickcount += 1
        self.clicked = True
        if self.clickcount >= 100:
            a = threading.Thread(target=self.show)
            a.start()
        
    def run(self):
        self.root.mainloop()

    def show(self):
        x=100
        y=100

        while True:
            time.sleep(0.01)

            self.root.geometry(f"+{x}+{y}")
            x = (x+1)%800 + 100
            y = (y+1)%600 + 100

if __name__ == "__main__":
    app = TkinterApp()
    app.run()
