import tkinter as t

def add():
    task = task_entry.get()
    if task:
        task_listbox.insert(t.END, task)
        task_entry.delete(0, t.END)

def delete():
    try:
        selected_task = task_listbox.curselection()
        task_listbox.delete(selected_task)
    except IndexError:
        pass



def on_leave(event):
    event.widget['background'] = 'lightblue'
    event.widget['foreground'] = 'black'

#main window
app = t.Tk()
app.title("My to do list")
app.geometry("600x700")
app.eval('tk::PlaceWindow . center')

#input label
task_label = t.Label(app, text="Input your task here:", font=("Cooper Black", 15, "bold"), bg="#C8A2C8")
task_label.pack()

#entry widget
task_entry = t.Entry(app, width=30, font=("Comic Sans", 12, "bold"), bg="pink")
task_entry.pack(pady=20)

#entering using enter key
task_entry.bind("<Return>", lambda event: add())

#add button
add_button = t.Button(app, text="Add your task", width=20, command=add)
add_button.pack(pady=5)
add_button.bind("<Leave>", on_leave)
add_button.config(command=add)


#list label
listbox_label = t.Label(app, text="Pending tasks:", font=("Comic Sans", 12, "bold"), bg="#C8A2C8")
listbox_label.pack(pady=(10))

#frame
frame = t.Frame(app)
frame.pack()

#scrollbar
scrollbar = t.Scrollbar(frame)
scrollbar.pack(side=t.RIGHT, fill=t.Y)

#delete button
delete_button = t.Button(app, text="Delete your task", width=20, command=delete)
delete_button.pack(pady=5)
delete_button.bind("<Leave>", on_leave)

#app colour
app.configure(bg="#C8A2C8")

#listbox
task_listbox = t.Listbox(frame, width=50, height=10, font=("Copper Black", 12), bg="pink", yscrollcommand=scrollbar.set)
task_listbox.pack(side=t.LEFT)

scrollbar.config(command=task_listbox.yview)

app.mainloop()
