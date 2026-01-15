import tkinter as tk
from tkinter import filedialog, simpledialog, messagebox
import qrcode
from PIL import Image, ImageTk
import os

class QRTable:
    def __init__(self, root):
        self.root = root
        self.rows = []
        self.add_row()  # Start with one row

        # Add new row button
        add_btn = tk.Button(root, text="Add New Row", bg='#D4D0C8', fg='black', font=('MS Sans Serif', 10, 'bold'), relief='raised', borderwidth=2, command=self.add_row)
        add_btn.grid(row=100, column=0, columnspan=4, pady=20)

    def add_row(self):
        row_num = len(self.rows)
        row = {}

        # URL entry
        row['entry'] = tk.Entry(self.root, width=30, font=('MS Sans Serif', 10), relief='sunken', borderwidth=2)
        row['entry'].grid(row=row_num, column=0, padx=10, pady=10)

        # Generate button
        row['generate_btn'] = tk.Button(self.root, text="Generate QR", bg='#D4D0C8', fg='black', font=('MS Sans Serif', 10), relief='raised', borderwidth=2, command=lambda: self.generate_qr(row_num))
        row['generate_btn'].grid(row=row_num, column=1, padx=10, pady=10)

        # QR image label
        row['label'] = tk.Label(self.root, bg='#ECE9D8', relief='sunken', borderwidth=2)
        row['label'].grid(row=row_num, column=2, padx=10, pady=10)

        # Save button
        row['save_btn'] = tk.Button(self.root, text="Save QR", bg='#D4D0C8', fg='black', font=('MS Sans Serif', 10), relief='raised', borderwidth=2, command=lambda: self.save_qr(row_num))
        row['save_btn'].grid(row=row_num, column=3, padx=10, pady=10)

        row['photo'] = None
        row['img'] = None
        self.rows.append(row)

    def generate_qr(self, row_num):
        url = self.rows[row_num]['entry'].get()
        if not url:
            messagebox.showerror("Error", "Please enter a URL")
            return

        qr = qrcode.QRCode(version=1, box_size=10, border=5)
        qr.add_data(url)
        qr.make(fit=True)
        self.rows[row_num]['img'] = qr.make_image(fill='black', back_color='white')
        self.rows[row_num]['img'] = self.rows[row_num]['img'].resize((150, 150), Image.Resampling.LANCZOS)
        self.rows[row_num]['photo'] = ImageTk.PhotoImage(self.rows[row_num]['img'])
        self.rows[row_num]['label'].config(image=self.rows[row_num]['photo'])
        self.rows[row_num]['label'].image = self.rows[row_num]['photo']

    def save_qr(self, row_num):
        if self.rows[row_num]['img'] is None:
            messagebox.showerror("Error", "Generate QR code first")
            return

        folder = filedialog.askdirectory(title="Select Save Folder")
        if not folder:
            return

        filename = simpledialog.askstring("File Name", "Enter file name (without extension):")
        if not filename:
            return

        filepath = os.path.join(folder, filename + ".png")
        self.rows[row_num]['img'].save(filepath)
        messagebox.showinfo("Success", f"QR code saved to {filepath}")

# Create main window
root = tk.Tk()
root.title("QR Code Generator Table")
root.geometry("600x1600")  # Doubled height for more workspace
root.configure(bg='#ECE9D8')

qr_table = QRTable(root)

root.mainloop()
