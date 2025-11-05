import os
from tkinter import *
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

def browse_file():
    file_path = filedialog.askopenfilename(title="Select a file")
    if file_path:
        entry_file.delete(0, END)
        entry_file.insert(0, file_path)
        update_file_info(file_path)
        display_image(file_path)

def update_file_info(file_path):
    try:
        size_kb = os.path.getsize(file_path) / 1024
        lbl_fileinfo.config(text=f"File Size: {size_kb:.2f} KB")
    except:
        lbl_fileinfo.config(text="File Size: N/A")

def display_image(file_path):
    try:
        if file_path.lower().endswith(('.jpg', '.jpeg', '.png', '.gif', '.bmp')):
            img = Image.open(file_path)
            max_width, max_height = 400, 300
            img.thumbnail((max_width, max_height))
            photo = ImageTk.PhotoImage(img)

            lbl_image.config(image=photo, text="", bg="white", width=max_width, height=max_height)
            lbl_image.image = photo
        else:
            lbl_image.config(image="", text="No Preview (Not an image)", bg="#f0f0f0")
            lbl_image.image = None
    except Exception as e:
        lbl_image.config(text=f"Error loading image:\n{e}", image="", bg="#f0f0f0")

def reset_ui():
    """Resets all input fields and restores the UI to default state."""
    entry_file.delete(0, END)
    entry_new_ext.delete(0, END)
    entry_reduce_size.delete(0, END)
    lbl_fileinfo.config(text="")
    lbl_image.config(image="", text="No Image Selected", bg="#f0f0f0")
    lbl_image.image = None

def change_extension():
    file_path = entry_file.get()
    new_ext = entry_new_ext.get().strip()

    if not file_path or not new_ext:
        messagebox.showwarning("Input Error", "Please select a file and enter a new extension!")
        return

    folder = os.path.dirname(file_path)
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    new_name = base_name + new_ext
    new_path = os.path.join(folder, new_name)

    try:
        os.rename(file_path, new_path)
        messagebox.showinfo("Success", f"✅ File renamed to {new_name}")
        reset_ui()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to rename file:\n{e}")

def reduce_file_size():
    file_path = entry_file.get()
    target_kb = entry_reduce_size.get().strip()

    if not file_path or not target_kb:
        messagebox.showwarning("Input Error", "Please select a file and enter target size!")
        return

    try:
        target_kb = float(target_kb)
    except:
        messagebox.showerror("Error", "Enter valid size in KB!")
        return

    if not file_path.lower().endswith(('.jpg', '.jpeg', '.png')):
        messagebox.showwarning("Unsupported", "File reducer works only for image files (.jpg/.png)")
        return

    try:
        img = Image.open(file_path)
        if img.mode == 'RGBA':
            img = img.convert('RGB')

        temp_path = os.path.splitext(file_path)[0] + "_reduced.jpg"
        quality = 95

        while True:
            img.save(temp_path, quality=quality)
            current_size = os.path.getsize(temp_path) / 1024
            if current_size <= target_kb or quality <= 5:
                break
            quality -= 5

        messagebox.showinfo("Success", f"✅ File reduced to ~{current_size:.2f} KB\nSaved as {os.path.basename(temp_path)}")
        reset_ui()
    except Exception as e:
        messagebox.showerror("Error", f"Failed to reduce size:\n{e}")

# --- GUI Design ---
root = Tk()
root.title("File Extension & Size Reducer")
root.geometry("600x650")
root.resizable(False, False)
root.config(bg="#e9e9ff")

Label(root, text="📂 File Extension & Reducer Tool", font=("Segoe UI", 18, "bold"), bg="#e9e9ff", fg="#3b3b98").pack(pady=10)

lbl_image = Label(root, text="No Image Selected", bg="#f0f0f0", width=55, height=18, relief="solid", anchor="center")
lbl_image.pack(pady=15)

frame = Frame(root, bg="#e9e9ff")
frame.pack(pady=15)

Label(frame, text="Select File:", bg="#e9e9ff", font=("Segoe UI", 11)).grid(row=0, column=0, sticky=W)
entry_file = Entry(frame, width=45, font=("Segoe UI", 10))
entry_file.grid(row=0, column=1, padx=5)
Button(frame, text="Browse", command=browse_file, bg="#3b3b98", fg="white", font=("Segoe UI", 10)).grid(row=0, column=2, padx=5)

lbl_fileinfo = Label(root, text="", bg="#e9e9ff", font=("Segoe UI", 10, "italic"), fg="gray")
lbl_fileinfo.pack()

Label(frame, text="New Extension (e.g. .jpg):", bg="#e9e9ff", font=("Segoe UI", 11)).grid(row=1, column=0, sticky=W, pady=10)
entry_new_ext = Entry(frame, width=15, font=("Segoe UI", 10))
entry_new_ext.grid(row=1, column=1, sticky=W)

Button(root, text="🔁 Change Extension", command=change_extension, bg="#786fa6", fg="white", font=("Segoe UI", 12), width=25).pack(pady=10)

Label(frame, text="Target Size (KB):", bg="#e9e9ff", font=("Segoe UI", 11)).grid(row=2, column=0, sticky=W)
entry_reduce_size = Entry(frame, width=15, font=("Segoe UI", 10))
entry_reduce_size.grid(row=2, column=1, sticky=W)

Button(root, text="📉 Reduce File Size", command=reduce_file_size, bg="#574b90", fg="white", font=("Segoe UI", 12), width=25).pack(pady=10)

root.mainloop()
