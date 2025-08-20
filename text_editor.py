from tkinter import *
from tkinter import filedialog, messagebox

filename = None
root = Tk()
text = Text(root)
text.pack(expand=True, fill='both')


def newFile():
    global filename
    filename = "Untitled"
    text.delete(0.0, END)

def saveFile():
    global filename
    t = text.get(0.0, END)
    f = open(filename, 'w')
    f.write(t)
    f.close()
def saveAs():
    global filename
    # Ask user for filename
    fpath = filedialog.asksaveasfilename(defaultextension=".txt")
    if fpath:  # user did not cancel
        t = text.get(0.0, END)
        try:
            with open(fpath, 'w') as f:
                f.write(t.rstrip())
            filename = fpath  # update global filename
        except:
            print("Error, could not save.")

def openFile():
    fpath = filedialog.askopenfilename(filetypes=[("Text files","*.txt"), ("All files","*.*")])
    if fpath:
        with open(fpath, 'r') as f:
            t = f.read()
        text.delete(0.0, END)
        text.insert(0.0, t)
        global filename
        filename = fpath  # update current filename


# --- Scrollbar ---
scrollbar = Scrollbar(text, command=text.yview)
scrollbar.pack(side=RIGHT, fill=Y)
text.config(yscrollcommand=scrollbar.set)

# --- cursor movement ---
def move_left(event):
    text.mark_set("insert", "insert -1c")
    return "break"  # prevent default behavior

def move_right(event):
    text.mark_set("insert", "insert +1c")
    return "break"

def move_up(event):
    text.mark_set("insert", "insert -1l")
    return "break"

def move_down(event):
    text.mark_set("insert", "insert +1l")
    return "break"

def move_to_beginning(event):
    text.mark_set("insert", "insert linestart")
    return "break"

def move_to_end(event):
    text.mark_set("insert", "insert lineend")
    return "break"

# --- Save file keybind shortcut ---
def quick_save_file(event):
    global filename
    # if filename is None or Untitled, call Save As instead
    if not filename or filename == "Untitled":
        saveAs()
    else:
        saveFile()
    return "break"

# --- Open new file shortcut keybind ---
def open_new_file(event):
    answer = messagebox.askyesno("New File", "Are you sure you want to create a new file? Unsaved changes will be lost.")
    if answer:
        newFile()
    return "break"

def quit_confirmation(event=None):
    answer = messagebox.askyesno("Quit", "Are you sure you want to quit? Unsaved changes will be lost.")
    if answer:
        root.destroy()
    return "break"

# --- Key bindings ---
text.bind("<Control-b>", move_left)
text.bind("<Control-f>", move_right)
text.bind("<Control-p>", move_up)
text.bind("<Control-n>", move_down)
text.bind("<Control-a>", move_to_beginning)
text.bind("<Control-e>", move_to_end)
text.bind("<Control-s>", quick_save_file)
text.bind("<Control-n>", open_new_file)


root.title("My Python Text Editor")
root.minsize(width=850,height=750)
root.maxsize(width=850,height=750)

entry_label = Entry(root)
entry_label.focus()

menubar = Menu(root)
filemenu = Menu(menubar)
filemenu.add_command(label='New',command=newFile)
filemenu.add_command(label='Open', command=openFile)
filemenu.add_command(label='Save', command=saveFile)
filemenu.add_command(label='Save as...', command=saveAs)
filemenu.add_separator
filemenu.add_command(label='Quit', command=quit_confirmation)
menubar.add_cascade(label='File', menu=filemenu)

root.protocol("WM_DELETE_WINDOW",quit_confirmation)
root.config(menu=menubar)
root.mainloop()