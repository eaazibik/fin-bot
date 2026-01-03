import tkinter as tk
from tkinter import messagebox
import datetime

import cv2
import os
from log_logic import log_user_info

def main():
    root = tk.Tk()
    root.title("User Log Application")
    root.geometry("450x440")
    root.resizable(False, False)
    # Gradient background using Canvas
    bg_canvas = tk.Canvas(root, width=450, height=440, highlightthickness=0)
    bg_canvas.pack(fill="both", expand=True)
    for i in range(0, 440, 2):
        color = f"#%02x%02x%02x" % (227, 234 - i//4, 252 - i//2)
        bg_canvas.create_rectangle(0, i, 450, i+2, outline=color, fill=color)

    # Place frame on top of canvas
    frame = tk.Frame(root, bg="#fffbe6", bd=3, relief="ridge")
    frame.place(relx=0.5, rely=0.52, anchor="center", width=400, height=370)

    # Title
    title_label = tk.Label(root, text="🍋 User Log Form", bg="#e3eafc", fg="#2d3a4a", font=("Segoe UI", 20, "bold"))
    title_label.place(relx=0.5, y=32, anchor="center")

    label_font = ("Segoe UI", 12, "bold")
    entry_font = ("Segoe UI", 12)
    label_fg = "#3a3a6a"

    # Surname
    tk.Label(frame, text="Surname:", bg="#fffbe6", fg=label_fg, font=label_font).grid(row=0, column=0, sticky="w", padx=18, pady=(18, 4))
    surname_entry = tk.Entry(frame, font=entry_font, width=28, bd=2, relief="solid", bg="#f9fbe7", fg="#3a3a6a")
    surname_entry.grid(row=0, column=1, padx=10, pady=(18, 4))

    # Last Name
    tk.Label(frame, text="First Name:", bg="#fffbe6", fg=label_fg, font=label_font).grid(row=1, column=0, sticky="w", padx=18, pady=4)
    lastname_entry = tk.Entry(frame, font=entry_font, width=28, bd=2, relief="solid", bg="#e3f2fd", fg="#3a3a6a")
    lastname_entry.grid(row=1, column=1, padx=10, pady=4)

    # Middle Name
    tk.Label(frame, text="Middle Name:", bg="#fffbe6", fg=label_fg, font=label_font).grid(row=2, column=0, sticky="w", padx=18, pady=4)
    middlename_entry = tk.Entry(frame, font=entry_font, width=28, bd=2, relief="solid", bg="#fce4ec", fg="#3a3a6a")
    middlename_entry.grid(row=2, column=1, padx=10, pady=4)

    # Phone Number
    tk.Label(frame, text="Phone Number:", bg="#fffbe6", fg=label_fg, font=label_font).grid(row=3, column=0, sticky="w", padx=18, pady=4)
    phone_entry = tk.Entry(frame, font=entry_font, width=28, bd=2, relief="solid", bg="#e8f5e9", fg="#3a3a6a")
    phone_entry.grid(row=3, column=1, padx=10, pady=4)

    # Status label
    status_label = tk.Label(frame, text="", bg="#fffbe6", font=("Segoe UI", 10, "bold"), fg="#d32f2f")
    status_label.grid(row=4, column=0, columnspan=2, pady=(12, 2))

    def on_log():
        surname = surname_entry.get().strip()
        lastname = lastname_entry.get().strip()
        middlename = middlename_entry.get().strip()
        phone = phone_entry.get().strip()

        # Call logic to get ID (simulate log to get ID, but don't log if duplicate)
        # We'll use a helper to get the ID and check for duplicates
        from log_logic import log_user_info as logic_func
        # Patch: get the ID and check for duplicates without writing log yet
        today = datetime.datetime.now().strftime("%Y-%m-%d")
        full_name = f"{surname} {lastname} {middlename}"
        name_file = "user_names.txt"
        name_id = None
        name_dict = {}
        try:
            with open(name_file, "r") as nf:
                for line in nf:
                    parts = line.strip().split("|", 1)
                    if len(parts) == 2:
                        num, name = parts
                        name_dict[name] = num
        except FileNotFoundError:
            pass
        if full_name in name_dict:
            name_id = name_dict[full_name]
        else:
            if name_dict:
                last_num = max(int(n) for n in name_dict.values())
            else:
                last_num = 0
            name_id = f"{last_num+1:04d}"

        # Take photo if not duplicate
        # Check for duplicate (simulate logic)
        log_file = "user_log.txt"
        already_logged = False
        already_logged_id = False
        already_logged_phone = False
        try:
            with open(log_file, "r") as f:
                for line in f:
                    if f"{today}" in line:
                        if f"Name: {full_name}" in line:
                            already_logged = True
                        if f"ID: {name_id}" in line:
                            already_logged_id = True
                        if f"Phone: {phone}" in line:
                            already_logged_phone = True
                    if already_logged or already_logged_id or already_logged_phone:
                        break
        except FileNotFoundError:
            pass
        if already_logged or already_logged_id or already_logged_phone:
            logic_func(surname, lastname, middlename, phone, status_label)
            return

        # Take photo
        try:
            cam = cv2.VideoCapture(0)
            if not cam.isOpened():
                status_label.config(text="Webcam not found!", fg="red")
                return
            ret, frame = cam.read()
            cam.release()
            if not ret:
                status_label.config(text="Failed to capture image!", fg="red")
                return
            photo_dir = "user_photos"
            os.makedirs(photo_dir, exist_ok=True)
            photo_filename = f"{photo_dir}/photo_{today}_{name_id}.jpg"
            cv2.imwrite(photo_filename, frame)
        except Exception as e:
            status_label.config(text=f"Photo error: {e}", fg="red")
            return

        # Now log as usual
        logic_func(surname, lastname, middlename, phone, status_label)

    # Log button
    log_btn = tk.Button(frame, text="Log", font=("Segoe UI", 12, "bold"), bg="#43e97b", fg="#fff", width=16, bd=0, relief="ridge", activebackground="#388e3c", activeforeground="white", command=on_log, cursor="hand2")
    log_btn.grid(row=5, column=0, columnspan=2, pady=(16, 8))

    # Unlock logs button removed

    # Set focus to first entry
    surname_entry.focus()

    root.mainloop()

if __name__ == "__main__":
    main()
