import tkinter
import datetime
import tkinter as tk

root = tkinter.Tk()
root.title('Stopwatch')
root.geometry('500x500')

time = 0
def on_click(button=None):
    btn.config(text = ' '*5 +'Окей' + ' '*5, bg = 'red')

btn = tk.Button(root, text=" "*25, command=on_click, bg="green", fg="black")
btn.pack(pady=100)



def update_time():
    # Получаем текущее время
    current_time = datetime.datetime.now().strftime("%H:%M:%S")
    # Обновляем текст в метке
    label.config(text=current_time)
    # Повторяем вызов функции через 1000 мс (1 секунду)
    label.after(1000, update_time)




label = tk.Label(root, font=('Helvetica', 24), bg='grey', fg='white', text='   макс гей        ')
label.pack()
label.pack(padx=10, pady=20)




#global time

#begin_time()

root.mainloop()