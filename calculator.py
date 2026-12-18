# CALCULATER WITH PYTHON 

from tkinter import *

first_number=second_number=theid_number=None
def get_operator(op):
    global first_number,operator
    first_number=int(result_label['text'])
    operator=op
    result_label.config(text=' ')

    
def get_digit(digit):
    current=result_label['text']
    new=current+str(digit)
    result_label.config(text=new)
    # print(digit)


def clear():
    result_label.config(text=' ')

def get_result():
    global first_number,second_number,operator
    second_number=int(result_label['text']) 

    if operator=='+':
        result_label.config(text=str(first_number+second_number)) 
    elif operator=='-':
        result_label.config(text=str(first_number-second_number)) 
    elif operator=='*':
        result_label.config(text=str(first_number*second_number)) 
    else:
        if second_number==0:
            result_label.config(text='Error')    
        else:
            result_label.config(text=str(first_number/second_number)) 

root=Tk()
root.title('CALCULATOR')
root.geometry('288x380')
root.resizable(0,0)
root.configure(background="black")
result_label=Label(root ,text='',bg='black',fg='white')
result_label.grid(row=0,column=0,columnspan=5,pady=(50,25),sticky='w')
result_label.config(font=('verdane',30,'bold'))
but7=Button(root,text='7',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(7))
but7.grid(row=1,column=0)
but7.config(font=('verdana',14))
but8=Button(root,text='8',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(8))
but8.grid(row=1,column=1)
but8.config(font=('verdana',14))
but9=Button(root,text='9',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(9))
but9.grid(row=1,column=2)
but9.config(font=('verdana',14))
but_add=Button(root,text='+',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_operator('+'))
but_add.grid(row=1,column=3)
but_add.config(font=('verdana',14))

but4=Button(root,text='4',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(4))
but4.grid(row=2,column=0)
but4.config(font=('verdana',14))
but5=Button(root,text='5',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(5))
but5.grid(row=2,column=1)
but5.config(font=('verdana',14))
but6=Button(root,text='6',bg="#32a83a",fg='white',width=5,height=2,command=lambda:get_digit(6))
but6.grid(row=2,column=2)
but6.config(font=('verdana',14))
but_sub=Button(root,text='-',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_operator('-'))
but_sub.grid(row=2,column=3)
but_sub.config(font=('verdana',14))

but3=Button(root,text='3',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(3))
but3.grid(row=3,column=0)
but3.config(font=('verdana',14))
but2=Button(root,text='2',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(2))
but2.grid(row=3,column=1)
but2.config(font=('verdana',14))
but1=Button(root,text='1',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(1))
but1.grid(row=3,column=2)
but1.config(font=('verdana',14))
but_mul=Button(root,text='*',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_operator('*'))
but_mul.grid(row=3,column=3)
but_mul.config(font=('verdana',14))



but_cle=Button(root,text='C',bg='#3ea832',fg='white',width=5,height=2,command=lambda:clear())
but_cle.grid(row=4,column=0)
but_cle.config(font=('verdana',14))
but0=Button(root,text='0',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_digit(0))
but0.grid(row=4,column=1)
but0.config(font=('verdana',14))
but_equal=Button(root,text='=',bg='#3ea832',fg='white',width=5,height=2,command=get_result)
but_equal.grid(row=4,column=2)
but_equal.config(font=('verdana',14))
but_div=Button(root,text='/',bg='#3ea832',fg='white',width=5,height=2,command=lambda:get_operator('/'))
but_div.grid(row=4,column=3)
but_div.config(font=('verdana',14))

root.mainloop()