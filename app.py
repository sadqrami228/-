import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image

SUPPORTED_FORMATS = ('.png', '.jpg', '.jpeg', '.bmp', '.gif', '.tiff', '.webp')

def start_conversion():
    target_folder = filedialog.askdirectory(title="اختر القرص أو المجلد للبحث عن الصور")
    if not target_folder:
        return

    converted_count = 0
    error_count = 0

    status_label.config(text="جاري البحث والتحويل... يرجى الانتظار", fg="blue")
    root.update()

    for foldername, subfolders, filenames in os.walk(target_folder):
        for filename in filenames:
            if filename.lower().endswith(SUPPORTED_FORMATS):
                file_path = os.path.join(foldername, filename)
                base_name = os.path.splitext(filename)[0]
                ico_path = os.path.join(foldername, f"{base_name}.ico")

                if os.path.exists(ico_path):
                    continue

                try:
                    with Image.open(file_path) as img:
                        img = img.convert("RGBA")
                        img.save(ico_path, format='ICO', sizes=[(256, 256), (128, 128), (64, 64), (32, 32), (16, 16)])
                        converted_count += 1
                except Exception:
                    error_count += 1

    status_label.config(text="اكتملت العملية!", fg="green")
    messagebox.showinfo(
        "تم الانتهاء", 
        f"تم تحويل {converted_count} صورة بنجاح إلى صيغة ICO.\n(تم تخطي {error_count} ملف بسبب الصلاحيات أو التلف)"
    )

root = tk.Tk()
root.title("محول الصور الشامل إلى ICO")
root.geometry("400x200")
root.resizable(False, False)

title_label = tk.Label(root, text="تحويل جميع صور القرص إلى أيقونات (ICO)", font=("Arial", 12, "bold"))
title_label.pack(pady=20)

select_btn = tk.Button(root, text="اختر القرص أو المجلد وابدأ", command=start_conversion, font=("Arial", 11), bg="#0078D7", fg="white", padx=15, pady=8)
select_btn.pack(pady=10)

status_label = tk.Label(root, text="في انتظار اختيار المسار...", font=("Arial", 10), fg="gray")
status_label.pack(pady=10)

root.mainloop()
