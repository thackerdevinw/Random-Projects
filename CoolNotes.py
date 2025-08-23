from tkinter import *
from tkinter import filedialog, messagebox
import sys, os

filename = None
root = Tk()
text = Text(root, undo=True, autoseparators=True, maxundo=-1)
text.pack(expand=True, fill='both')

# --- Load file from command line argument (if any) ---
if len(sys.argv) > 1:
    fpath = sys.argv[1]
    if os.path.isfile(fpath):
        try:
            try:
                with open(fpath, "r", encoding="utf-8") as f:
                    t = f.read()
            except UnicodeDecodeError:
                with open(fpath, "r", encoding="cp1252") as f:  # Windows fallback
                    t = f.read()
            text.insert("1.0", t)
            filename = fpath
        except Exception as e:
            messagebox.showerror("Error", f"Could not open {fpath}\n\n{e}")

# --- File operations ---
def newFile():
    global filename
    filename = "Untitled"
    text.delete("1.0", END)

def saveFile():
    global filename
    if not filename or filename == "Untitled":
        saveAs()
        return
    t = text.get("1.0", END)
    with open(filename, 'w', encoding="utf-8") as f:
        f.write(t.rstrip())

def saveAs():
    global filename
    fpath = filedialog.asksaveasfilename(defaultextension=".txt")
    if fpath:
        t = text.get("1.0", END)
        try:
            with open(fpath, 'w', encoding="utf-8") as f:
                f.write(t.rstrip())
            filename = fpath
        except:
            messagebox.showerror("Error", "Could not save file.")

def openFile():
    fpath = filedialog.askopenfilename(filetypes=[("Text files","*.txt"), ("All files","*.*")])
    if fpath:
        try:
            try:
                with open(fpath, 'r', encoding="utf-8") as f:
                    t = f.read()
            except UnicodeDecodeError:
                with open(fpath, 'r', encoding="cp1252") as f:
                    t = f.read()
            text.delete("1.0", END)
            text.insert("1.0", t)
            global filename
            filename = fpath
        except Exception as e:
            messagebox.showerror("Error", f"Could not open {fpath}\n\n{e}")

# --- Scrollbar ---
scrollbar = Scrollbar(text, command=text.yview)
scrollbar.pack(side=RIGHT, fill=Y)
text.config(yscrollcommand=scrollbar.set)

# --- Key bindings and cursor movement ---
def move_left(event): 
    text.mark_set("insert", "insert -1c")
    extend_highlight()
    return "break"
def move_right(event): 
    text.mark_set("insert", "insert +1c")
    extend_highlight()
    return "break"
def move_up(event): 
    text.mark_set("insert", "insert -1l")
    extend_highlight()
    return "break"
def move_down(event):
    text.mark_set("insert", "insert +1l")
    extend_highlight()
    return "break"
def move_to_beginning(event):
     text.mark_set("insert", "insert linestart")
     extend_highlight()
     return "break"
def move_to_end(event):
     text.mark_set("insert", "insert lineend")
     extend_highlight()
     return "break"

# --- Highlighting Text ---
selection_start=None
def start_or_end_highlight(event=None):
    global selection_start
    if selection_start:
        stop_highlight()
    else:
        selection_start=text.index(INSERT)
    return "break"
def extend_highlight(event=None):
    global selection_start
    if selection_start:
        text.tag_remove(SEL, "1.0", END)
        if text.compare(INSERT, ">", selection_start):
            text.tag_add(SEL, selection_start, INSERT)
        else:
            text.tag_add(SEL, INSERT, selection_start)
        text.see(INSERT)
    return None
def stop_highlight(event=None):
    global selection_start
    selection_start = None
    text.tag_remove(SEL, "1.0", END)
    return None

# --- Copy and Paste Commands ---
def copy_selected_text(event=None): 
    text.event_generate("<<Copy>>")
    stop_highlight()
    return "break"
def paste_selected_text(event=None): 
    text.event_generate("<<Paste>>")
    stop_highlight()
    return "break"
def cut_selected_text(event=None): 
    text.event_generate("<<Cut>>")
    stop_highlight()
    return "break"

# --- Undo and Redo Action ---
def undo_action(event=None):
    try:
        text.edit_undo()
    except:
        pass
    return "break"
def redo_action(event=None):
    try:
        text.edit_redo()
    except:
        pass
    return "break"

# --- File Manipulation ---
def quick_save_file(event):
    saveFile()
    return "break"

def open_new_file(event):
    if messagebox.askyesno("New File", "Are you sure? Unsaved changes will be lost."):
        newFile()
    return "break"

def quit_confirmation(event=None):
    if messagebox.askyesno("Quit", "Are you sure? Unsaved changes will be lost."):
        root.destroy()
    return "break"

# --- Cursor Movement ---
text.bind("<Control-b>", move_left)
text.bind("<Control-f>", move_right)
text.bind("<Control-p>", move_up)
text.bind("<Control-n>", move_down)
text.bind("<Control-a>", move_to_beginning)
text.bind("<Control-e>", move_to_end)
# --- Highlighting ---
text.bind("<Control-space>", start_or_end_highlight)
text.bind("<Escape>", stop_highlight)
#text.bind("<KeyRelease>", extend_highlight)
text.bind("<Control-c>", copy_selected_text)
text.bind("<Control-v>", paste_selected_text)
text.bind("<Control-k>", cut_selected_text)
# --- Undo / Redo ---
text.bind("<Control-y>", undo_action)
text.bind("<Control-u>", redo_action)
# --- File Manipulation ---
text.bind("<Control-s>", quick_save_file)
text.bind("<Control-o>", open_new_file)

# --- GUI setup ---
root.title("My Python Text Editor")
root.minsize(width=850,height=750)
root.maxsize(width=850,height=750)
menubar = Menu(root)
filemenu = Menu(menubar)
filemenu.add_command(label='New',command=newFile)
filemenu.add_command(label='Open', command=openFile)
filemenu.add_command(label='Save', command=saveFile)
filemenu.add_command(label='Save as...', command=saveAs)
filemenu.add_separator()
filemenu.add_command(label='Quit', command=quit_confirmation)
menubar.add_cascade(label='File', menu=filemenu)
root.protocol("WM_DELETE_WINDOW", quit_confirmation)
root.config(menu=menubar)
root.mainloop()
