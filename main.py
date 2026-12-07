from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from mydb import DataBase

mydb = DataBase("Employees.db")



root = Tk()
root.title("Employees_Managment_System")
#WidthxHeight+placeFromLeft+placeFromTop without spacing
root.geometry("1310x515+10+10")

root.resizable(False,False)
root.configure(bg='#2c3e36')

name = StringVar()
job = StringVar()
gender = StringVar()
email = StringVar()
phone = StringVar()
age = StringVar()

#اذا اردت اضافة صورة لوجو
'''logo = PhotoImage(file="logo.png")
lbl_logo = Label(root,image=logo)
lbl_logo.place(x=10,y=520,width=350,height=450)'''


#======= Table frame =======
tree_frame = Frame(root,bg="white")
tree_frame.place(x=365,y=3,width=940,height=510)
style = ttk.Style()
style.configure("mystyle.Treeview",font=("Calibri",12),rowheight=50)
style.configure("mystyle.Treeview.Heading",font=("Calibri",12))
tv = ttk.Treeview(tree_frame,columns=(1,2,3,4,5,6,7,8),style="mystyle.Treeview")
#ID
tv.heading("1",text="ID")
tv.column("1",width="40")
#name
tv.heading("2",text="Name")
tv.column("2",width="140")
#age
tv.heading("3",text="Age")
tv.column("3",width="50")

#job
tv.heading("4",text="Job")
tv.column("4",width="120")
#Email
tv.heading("5",text="Email")
tv.column("5",width="150")
#Gender
tv.heading("6",text="Gender")
tv.column("6",width="90")
#Phone
tv.heading("7",text="Phone")
tv.column("7",width="150")

#Address
tv.heading("8",text="Address")
tv.column("8",width="190")

for col in ("1","2","3","4","5","6","7","8"):
    tv.heading(col, anchor="center")
    tv.column(col, anchor="center")

#====== Entries Frame ======
entries_frame = Frame(root, bg="#505A39")#أداة تقسم البرنامج
entries_frame.place(x=1,y=1,width=360,height=510)
title = Label(entries_frame,text="Employee Info",font=("Calibri",18,"bold"),bg="#505A39",fg="white")
title.place(x=100,y=10)

#Name
LabelName = Label(entries_frame,text="Name",font=("Calibri",12),bg="#505A39",fg="white")
LabelName.place(x=10,y=50)
EnterName =Entry(entries_frame,textvariable = name,width=20,font=("Calibri",12))
EnterName.place(x=90,y=50)

#Job
LabelJob = Label(entries_frame,text="Job",font=("Calibri",12),bg="#505A39",fg="white")
LabelJob.place(x=10,y=90)
EnterJob =Entry(entries_frame,textvariable = job,width=20,font=("Calibri",12))
EnterJob.place(x=90,y=90)

#Gender
LabelGender = Label(entries_frame,text="Gender",font=("Calibri",12),bg="#505A39",fg="white")
LabelGender.place(x=10,y=130)
#خصائص صندوق اختيار النوع
SelectGender = ttk.Combobox(entries_frame,textvariable = gender,state="readonly",width=18,font=("Calibri",12))
SelectGender['values'] = ["Male","Female"]
SelectGender.place(x=90,y=130)

#Age
LabelAge = Label(entries_frame,text="Age",font=("Calibri",12),bg="#505A39",fg="white")
LabelAge.place(x=10,y=170)
EnterAge =Entry(entries_frame,textvariable = age,width=20,font=("Calibri",12))
EnterAge.place(x=90,y=170)

#Email
LabelEmail = Label(entries_frame,text="Email",font=("Calibri",12),bg="#505A39",fg="white")
LabelEmail.place(x=10,y=210)
EnterEmail =Entry(entries_frame,textvariable = email,width=20,font=("Calibri",12))
EnterEmail.place(x=90,y=210)

#Phone
LabelPhone = Label(entries_frame,text="Phone",font=("Calibri",12),bg="#505A39",fg="white")
LabelPhone.place(x=10,y=250)
EnterPhone =Entry(entries_frame,textvariable = phone,width=20,font=("Calibri",12))
EnterPhone.place(x=90,y=250)

#Address
LabelAddress = Label(entries_frame,text="Address",font=("Calibri",12),bg="#505A39",fg="white")
LabelAddress.place(x=10,y=290)
EnterAddress = Text(entries_frame,width=30,height=2,font=("Calibri",12))
EnterAddress.place(x=10,y=320)

#====== Defines ======
def hide():
    root.geometry("360x515+10+10")

def show():
    root.geometry("1310x515+10+10")

btn_hide = Button(entries_frame,text="Hide",bg="red",fg="white",cursor="hand2",command=hide)
btn_hide.place(x=270,y=15)

btn_show = Button(entries_frame,text="Show",bg="green",fg="white",cursor="hand2",command=show)
btn_show.place(x=310,y=15)

def getData(event):
    selected_row = tv.focus()
    data = tv.item(selected_row)
    global row
    row = data["values"]
    name.set(row[1])
    age.set(row[2])
    job.set(row[3])
    email.set(row[4])
    gender.set(row[5])
    phone.set(row[6])
    EnterAddress.delete(1.0,END)
    EnterAddress.insert(END,row[7])

def displayAll():
    tv.delete(*tv.get_children())
    for row in mydb.fetch():
        tv.insert("",END,values=row)


def clear():
     name.set("")
     age.set("")
     job.set("")
     email.set("")
     gender.set("")
     phone.set("")
     EnterAddress.delete(1.0,END)
def add_employee():
    if EnterName.get() == "" or EnterAge.get() == "" or EnterEmail.get() == "" or EnterPhone.get() == "" or SelectGender.get() == "" or EnterAddress.get(1.0,END) == "" or EnterJob.get() == "":
        messagebox.showerror("Error","Please fill all the entries")
        return
    mydb.insert(EnterName.get(),EnterAge.get(),EnterJob.get(),EnterEmail.get(),SelectGender.get(),EnterPhone.get(),EnterAddress.get(1.0,END))
    messagebox.showinfo("Success","New employee added")
    clear()
    displayAll()
def delete():
    selected_row = tv.focus()
    data = tv.item(selected_row)
    global row
    row = data["values"]
    mydb.remove(row[0])
    clear()
    displayAll()

def update():
    selected_row = tv.focus()
    data = tv.item(selected_row)
    global row
    row = data["values"]
    if EnterName.get() == "" or EnterAge.get() == "" or EnterEmail.get() == "" or EnterPhone.get() == "" or SelectGender.get() == "" or EnterAddress.get(1.0,END) == "" or EnterJob.get() == "":
        messagebox.showerror("Error","Please fill all the entries")
        return
    mydb.update(row[0],EnterName.get(),EnterAge.get(),EnterJob.get(),EnterEmail.get(),SelectGender.get(),EnterPhone.get(),EnterAddress.get(1.0,END))
    messagebox.showinfo("Success","The employee data is updated")
    clear()
    displayAll()
#====== Buttons ======
Btn_Frame = Frame(entries_frame,bg="#505A39")
Btn_Frame.place(x=10,y=380,width=256,height=85)
#Add
btnAdd = Button(Btn_Frame,text="Add Details",cursor="hand2",width=14,height=1,font=("Calibri",12),fg="white",bg="#16a044",bd=1, command=add_employee)
btnAdd.place(x=4,y=5)

#Update
btnUpdate = Button(Btn_Frame,text="Update Details",cursor="hand2",width=14,height=1,font=("Calibri",12),fg="white",bg="#37479e",bd=1,command=update)
btnUpdate.place(x=4,y=50)

#Delete
btnDelete = Button(Btn_Frame,text="Delete Employee",cursor="hand2",width=14,height=1,font=("Calibri",12),fg="white",bg="#c0581b",bd=1,command=delete)
btnDelete.place(x=130,y=5)

#Clear
btnClear = Button(Btn_Frame,text="Clear Details",cursor="hand2",width=14,height=1,font=("Calibri",12),fg="white",bg="#9b8111",bd=1,command=clear)
btnClear.place(x=130,y=50)


tv["show"] = "headings"#لإحتوائهم في البرنامج بشكل مرتب

tv.bind("<ButtonRelease-1>",getData)
tv.place(x=1,y=1,width=940,height=510)
displayAll()
root.mainloop()