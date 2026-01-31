username = "boltuman"
password = "boltuman911"
twofactor = True
pin = 26082011

if username == "boltuman":
    if password == "boltuman911":
        if twofactor:
            if pin ==26082011:
                print("Login Successful ")
            else:
                print("Wrong pin ")
        else:
            print("wrong two factors is false but login succesful")
    else:
        print(f"{password} this password is wrong")        
else:
    print(f"this username-->{username} is wrong try to remember")
    