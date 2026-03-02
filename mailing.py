import gmail
email=""   #write your email and Apppassword here to send mails from that account
pwd=""

def openacn_mail(to,text):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=to,subject="Account opened in ABC bank",text=text)
    con.send(msg)

def forgot_mail(to,text):
    con=gmail.GMail(email,pwd)
    msg=gmail.Message(to=to,subject="OTP To Recover Password",text=text)
    con.send(msg)
