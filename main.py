import tkinter
from tkinter import Tk, Label, font, Entry, Button

my_window = tkinter.Tk()
my_window.title("BMI Hesaplama")
my_window.minsize(width=250,height=250)
my_window.config(pady=30,padx=30)

def bmi_hesaplama():
    height = my_entry.get()
    weight = my_entry_1.get()

    if weight == "" or height =="":
        result_label.config(text="Boy Ve Kilonuzu Giriniz !")
    else:
        try:
            bmi = float(height) / (float(weight) /100 )**2
            result_string = sonuc_goster(bmi)
            result_label.config(text=result_string)
        except:
            result_label.config(text="Numara Olarak Giriniz !")

my_label = tkinter.Label(text="Kilonuzu Giriniz(kg)" ,font=("Arial", 12, "normal"))
my_label.pack()

my_entry = Entry(width=30)
my_entry.pack()

my_label_1 = tkinter.Label(text="Boyunuzu Giriniz(cm)" ,font=("Arial", 12, "normal"))
my_label_1.pack()

my_entry_1 = Entry(width=30)
my_entry_1.pack()

my_button = Button(text="Sorgula", command=bmi_hesaplama)
my_button.pack()

result_label = tkinter.Label()
result_label.pack()

def sonuc_goster(bmi):
    result_string = f"BMI Sonucunuz:\n {round(bmi,2)}. \n "
    if bmi <= 16:
        result_string +=  "Çok Zayıfsın"
    elif 16 < bmi <= 17:
        result_string += "Zayıfsınız"
    elif 17 < bmi <= 18.5:
        result_string += "Normala Yakınsınız"
    elif 18.5 < bmi <= 25:
        result_string += "Normal Kilodasınız"
    elif 25 < bmi <= 30:
        result_string += "Şişmansınız"
    elif 30 < bmi <= 35:
        result_string += "1.Derecede Obezsiniz"
    elif 35 < bmi <= 40:
        result_string += "2.Derecede Obezsiniz"
    else:
        result_string += "3.Derecede Obezsiniz"
    return result_string

# 2. Yol Olarak Bu Şekildede Yazılabilir İkiside Aynı şey
"""def sonuc_goster(bmi):
    result_string = f"BMI : {bmi}. You are"
    if bmi <= 16:
        result_string += "Çok Zayıfsın"
    elif bmi > 16 and bmi <=17:
        result_string += "Zayıfsınız"
    elif bmi > 17 and bmi <= 18.5:
        result_string += "Normala Yakınsınız"
    elif bmi > 18.5 and bmi <= 25:
        result_string += "Normal Kilodasınız"
    elif bmi > 25 and bmi <= 30:
        result_string += "Şişmansınız"
    elif bmi > 30 and bmi <= 35:
        result_string += "1.Derecede Obezsiniz"
    elif bmi > 35 and bmi <= 40:
        result_string += "2.Derecede Obezsiniz"
    else:
        result_string += "3.Derecede Obezsiniz"
    return result_string
"""

my_window.mainloop()