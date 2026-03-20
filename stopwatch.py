import tkinter
import time

top = tkinter.Tk()
top.title('Stopwatch')
top.geometry('500x500')


def begin_time():

    time.sleep(1)




butt = tkinter.Button(top, text = 'Begin', command=begin_time(), bg = 'white')


top.mainloop()