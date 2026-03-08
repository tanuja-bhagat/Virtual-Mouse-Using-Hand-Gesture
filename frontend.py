import tkinter as tk
from tkinter import Label, Button, Scale, messagebox, ttk
import subprocess

# Path to your backend script
BACKEND_SCRIPT = r"C:\Users\praju\OneDrive\Desktop\project\megaproject\Virtual_mouse_using_Hand_Gesture\Virtual.py"

# Track the backend process
process = None

def start_virtual_mouse():
    global process
    if process is None:
        try:
            process = subprocess.Popen(["python", BACKEND_SCRIPT], creationflags=subprocess.CREATE_NEW_CONSOLE)
            status_label.config(text="Status: ON", fg="#00FF7F")  # Neon Green
            start_button.config(state="disabled", bg="#00FF7F")  # Neon Green
            stop_button.config(state="normal", bg="#FF007F")  # Neon Pink
            #progress_bar.start()  # Start progress bar animation
        except Exception as e:
            messagebox.showerror("Error", f"Failed to start Virtual Mouse: {e}")
            #progress_bar.stop()  # Stop progress bar on error

def stop_virtual_mouse():
    global process
    if process is not None:
        process.terminate()
        process.wait()
        process = None
        status_label.config(text="Status: OFF", fg="#FF007F")  # Neon Pink
        start_button.config(state="normal", bg="#00FF7F")  # Neon Green
        stop_button.config(state="disabled", bg="#FF007F")  # Neon Pink
        #progress_bar.stop()  # Stop progress bar

def adjust_sensitivity(value):
    sensitivity_value_label.config(text=f"Sensitivity: {value}")

def on_closing():
    stop_virtual_mouse()
    root.destroy()

# Create the Tkinter GUI window
root = tk.Tk()
root.title("Virtual Mouse Controller")
root.geometry("900x700")
root.configure(bg="#1E1E1E")  # Dark Gray Background
root.resizable(True, True)  # Allow resizing and maximizing

# Custom Fonts
title_font = ("Helvetica", 24, "bold")
button_font = ("Helvetica", 10, "bold")  # Smaller font for buttons
label_font = ("Helvetica", 10)  # Smaller font for labels

# Header Label
header_label = Label(root, text="🖱 Virtual Mouse Controller 🖱", fg="#00FFFF", bg="#1E1E1E", font=title_font)
header_label.pack(pady=10, fill="x")

# Buttons Frame
button_frame = tk.Frame(root, bg="#1E1E1E")
button_frame.pack(pady=10)

# Start Button (Neon Green - Fixed Size)
start_button = Button(
    button_frame,
    text="▶ Start",
    command=start_virtual_mouse,
    width=10,  # Fixed width
    bg="#00FF7F",  # Neon Green
    fg="black",  # Black text for contrast
    font=button_font,
    relief="raised",
    activebackground="#00CC66",  # Darker Neon Green on click
    bd=0,
    padx=5,  # Smaller padding
    pady=5,
    cursor="hand2",  # Hand cursor on hover
)
start_button.grid(row=0, column=0, padx=10, pady=10)

# Stop Button (Neon Pink - Fixed Size)
stop_button = Button(
    button_frame,
    text="⏹ Stop",
    command=stop_virtual_mouse,
    width=10,  # Fixed width
    bg="#FF007F",  # Neon Pink
    fg="black",  # Black text for contrast
    font=button_font,
    relief="raised",
    activebackground="#CC0066",  # Darker Neon Pink on click
    bd=0,
    padx=5,  # Smaller padding
    pady=5,
    cursor="hand2",  # Hand cursor on hover
    state="disabled",  # Initially disabled
)
stop_button.grid(row=0, column=1, padx=10, pady=10)

# Status Label
status_label = Label(root, text="Status: OFF", fg="#FF007F", font=label_font, bg="#1E1E1E")
status_label.pack(pady=10, fill="x")

# Progress Bar (Loading Indicator)
#progress_bar = ttk.Progressbar(root, orient="horizontal", mode="indeterminate", length=300)  # Smaller length
#progress_bar.pack(pady=5, fill="x")

# Sensitivity Adjustment Slider (Smaller Size)
sensitivity_frame = tk.Frame(root, bg="#1E1E1E")
sensitivity_frame.pack(pady=10, fill="x")

sensitivity_label = Label(sensitivity_frame, text="🎛 Cursor Sensitivity", font=label_font, bg="#1E1E1E", fg="#00FFFF")
sensitivity_label.pack()

sensitivity_slider = Scale(
    sensitivity_frame,
    from_=1,
    to=10,
    orient="horizontal",
    command=adjust_sensitivity,
    length=400,  # Smaller length (reduced from 300)
    bg="#1E1E1E",  # Dark Gray
    fg="#00FF7F",  # Neon Green (Slider Thumb)
    highlightbackground="#00FFFF",  # Neon Cyan (Slider Border)
    troughcolor="#FFA500",  # Orange (Slider Track)
    sliderrelief="raised",
    cursor="hand2",  # Hand cursor on hover
)
sensitivity_slider.set(5)
sensitivity_slider.pack(pady=5)

sensitivity_value_label = Label(sensitivity_frame, text="Sensitivity: 5", font=label_font, bg="#1E1E1E", fg="#00FF7F")
sensitivity_value_label.pack()

# Gesture Guide Panel
gesture_frame = tk.Frame(root, bg="#333333", bd=2, relief="groove")
gesture_frame.pack(pady=20, padx=20, fill="both", expand=True)

gesture_label = Label(
    gesture_frame,
    text="✋ Hand Gesture Guide",
    font=("Helvetica", 15, "bold"),  # Smaller font
    bg="#333333",
    fg="#00FFFF",  # Neon Cyan
)
gesture_label.pack(pady=10, fill="x")

# Gesture Table
gesture_table = tk.Frame(gesture_frame, bg="#333333")
gesture_table.pack(pady=10, padx=10, fill="both", expand=True)

# Gesture Rows
gestures = [
    ("V Gesture (Index + Middle Finger Open)", "Moves the cursor"),
    ("Fist (All Fingers Closed)", "Click and Hold (Drag)"),
    ("Index Finger Only", "Right Click"),
    ("Middle Finger Only", "Left Click"),
    ("Two Fingers Closed (Pinched Together)", "Double Click"),
    ("Pinch (Thumb + Index Finger)", "Scroll (Up/Down or Left/Right)"),
    ("Pinch Major (Thumb + Three Fingers)", "Adjust Brightness/Volume"),
]

for i, (gesture, function) in enumerate(gestures):
    gesture_label = Label(gesture_table, text=gesture, font=label_font, bg="#333333", fg="white", anchor="w")
    gesture_label.grid(row=i, column=0, padx=5, pady=2, sticky="w")  # Smaller padding

    function_label = Label(gesture_table, text=function, font=label_font, bg="#333333", fg="#00FF7F", anchor="w")
    function_label.grid(row=i, column=1, padx=5, pady=2, sticky="w")  # Smaller padding

# Exit Button (Gold - Fixed Size)
exit_button = Button(
    root,
    text="❌ Exit",
    command=on_closing,
    width=10,  # Fixed width
    bg="#FFD700",  # Gold
    fg="black",  # Black text for contrast
    font=button_font,
    relief="raised",
    activebackground="#CC9900",  # Darker Gold on click
    bd=0,
    padx=5,  # Smaller padding
    pady=5,
    cursor="hand2",  # Hand cursor on hover
)
exit_button.pack(pady=20)

# Tooltips
tooltip = ttk.Label(root, text="", background="#FFFFE0", relief="solid", borderwidth=1, font=("Helvetica", 8))  # Smaller font
tooltip.pack_forget()

def show_tooltip(widget, text):
    def enter(event):
        tooltip.config(text=text)
        tooltip.place(in_=widget, x=0, y=widget.winfo_height() + 5, anchor="nw")

    def leave(event):
        tooltip.place_forget()

    widget.bind("<Enter>", enter)
    widget.bind("<Leave>", leave)

# Add tooltips to buttons
show_tooltip(start_button, "Start the Virtual Mouse application")
show_tooltip(stop_button, "Stop the Virtual Mouse application")
show_tooltip(exit_button, "Exit the application")
show_tooltip(sensitivity_slider, "Adjust the cursor sensitivity")

# Handle window closing
root.protocol("WM_DELETE_WINDOW", on_closing)

# Run the Tkinter main loop
root.mainloop()