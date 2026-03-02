import random

def Capcha():
    nums=list(range(10))
    letters=list('abcdefghijklmnopqrstuvwxyz')
    cap=random.choices(nums+nums+nums+letters,k=4)
    s=""
    for i in cap:
        s+=str(i)
        s+=" "
    return s 

def password():
    nums=list(range(10))
    letters=list('abcdefghijklmnopqrstuvwxyz')
    pwd=random.choices(nums+nums+nums+letters,k=5)
    s=""
    for i in pwd:
        s+=str(i)
    return s


def forgot_otp():
    nums=list(range(10))
    otp=random.choices(nums+nums+nums,k=4)
    s=""
    for i in otp:
        s+=str(i)
    return s

