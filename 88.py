import tkinter as tk
from tkinter import messagebox

def calculate_area():
    try:
        base = float(entry_base.get())
        height = float(entry_height.get())
        area = 0.5 * base * height
        label_result.config(text=f"พื้นที่สามเหลี่ยม: {area:.2f} ตารางหน่วย")
    except ValueError:
        messagebox.showerror("ข้อผิดพลาด", "กรุณากรอกตัวเลขให้ถูกต้อง")

window = tk.Tk()
window.title("โปรแกรมคำนวณพื้นที่สามเหลี่ยม")
window.geometry("300x200")

label_base = tk.Label(window, text="ฐาน:")
label_base.pack()
entry_base = tk.Entry(window)
entry_base.pack()

label_height = tk.Label(window, text="สูง:")
label_height.pack()
entry_height = tk.Entry(window)
entry_height.pack()

btn_calculate = tk.Button(window, text="คำนวณพื้นที่", command=calculate_area)
btn_calculate.pack(pady=10)

label_result = tk.Label(window, text="")
label_result.pack()

window.mainloop()
