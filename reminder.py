import tkinter as tk
import time
from easy_csv_logging import log

def get_text_from_window(display_text):
    result = {"value": None}

    def on_submit():
        result["value"] = entry.get()
        root.destroy()

    root = tk.Tk()
    root.attributes('-fullscreen', True)
    root.title("reminder")

    label = tk.Label(root, text=display_text)
    label.pack(pady=5)

    entry = tk.Entry(root, width=40)
    entry.pack(pady=5)

    submit_button = tk.Button(root, text="Submit", command=on_submit)
    submit_button.pack(pady=10)

    # 🔥 Allow pressing Enter to submit
    root.bind("<Return>", lambda event: on_submit())

    root.mainloop()
    return result["value"]


import tkinter as tk
import time

def get_text_from_window(display_text,
                       title="Reminder",
                       fullscreen=True,
                       font_family="Helvetica",
                       title_font_size=44,
                       text_font_size=40,
                       entry_font_size=32,
                       time_font_size=28,
                       wrap_margin=120):
    """
    A replacement for get_text_from_window with:
    - larger, readable fonts
    - a live time-of-day display
    - centered display text and input box
    - Enter key to submit
    Returns the entered string (or None if window closed).
    """
    result = {"value": None}

    def on_submit(event=None):
        result["value"] = entry.get()
        root.destroy()

    root = tk.Tk()
    if fullscreen:
        root.attributes('-fullscreen', True)
    else:
        root.geometry("900x500")
    root.title(title)

    container = tk.Frame(root, padx=40, pady=40)
    container.pack(expand=True)

    # Time of day label (updates every 500 ms)
    time_label = tk.Label(container,
                          text=time.strftime("%H:%M:%S"),
                          font=(font_family, time_font_size),
                          fg="#333")
    time_label.pack(pady=(0, 20))

    def update_time():
        time_label.config(text=time.strftime("%H:%M:%S"))
        root.after(500, update_time)
    update_time()

    # Display text (large, wrapped, centered)
    display_label = tk.Label(container,
                             text=display_text,
                             font=(font_family, text_font_size, "bold"),
                             wraplength=root.winfo_screenwidth() - wrap_margin,
                             justify="center")
    display_label.pack(pady=(0, 20))

    # Input box (large)
    entry = tk.Entry(container, font=(font_family, entry_font_size), width=30, justify="center")
    entry.pack(pady=(0, 20))

    entry.focus_set()
    entry.icursor(tk.END)
    root.after(50, lambda: entry.focus_force())




    entry.focus_set() # normal focus entry.icursor(tk.END) # place cursor at end (optional) 
    root.after(0, entry.focus_force) # force focus once window is shown root.after_idle(entry.focus_set)

    # Submit button
    submit_btn = tk.Button(container,
                           text="Submit",
                           font=(font_family, title_font_size - 8),
                           command=on_submit,
                           padx=20, pady=10)
    submit_btn.pack()

    # Allow Enter to submit
    root.bind("<Return>", on_submit)

    # Escape to close without submitting
    root.bind("<Escape>", lambda e: root.destroy())

    root.mainloop()
    return result["value"]

# Example usage:
# answer = get_text_from_window("Write this: <text>:::<time in seconds>")
# print("User entered:", answer)





def main():

    while True:
        try:
            user_text = get_text_from_window("write this: <text>:::<time in seconds> ")
            text1,seconds1=user_text.strip().split(":::")
            break
        except Exception as e:
            _=get_text_from_window("exception:"+str(e)) 

    text=text1
    seconds=seconds1
    while True:
        try:
            
            while True:
                user_input = (get_text_from_window(text+"write 'done' or 'not done'  and maybe 'time <time in seconds>'" )).strip()
                if "time" in user_input:
                    for item in user_input.split():
                        if item.isnumeric():
                            seconds=float(item)


                if user_input=="done" or user_input=="not done":
                    break
            
            if user_input=="done":
                break

            if user_input=="not done":
                time.sleep(int(seconds))

        except Exception as e:
            _=get_text_from_window("exception:"+str(e))


    get_text_from_window("your done now ")
        

if __name__=="__main__":
    main()

