import tkinter as tk
from tkinter import messagebox

def check():
    global winner
    for combo in [[0,1,2],[3,4,5],[6,7,8],[0,3,6],[1,4,7],[2,5,8],[0,4,8],[2,4,6]]:
        if buttons[combo[0]]["text"]==buttons[combo[1]]["text"]==buttons[combo[2]]["text"]!="":
            winner=True
            buttons[combo[0]].config(bg="green")
            buttons[combo[1]].config(bg="green")
            buttons[combo[2]].config(bg="green")
            messagebox.showinfo("tic-tac-toe",f"player {buttons[combo[0]]['text']} wins!")
            return True
    return False

def button(index):
    if buttons[index]["text"] == "" and not winner:
        buttons[index]["text"] = current_player

        if check():
            return

        if all(btn["text"] != "" for btn in buttons):
            messagebox.showinfo("tic-tac-toe", "Game Draw!")
            return

        toggle_player()
def toggle_player():
    global current_player
    current_player="X" if current_player=="O" else "O"   
    label.config(text=f"player{current_player}'s turn")                 

root=tk.Tk()
root.title("TIC-TAC-TOE") 

buttons=[tk.Button(root,text="",font=("normal",25),width=6,height=2,command=lambda i=i: button(i)) for i in range(9)]
for i ,btn in enumerate(buttons):
    btn.grid(row=i//3,column=i%3)

current_player="X"
winner=False
label=tk.Label(root,text=f"player{current_player}'s turn",font=("Arial",16))
label.grid(row=3,column=0,columnspan=3)    
root.mainloop()