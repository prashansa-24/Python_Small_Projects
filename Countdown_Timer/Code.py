import threading
import time
import tkinter as tk
from tkinter import messagebox


############ TERMINAL TIMER ############

#def terminal_timer(t):
#    while t:
#        hours, remainder = divmod(t, 3600)
#        mins, secs = divmod(remainder, 60)
#        timer = '{:02d}:{:02d}:{:02d}'.format(hours, mins, secs)
#        print(timer, end="\r")
#        time.sleep(1)
#       t -= 1
        
#    print("Time's up bhaisab!!\n")
    
#t = input("Enter the time in seconds: ")
#terminal_timer(int(t))

############# GUI TIMER ##############

class CountdownTimer:
    
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Countdown Timer")
        self.root.geometry("460x220")

    
        self.time_entry = tk.Entry(self.root, font=("Helvetica", 30))
        self.time_entry.grid(row=0, column=0, padx=5, pady=5, columnspan=2)
        
        self.start_button = tk.Button(self.root, text="Start", font=("Helvetica", 20), command=self.thread_start)
        self.start_button.grid(row=1, column=0, padx=5, pady=5)
        
        self.stop_button = tk.Button(self.root, text="Stop", font=("Helvetica", 20), command=self.stop)
        self.stop_button.grid(row=1, column=1, padx=5, pady=5)
        
        self.time_label = tk.Label(self.root, text="TIME: 00:00:00", font=("Helvetica", 30))
        self.time_label.grid(row=2, column=0, columnspan=2, padx=5, pady=5)
        
    
        self.stop_loop = False
        self.root.mainloop()
        
    def thread_start(self):
        t = threading.Thread(target=self.start, daemon=True)
        t.start()
        
    def start(self):
        self.stop_loop = False
        
        hours, minutes, seconds = 0, 0, 0
        string_split = self.time_entry.get().strip().split(":")

        try:
            if len(string_split) == 3:
                hours = int(string_split[0])
                minutes = int(string_split[1])
                seconds = int(string_split[2])
            elif len(string_split) == 2:
                minutes = int(string_split[0])
                seconds = int(string_split[1])
            elif len(string_split) == 1:
                seconds = int(string_split[0])
            else:
                raise ValueError
        except ValueError:
            messagebox.showerror("Countdown Timer", "Enter time as SS, MM:SS, or HH:MM:SS")
            return
        
        full_seconds = hours * 3600 + minutes * 60 + seconds
        while full_seconds > 0 and not self.stop_loop:
            hours, remainder = divmod(full_seconds, 3600)
            minutes, seconds = divmod(remainder, 60)
            self.time_label.config(text=f"TIME: {hours:02d}:{minutes:02d}:{seconds:02d}")
            self.root.update()
            time.sleep(1)
            full_seconds -= 1
            
        if not self.stop_loop:
            self.time_label.config(text="TIME: 00:00:00")
            messagebox.showinfo("Countdown Timer", "Time's up!")
    
    def stop(self):
        self.stop_loop = True
        self.time_label.config(text="TIME: 00:00:00")
        self.time_entry.delete(0, tk.END)
        
CountdownTimer()