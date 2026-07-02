import tkinter as tk
from datetime import datetime
from tkinter import messagebox
 
alarm_time = None
window = tk.Tk()
window.title("Alarm Clock App")
window.resizable(width=False, height=False)
window.geometry("400x300")

time_label=datetime.now()
print(time_label)
def get_current_time():
    current_time = datetime.now()
    window.configure(text=current_time.strftime("%H:%M:%S"))
    compare_alarm_with_current_time(current_time)
    window.after(1000, get_current_time)

def set_alarm():
    global alarm_time
    current_time = datetime.now()
    alarm_time = current_time.replace(hour=int(hour_alarm_entry.get()), minute=int(
        minute_alarm_entry.get()), second=0, microsecond=0)
    latest_alarm_label.configure(text=alarm_time.strftime("%H:%M:%S"))

def compare_alarm_with_current_time(current_time):
    global alarm_time
    if alarm_time is not None and current_time >= alarm_time:
        messagebox.showinfo("showinfo", "Your alarm has happened")
        latest_alarm_label.configure(text='No alarm has been set')
        alarm_time = None

window.mainloop()