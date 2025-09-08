import json
import os
import hashlib
import secrets
FILENAME="user.json"
if not os.path.exists(FILENAME):
   with open(FILENAME,"w")as f:
      json.dump([],f)

with open("user.json", "w") as f:
    json.dump([], f)

print("user.json reset ho gaya ✅")

def hash_password(password,salt):
   return hashlib.sha256((password+salt).encode()).hexdigest()

def is_valid_password(password):
   specials=set("!@#$%^&*()_-=+[]{};:'\|.,<>/?")
   if len(password)<8:
      return False,"PASSWORD MUST BE ATLEAST 8 CHARACTERS"
   if not any(c.isupper()for c in password):
      return False,"PASSWORD SHOULD CONTAIN ONE UPPERCASE CHARACTER"
   if not any(c.islower()for c in password):
      return False,"PASSWORD SHOULD CONTAIN ATLEAST ONE LOWERCASE CHARACTER"
   if not any(c.isdigit()for c in password):
      return False,"PASSWORD SHOULD CONTAIN ATLEAST ONE DIGIT"
   if not any(c in specials for c in password):
      return False,"PASSWORD SHOULD CONTAIN ATLEAST ONE SPECIAL CHARACTER"
   return True,"OK"

def signup(username,password):
 #data={"username":username,"password":password}
 with open(FILENAME,"r") as f:
    user=json.load(f)

    for u in user:
       if u["username"]==username:
          print("user already exists")
          return 
    #print("signup successful !!")

    ok,msg=is_valid_password(password)
    if not ok:
       print(f"WEAK PASSWORD: {msg}")
       return

    salt=secrets.token_hex(16)
    password_hash=hash_password(password,salt)
    user.append({"username":username,"password":password_hash,"salt":salt,"attempts":0,"blocked":False})

 with open("user.json","w")as f:
    json.dump(user,f)
    print("SIGNUP SUCCESSFUL !!!")

def login(username, password):
    with open(FILENAME, "r") as f:
        users = json.load(f)

    for u in users:
        if u["username"] == username:
            if u.get("blocked", False):
                print("🚫 ACCOUNT BLOCKED")
                return

            salt = u["salt"]
            password_hash = hash_password(password, salt)

            if u["password"] == password_hash:
                print("✅ Login successful")
                u["attempts"] = 0
            else:
                u["attempts"] = u.get("attempts", 0) + 1
                if u["attempts"] >= 3:
                    u["blocked"] = True
                    print("❌ 3 wrong attempts ---> ACCOUNT BLOCKED !!")
                else:
                    print(f"❌ Wrong password. Attempts left: {3 - u['attempts']}")

            # update JSON file after every attempt
            with open(FILENAME, "w") as f:
                json.dump(users, f, indent=4)
            return
def change_password(username,old_password,new_password):
   with open(FILENAME,"r") as f:
      users=json.load(f)

      for u in users:
         print(f"checking user:{u['username']}")

         if u["username"]==username:
            print(f"found user:{u['username']}")

            old_hash=hash_password(old_password,u["salt"])
            if u["password"]!=old_hash:
               print("OLD PASSWORD INCORRECT")
               return

            ok,msg= is_valid_password(new_password)
            if not ok:
               print(f"weak password: {msg}")
               return
            
            new_salt=secrets.token_hex(16)
            new_hash=hash_password(new_password,new_salt)

            u["salt"]=new_salt
            u["password"]=new_hash
            u["attempts"]=0
            u["blocked"]=False

         with open(FILENAME,"w")as f:
            json.dump(users,f)
            print("PASSWORD UPDATED SUCCESSFULLY !!!")
            return
   print("❌ Invalid user")

def load_users():
    if not os.path.exists(FILENAME):
        return []
    with open(FILENAME, "r") as f:
        return json.load(f)


def delete_account(username,password):
   users=load_users()
   for u in users:
      if u["username"]==username:
         if u["password"]==hash_password(password,u["salt"]):
            users.remove(u)
            with open(FILENAME, "w") as f:
                    json.dump(users, f, indent=4)
            print("✅ Account deleted successfully")
            return
         else:
                print("❌ Wrong password, cannot delete account")
                return

      print("❌ User not found")
signup("anshita","Anshita@123")
login("anshita","Anshita@123")


while True:
   print("n\ WELCOME TO THE MENU PLEASE SELECT ONE OPTION  !!!!")
   print("OPTION 1. SIGNUP")
   print("OPTION 2. LOGIN")
   print("OPTION 3. UPDATE PASSWORD")
   print("OPTION 4. DELETE ACCOUNT")
   print("OPTION 5.EXIT")
   choice=input("ENTER YOUR CHOICE : ")

   if choice=="1":
      username=input("username : ").strip()
      password=input("password : ").strip()
      signup(username,password)
   elif choice =="2":
      username=input("username : ").strip()
      password=input("password : ").strip()
      login(username,password)
   elif choice == "3":
        username = input("Username: ").strip()
        old_password = input("Old Password: ").strip()
        new_password = input("New Password: ").strip()
        change_password(username, old_password, new_password)
   elif choice=="4":
        username = input("Username: ").strip()
        password = input("Password: ").strip()
        delete_account(username, password)
   elif choice=="5":
      print("EXIT")
      break
   else:
    print("INVALID USER!!!")