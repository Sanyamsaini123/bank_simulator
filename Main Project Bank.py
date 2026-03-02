import email
from tkinter import Tk,Label,Frame,Entry,Button,simpledialog,messagebox
from tkinter.ttk import Combobox
import time
import generator
import tables
import mailing
import sqlite3
from PIL import Image,ImageTk
tables.create_tables()
def update_time():
    datetime=time.strftime("%d-%b-%y  %r")
    dt_lbl.config(text=datetime)
    dt_lbl.after(1000,update_time)

def forgot_screen():
    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75) 


    def Back():
      frm.destroy()
      main_screen()

    def send_forgot_otp():
        acn=acn_entry.get()
        email=email_entry.get()

        conobj=sqlite3.connect(database="bank.sqlite")
        curobj=conobj.cursor()
        query="select name,pass from accounts where acn=? and email=?"
        curobj.execute(query,(acn,email))
        tup=curobj.fetchone()
        conobj.close()
        if tup!=None:
              name=tup[0]
              pwd=tup[1]
              otp=generator.forgot_otp()
              text=f"""Welcome {name},
Your OTP is {otp}"""
              mailing.forgot_mail(email,text)
              messagebox.showinfo("Forgot Password","OTP Sent To Your Registered Email")
              
              uotp=simpledialog.askstring("Forgot Password","Enter OTP")
              if uotp==otp:
                    npwd=simpledialog.askstring("Forgot Password","Enter New Password")
                    conobj=sqlite3.connect(database="bank.sqlite")
                    curobj=conobj.cursor()
                    query="update accounts set pass=? where acn=?"
                    curobj.execute(query,(npwd,acn))
                    conobj.commit()
                    conobj.close()
                    messagebox.showinfo("Forgot Password","Password Updated Successfully")
              else:
                    messagebox.showerror("Forgot Password","Invalid OTP")


        else:
           messagebox.showerror("Forgot","Invalid Details")







    back_btn=Button(frm,text="Back",font=("ariel",20,"bold"),
                       bg="powder blue",bd=5,command=Back)
    back_btn.place(relx=0,rely=0)


    acn_lbl=Label(frm,text="ACN",font=("Arial",20,"bold"),bg="pink")
    acn_lbl.place(relx=.3,rely=.2)

    acn_entry=Entry(frm,font=("Arial",20,"bold"),bd=5)
    acn_entry.place(relx=.4,rely=.2)
    acn_entry.focus()

    emai_lbl=Label(frm,text="EMAIL",font=("Arial",20,"bold"),bg="pink")
    emai_lbl.place(relx=.3,rely=.3)

    email_entry=Entry(frm,font=("Arial",20,"bold"),bd=5)
    email_entry.place(relx=.4,rely=.3)


    
    otp_btn=Button(frm,text="Send Otp",font=("ariel",20,"bold"),
                       bg="powder blue",bd=5,command=send_forgot_otp)
    otp_btn.place(relx=.45,rely=.4)


def customer_screen(uacn):
    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    def logout():
        frm.destroy()
        main_screen()

    def show(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
       title_lbl=Label(ifrm,text="This Is Show Details Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack() 

       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       query="select * from accounts where acn=?"
       curobj.execute(query,(uacn,))
       tup=curobj.fetchone()
       conobj.close()

       text=f"""Account No: {tup[0]}

Email: {tup[2]}

Adhar: {tup[3]}

Mobile No: {tup[4]}

Balance: {tup[5]}

Open Date: {tup[6]}"""
       info_lbl=Label(ifrm,text=text,font=("Arial",20),bg="white",fg="black")
       info_lbl.place(relx=.2,rely=.1)




    def edit(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)

       def update():
           name=name_entry.get()
           mobile=mob_entry.get()
           email=email_entry.get()
           pwd=pass_entry.get()

           conobj=sqlite3.connect(database="bank.sqlite")
           curobj=conobj.cursor()
           query="update accounts set name=?,mobile=?,email=?,pass=? where acn=?"
           curobj.execute(query,(name,mobile,email,pwd,uacn))
           conobj.commit()
           conobj.close()
           messagebox.showinfo("Edit Details","Details Updated Successfully")

       title_lbl=Label(ifrm,text="This Is Edit Details Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack() 


       name_lbl=Label(ifrm,text="Name",font=("Arial",15,"bold"),bg="white")
       name_lbl.place(relx=.1,rely=.10)
       name_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       name_entry.place(relx=.1,rely=.17)
       name_entry.focus()

       email_lbl=Label(ifrm,text="Email",font=("Arial",15,"bold"),bg="white")
       email_lbl.place(relx=.5,rely=.30)
       email_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       email_entry.place(relx=.5,rely=.37)

       
       mob_lbl=Label(ifrm,text="Mobile No",font=("Arial",15,"bold"),bg="white")
       mob_lbl.place(relx=.1,rely=.30)
       mob_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       mob_entry.place(relx=.1,rely=.37)

       pass_lbl=Label(ifrm,text="Password",font=("Arial",15,"bold"),bg="white")
       pass_lbl.place(relx=.5,rely=.10)
       pass_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       pass_entry.place(relx=.5,rely=.17)

       update_btn=Button(ifrm,text="Update & Save",font=("ariel",20,"bold"),
                       bg="green",bd=5,fg="white",width=12,command=update)
       update_btn.place(relx=.35,rely=.65)


       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       query="select name,mobile,email,pass from accounts where acn=?"
       curobj.execute(query,(uacn,))
       tup=curobj.fetchone()
       conobj.close()

       name_entry.insert(0,tup[0])
       mob_entry.insert(0,tup[1])
       email_entry.insert(0,tup[2])
       pass_entry.insert(0,tup[3])



    def deposit(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
       title_lbl=Label(ifrm,text="This Is Deposit Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack() 
       uamt=simpledialog.askfloat("Deposit","Amount")
       if uamt==None or uamt<=0:
           messagebox.showerror("Deposit","Invalid Amount")
           return

       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       query="update accounts set bal=bal+? where acn=?"
       curobj.execute(query,(uamt,uacn))
       conobj.commit()
       conobj.close()
       messagebox.showinfo("Deposit",f"{uamt} Deposited Successfully") 
  
    def withdraw(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
       title_lbl=Label(ifrm,text="This Is Withdraw Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack() 
       uamt=simpledialog.askfloat("Withdraw","Amount")
       if uamt==None or uamt<=0:
          messagebox.showerror("Withdraw","Invalid Amount")
          return

       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       query="select bal from accounts where acn=?"
       curobj.execute(query,(uacn,))
       bal=curobj.fetchone()[0]
       conobj.close()
       if bal>=uamt:
          conobj=sqlite3.connect(database="bank.sqlite")
          curobj=conobj.cursor()
          query="update accounts set bal=bal-? where acn=?"
          curobj.execute(query,(uamt,uacn))
          conobj.commit()
          conobj.close()
          messagebox.showinfo("Withdraw",f"{uamt} Withdrawn Successfully")
       else:
          messagebox.showerror("Withdraw","Insufficient Balance")

    def transfer(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.2,rely=.1,relwidth=.7,relheight=.7)
       title_lbl=Label(ifrm,text="This Is Transfer Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack() 

       toacn=simpledialog.askinteger("Transfer","Account No")
       if toacn==None:
          messagebox.showerror("Transfer","Invalid Account No")
          return
       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       query="select *from accounts where acn=?"
       curobj.execute(query,(toacn,))
       tup=curobj.fetchone()
       conobj.close()
       if tup!=None:
           uamt=simpledialog.askfloat("Transfer","Amount")

           conobj=sqlite3.connect(database="bank.sqlite")
           curobj=conobj.cursor()
           query="select bal from accounts where acn=?"
           curobj.execute(query,(uacn,))
           bal=curobj.fetchone()[0]
           conobj.close()
           if bal>=uamt:
            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query1="update accounts set bal=bal-? where acn=?"
            query2="update accounts set bal=bal+? where acn=?"
            curobj.execute(query1,(uamt,uacn))
            curobj.execute(query2,(uamt,toacn))
            conobj.commit() 
            conobj.close()
            messagebox.showinfo("Transfer",f"{uamt} Transferred Successfully to {toacn}")
           else:
            messagebox.showerror("Withdraw","Insufficient Balance")
 
       else:
           messagebox.showerror("Transfer","Account Does Not Exists")   


    conobj=sqlite3.connect(database="bank.sqlite")
    curobj=conobj.cursor()
    query="select name from accounts where acn=?"
    curobj.execute(query,(uacn,))
    name=curobj.fetchone()[0]
    conobj.close() 
    
    wel_lbl=Label(frm,text=f"Welcome {name.capitalize()}",
                       font=("Arial",20,"bold"),bg="pink",fg="purple")
    wel_lbl.place(relx=.0,rely=.0) 

    logout_btn=Button(frm,text="Logout",font=("Arial",20,"bold"),
                       bg="powder blue",command=logout,bd=5)
    logout_btn.place(relx=.9,rely=.85)

    show_btn=Button(frm,text="Show Details",font=("Arial",20,"bold"),
                       bg="powder blue",bd=5,width=12,command=show)
    show_btn.place(relx=.001,rely=.1)
    
    edit_btn=Button(frm,text="Edit Details",font=("Arial",20,"bold"),
                       bg="powder blue",bd=5,width=12,command=edit)
    edit_btn.place(relx=.001,rely=.25)
 
    deposit_btn=Button(frm,text="Deposit",font=("Arial",20,"bold"),
                       bg="green",bd=5,width=12,fg="white",command=deposit)
    deposit_btn.place(relx=.001,rely=.4)

    
    withdraw_btn=Button(frm,text="Withdraw",font=("Arial",20,"bold"),
                       bg="red",bd=5,width=12,fg="white",command=withdraw)
    withdraw_btn.place(relx=.001,rely=.55)

  
    transfer_btn=Button(frm,text="Transfer",font=("Arial",20,"bold"),
                       bg="purple",bd=5,width=12,fg="white",command=transfer)
    transfer_btn.place(relx=.001,rely=.7)


def admin_screen():
    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    def logout():
        frm.destroy()
        main_screen()

    wel_lbl=Label(frm,text="Welcome Admin",
                       font=("Arial",20,"bold"),bg="pink",fg="purple")
    wel_lbl.place(relx=.0,rely=.0) 

    logout_btn=Button(frm,text="Logout",font=("Arial",20,"bold"),
                       bg="powder blue",command=logout,bd=5)
    logout_btn.place(relx=.9,rely=.85)




    def new(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.1,rely=.2,relwidth=.75,relheight=.6)
       
       def open_acn():  
         name=name_entry.get()
         email=email_entry.get()
         mob=mob_entry.get()
         adhar=adhar_entry.get() 
         bal=0
         opendate=time.strftime("%d-%b-%y %r")
         pwd=generator.password()
         conobj=sqlite3.connect(database="bank.sqlite")
         curobj=conobj.cursor()
         query="insert into accounts values(Null,?,?,?,?,?,?,?)"
         curobj.execute(query,(name,email,adhar,mob,bal,opendate,pwd))
         conobj.commit()
         conobj.close()
 
         conobj=sqlite3.connect(database="bank.sqlite")
         curobj=conobj.cursor()
         query="select MAX(acn) from accounts"
         curobj.execute(query)
         acn=curobj.fetchone()[0]
         conobj.close()
       
         text=f"""Welcome {name},
We Have Successfully Opened Your Account In ABC Bank.
This Is Your Credentials:
ACN: {acn}
Your Password Is {pwd}"""


         mailing.openacn_mail(email,text)
         messagebox.showinfo("Account Opened","We Have Opened Your Account And Mailes Credentials")

       title_lbl=Label(ifrm,text="This Is New Account Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack()  


       name_lbl=Label(ifrm,text="Name",font=("Arial",15,"bold"),bg="white")
       name_lbl.place(relx=.1,rely=.10)
       name_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       name_entry.place(relx=.1,rely=.17)
       name_entry.focus()

       email_lbl=Label(ifrm,text="Email",font=("Arial",15,"bold"),bg="white")
       email_lbl.place(relx=.5,rely=.30)
       email_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       email_entry.place(relx=.5,rely=.37)

       
       mob_lbl=Label(ifrm,text="Mobile No",font=("Arial",15,"bold"),bg="white")
       mob_lbl.place(relx=.1,rely=.30)
       mob_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       mob_entry.place(relx=.1,rely=.37)

       adhar_lbl=Label(ifrm,text="Aadhar No",font=("Arial",15,"bold"),bg="white")
       adhar_lbl.place(relx=.5,rely=.10)
       adhar_entry=Entry(ifrm,font=("Arial",20,"bold"),bd=5)
       adhar_entry.place(relx=.5,rely=.17)

       open_btn=Button(ifrm,text="Open Account",font=("ariel",20,"bold"),
                       bg="green",bd=5,fg="white",width=12,command=open_acn)
       open_btn.place(relx=.35,rely=.65)



    def view(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.1,rely=.2,relwidth=.75,relheight=.6)
       title_lbl=Label(ifrm,text="This Is View Account Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack() 

       uacn=simpledialog.askinteger("View Account","Enter Account No") 
       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       query="select*from accounts where acn=?"
       curobj.execute(query,(uacn,))
       tup=curobj.fetchone()
       conobj.close()
       if tup!=None:
           messagebox.showinfo("details",tup)
       else:
           messagebox.showerror("details","accountdoes not exists")

    def close(): 
       ifrm=Frame(frm,highlightbackground="black",highlightthickness=2)
       ifrm.configure(bg="white")
       ifrm.place(relx=.1,rely=.2,relwidth=.75,relheight=.6)
       title_lbl=Label(ifrm,text="This Is Close Account Screen",
                       font=("Arial",20,"bold"),bg="white",fg="purple")
       title_lbl.pack()  
       
       uacn=simpledialog.askinteger("Close Account","Enter Account No")
       conobj=sqlite3.connect(database="bank.sqlite")
       curobj=conobj.cursor()
       curobj.execute("delete from accounts where acn=?",(uacn,))
       conobj.commit()
       if curobj.rowcount==0:
         messagebox.showerror("Error","Account Does Not found")
       else:
        messagebox.showinfo("Success","Account Closed Successfully")
        conobj.close()

    newacn_btn=Button(frm,text="New Account",font=("ariel",20,"bold"),
                       bg="green",bd=5,fg="white",width=12,command=new)
    newacn_btn.place(relx=.1,rely=.05)

    viewacn_btn=Button(frm,text="View Account",font=("ariel",20,"bold"),
                       bg="powder blue",bd=5,width=13,command=view)
    viewacn_btn.place(relx=.4,rely=.05)

    closeacn_btn=Button(frm,text="Close Account",font=("ariel",20,"bold"),
                       bg="red",bd=5,fg="white",width=12,command=close)
    closeacn_btn.place(relx=.7,rely=.05)



def main_screen(): 
    def refresh():
          gen_cap=generator.Capcha()
          cap_lbl.configure(text=gen_cap)

    def forgot():
        frm.destroy()
        forgot_screen()

    def login():
        utype=user_combo.get()
        uacn=acn_entry.get()
        upass=pass_entry.get()
        ucap=cap_entry.get()

        if len(acn_entry.get())==0 or len(upass)==0 or len(ucap)==0:
            messagebox.showerror("Login","All Fields Are Required")
            return
        global gen_cap
        gen_cap=cap_lbl.cget("text").replace(" ","")
        if ucap!=gen_cap:
            messagebox.showerror("Login","Invalid Capcha")
            refresh()
            cap_entry.delete(0,"end")
            cap_entry.focus()
            return

        if utype=="Admin":
            if uacn=="0" and upass=="admin":
             frm.destroy()  
             admin_screen()
            else:
              messagebox.showerror("Login","Invalid Admin Credentials") 

        elif utype=="Customer":
            conobj=sqlite3.connect(database="bank.sqlite")
            curobj=conobj.cursor()
            query="select*from accounts where acn=? and pass=?"
            curobj.execute(query,(uacn,upass))
            tup=curobj.fetchone()
            if tup!=None:
                frm.destroy()
                customer_screen(uacn)
            else:
                messagebox.showerror("Login","Invalid Customer Credentials")
        else:
            messagebox.showerror("Login","Please Select User Type") 

    def reset():
        user_combo.current(0)
        acn_entry.delete(0,"end")
        pass_entry.delete(0,"end")
        cap_entry.delete(0,"end")
        user_combo.focus()         

    frm=Frame(root,highlightbackground="black",highlightthickness=2)
    frm.configure(bg="pink")
    frm.place(relx=0,rely=.15,relwidth=1,relheight=.75)

    user_lbl=Label(frm,text="USER",font=("Arial",20,"bold"),bg="pink")
    user_lbl.place(relx=.3,rely=.1) 

    user_combo=Combobox(frm,values=["---select---","Admin","Customer"],font=("Arial",20,"bold"))
    user_combo.place(relx=.4,rely=.1)
    user_combo.current(0)

    acn_lbl=Label(frm,text="ACN",font=("Arial",20,"bold"),bg="pink")
    acn_lbl.place(relx=.3,rely=.2)

    acn_entry=Entry(frm,font=("Arial",20,"bold"),bd=5)
    acn_entry.place(relx=.4,rely=.2)
    acn_entry.focus()

    pass_lbl=Label(frm,text="PASS",font=("Arial",20,"bold"),bg="pink")
    pass_lbl.place(relx=.3,rely=.3)

    pass_entry=Entry(frm,font=("Arial",20,"bold"),bd=5,show="*")
    pass_entry.place(relx=.4,rely=.3)
    
    global gen_cap
    gen_cap=generator.Capcha()
    cap_lbl=Label(frm,text=gen_cap,font=("dirty ego",20,"bold"),width=10)
    cap_lbl.place(relx=.45,rely=.4)

    refresh_btn=Button(frm,text="🔄",font=("dirty ego",20,"bold"),
                       bg="powder blue",command=refresh,bd=5)
    refresh_btn.place(relx=.6,rely=.4)

    cap_entry=Entry(frm,font=("Arial",20,"bold"),bd=5)
    cap_entry.place(relx=.4,rely=.5) 

    login_btn=Button(frm,text="Login",font=("ariel",20,"bold"),
                       bg="powder blue",bd=5,command=login)
    login_btn.place(relx=.43,rely=.6)

    reset_btn=Button(frm,text="Reset",font=("ariel",20,"bold"),
                       bg="powder blue",bd=5,command=reset)
    reset_btn.place(relx=.52,rely=.6)


    forgot_btn=Button(frm,text="Forgot Password",font=("ariel",20,"bold"),
                       bg="powder blue",bd=5,width=15,command=forgot)
    forgot_btn.place(relx=.42,rely=.73)




root=Tk()
root.state("zoomed")
root.configure(bg="powderblue")
title_lbl=Label(root,text="Banking Simulator",font=("Arial",50,"bold","underline"),bg="powderblue")
title_lbl.pack()

img=Image.open("logo.png").resize((200,130))
tkimg=ImageTk.PhotoImage(img,master=root)
img_lbl=Label(root,image=tkimg,bg="powderblue")
img_lbl.place(relx=0,rely=0)



datetime=time.strftime("%d-%b-%y %r")

dt_lbl=Label(root,text=datetime,font=("Arial",20,"bold"),bg="powderblue",fg="blue")
dt_lbl.pack()
update_time()

footer_lbl=Label(root,text="Developed By Sanyam Saini\n📲:9759366464 📩:sanyamsaini622@gmail.com",font=("Arial",20,"bold"),bg="powderblue")
footer_lbl.pack(side="bottom",pady=10)

main_screen()
root.mainloop()
