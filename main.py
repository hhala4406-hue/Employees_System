from tkinter import *
from tkinter import ttk

root = Tk()
root.title("Employees_Managment_System")
#WidthxHeight+placeFromLeft+placeFromTop without spacing
root.geometry("1310x515+10+10")

root.resizable(False,False)
root.configure(bg='#2c3e36')

#====== Entries Frame ======
entries_frame = Frame(root, bg="#505A39")#أداة تقسم البرنامج
entries_frame.place(x=1,y=1,width=360,height=510)
title = Label(entries_frame,text="Employee Info",font=("Calibri",18,"bold"),bg="#505A39",fg="white")
title.place(x=100,y=10)

#Name
LabelName = Label(entries_frame,text="Name",font=("Calibri",12),bg="#505A39",fg="white")
LabelName.place(x=10,y=50)
EnterName =Entry(entries_frame,width=20,font=("Calibri",12))
EnterName.place(x=90,y=50)

#Job
LabelJob = Label(entries_frame,text="Job",font=("Calibri",12),bg="#505A39",fg="white")
LabelJob.place(x=10,y=90)
EnterJob =Entry(entries_frame,width=20,font=("Calibri",12))
EnterJob.place(x=90,y=90)

#Gender
LabelGender = Label(entries_frame,text="Gender",font=("Calibri",12),bg="#505A39",fg="white")
LabelGender.place(x=10,y=130)
#خصائص صندوق اختيار النوع
SelectGender = ttk.Combobox(entries_frame,state="readonly",width=18,font=("Calibri",12))
SelectGender['values'] = ["Male","Female"]
SelectGender.place(x=90,y=130)

#Age
LabelAge = Label(entries_frame,text="Age",font=("Calibri",12),bg="#505A39",fg="white")
LabelAge.place(x=10,y=170)
EnterAge =Entry(entries_frame,width=20,font=("Calibri",12))
EnterAge.place(x=90,y=170)

#Email
LabelEmail = Label(entries_frame,text="Email",font=("Calibri",12),bg="#505A39",fg="white")
LabelEmail.place(x=10,y=210)
EnterEmail =Entry(entries_frame,width=20,font=("Calibri",12))
EnterEmail.place(x=90,y=210)

#Phone
LabelPhone = Label(entries_frame,text="Phone",font=("Calibri",12),bg="#505A39",fg="white")
LabelPhone.place(x=10,y=250)
EnterPhone =Entry(entries_frame,width=20,font=("Calibri",12))
EnterPhone.place(x=90,y=250)

#Address
LabelAddress = Label(entries_frame,text="Address",font=("Calibri",12),bg="#505A39",fg="white")
LabelAddress.place(x=10,y=290)
EnterAddress = Text(entries_frame,width=30,height=2,font=("Calibri",12))
EnterAddress.place(x=10,y=320)

#====== Buttons ======
Btn_Frame = Frame(entries_frame,bg="#505A39")
Btn_Frame.place(x=10,y=380,width=256,height=85)
#Add
btnAdd = Button(Btn_Frame,text="Add Details",width=14,height=1,font=("Calibri",12),fg="white",bg="#16a044",bd=1)
btnAdd.place(x=4,y=5)

#Update
btnUpdate = Button(Btn_Frame,text="Update Details",width=14,height=1,font=("Calibri",12),fg="white",bg="#37479e",bd=1)
btnUpdate.place(x=4,y=50)

#Delete
btnDelete = Button(Btn_Frame,text="Delete Employee",width=14,height=1,font=("Calibri",12),fg="white",bg="#c0581b",bd=1)
btnDelete.place(x=130,y=5)

#Clear
btnClear = Button(Btn_Frame,text="Clear Details",width=14,height=1,font=("Calibri",12),fg="white",bg="#9b8111",bd=1)
btnClear.place(x=130,y=50)



root.mainloop()