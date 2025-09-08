from tkinter import *

#window
window = Tk()
window.title("BMI Calculator")
window.minsize(width=400, height=400)
window.config(padx=30, pady=30)

#label
label_weight = Label(text="Enter Your Weight (kg)")
label_weight.pack()

#entry
entry_weight = Entry(window, width=15)
entry_weight.pack()

#label
label_height = Label(text="Enter Your Height (cm)")
label_height.pack()

#entry
entry_height = Entry(window, width=15)
entry_height.pack()

def calculate_bmi():
    w_text = (entry_weight.get())
    h_text = (entry_height.get())

    if not w_text or not h_text:
        label_result.config(text="Please enter the required values!")
        return

    try:
        weight = float(w_text)
        height_cm = float(h_text)
    except ValueError:
        label_result.config(text="Please enter valid values!")
        return

    height_m = height_cm / 100
    bmi = weight / (height_m ** 2)

    if bmi < 18.5:
        status = "underweight"
    elif bmi < 25:
        status = "normal weight"
    elif bmi < 30:
        status = "overweight"
    else:
        status = "obese"

    label_result.config(text=f"Your BMI is {bmi:.2f}. You are {status}")

#button
def button_clicked():
    print("button clicked")
    print(label_result)

button_calculate = Button(text="Calculate", command=calculate_bmi)
button_calculate.pack()

#result label
label_result = Label(text="")
label_result.pack()

window.mainloop()
