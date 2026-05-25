from tkinter import *
from tkinter import messagebox
import webbrowser

from location_service import get_location
from sms_service import send_sms


def trigger_sos():
    location = get_location()

    send_sms(location)

    webbrowser.open(location)

    messagebox.showinfo(
        "Emergency Alert",
        "SOS sent successfully!"
    )


root = Tk()
root.title("Emergency SOS")
root.geometry("500x600")
root.configure(bg="#ffe6ea")

Label(
    root,
    text="EMERGENCY SOS",
    font=("Arial", 24, "bold"),
    fg="red",
    bg="#ffe6ea"
).pack(pady=50)

Button(
    root,
    text="SOS",
    font=("Arial", 32, "bold"),
    bg="red",
    fg="white",
    width=10,
    height=2,
    command=trigger_sos
).pack(pady=100)

root.mainloop()