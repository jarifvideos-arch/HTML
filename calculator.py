from tkinter import*
from tkinter import messagebox
from PIL import Image,ImageTk
root=Tk()
root.title("Counter")
root.configure(bg="light blue")
root.geometry("650x400")
upload=Image.open("OIP.wepb")
upload=upload.resize((300,300))
finalimage=ImageTk.PhotoImage(upload)
label=Label(root,image=finalimage,bg="light blue")
label.place(x=180,y=20)
label1=Label(root,text="Welcome to the Application.",bg="light blue")
label1.pack(relx=0.5,y=340,anchor=CENTER)
def msg():
    MsgBox=messagebox.showinfo("Alert","Do you want to calculate the Denomination Count?")
    if MsgBox=="ok":
        topwin()
button1=Button(root,text="Let's get started!",command=msg,bg="brown",fg="white")
button1.place(x=260,y=360)
def topwin():
    top=Toplevel()
    top.tile("Calculator")
    top.configure(bg="light grey")
    top.geometry("600x350+50+50")
    label=Label(top,text="Enter amount",bg="light grey")
    lbl=Label(top,text="Here are the number of notes.",bg="light grey")
    l1=Label(top,text="2000",bg="light grey")
    l2=Label(top,text="500",bg="light grey")
    l3=Label(top,text="100",bg="light grey")
    t1=Entry(top)
    t2=Entry(top)
    t3=Entry(top)
