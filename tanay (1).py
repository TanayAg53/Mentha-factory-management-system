import datetime
current_time=datetime.datetime.now()

import mysql.connector
import math as m

import random as r




def OTPgen():

    s='0123456789'

    OTP=""

    l=len(s)

    for i in range(4):

        OTP=OTP+s[m.floor(r.random()*l)]

    return(OTP)


def midmenu():
    print("                                ")
    print("                                ")
    print("                                ")
    print("                                ")
    print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                                      TANAY CHEMICALS                                  █")
    print("█           -=-._.-=-      Naturally extracted, precisely crafted.         -=-._.-=-    █")
    print("█                                                                                       █")
    print("█-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-█")   
    print("█                                                                                       █")                  
    print("█                      ╔════════════════════════════════════════════╗                   █")
    print("█                      ║                                            ║                   █")
    print("█                      ║    1. PROFILE INFORMATION                  ║                   █")
    print("█                      ║    2. PURCHASE                             ║                   █")
    print("█                      ║    3. SELL                                 ║                   █")
    print("█                      ║    4. EXIT                                 ║                   █")
    print("█                      ║                                            ║                   █")
    print("█                      ╚════════════════════════════════════════════╝                   █")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█")
    print("    ")      
    a1=int(input("                        ENTER YOUR CHOICE:- "))
                                                                                         
    





    
    if(a1==1):
        mulmenu()
        
        
    if(a1==2):
        purchoption()
        
        
    if(a1==3):
        selloption()
        
    if(a1==4):
        print("  ")
        print("                      ╔════════════════════════════════════════════╗               ")
        print("                      ║                 THANK YOU                  ║           ")
        print("                      ╚════════════════════════════════════════════╝             ")
        print("   ") 
        
        
    if(a1>4 or a1<1):
        print("  ")
        print("                      ╔════════════════════════════════════════════╗               ")
        print("                      ║              INVALID CHOICE                ║           ")
        print("                      ╚════════════════════════════════════════════╝             ")
        print("   ")              
        midmenu()
        
        
        
        
        
    print("  ") 
    print("  ")
    print("  ")
    print("  ")
    print("                                         THANK YOU                                     ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-")
    print("`-._.-'                                                                         `-._.-'")
    
    print("   ")
    
    
    
    
    
    
    
def up():
    print("                                                                                       ")
    complete=False
    user={"tanay":"1453","agarwal":"2129"}
    
    while not complete:
        print("                                                                                       ")
        print("                                                                                       ")
        print("                                                                                       ")
        username=input("     USERNAME:-  ")
        print("                                                                                      ")
        password=input("     PASSWORD:-  ")
        if username==user and password==password:
            continue
        elif username not in user:
            print(f"+--------------------- This is NOT the VALID USERNAME for {username} !!! -----------------------+")
            continue
        elif password!=user[username]:
            print(f"+------------------------PASSWORD is not valid for {username}!!!-- -------------------------+")
            continue
        
        elif password==user[username]:
            
            complete=True
            
            
            
            otp=OTPgen()
            print("                                                                                      ")
            print("       >>>> ",otp)
            print("                                                                                       ")
            o=input("    ENTER THE CATPCHA :- ")
            
            print("    ")
            print("    ")
            if(otp==o):
                   
                print("                                                                                       ")
                print("                         ╔════════════════════════════════════════════╗  ")
                print(f"+----------------------------------    WELCOME  {username}  -----------------------------------+      ")
                print("                         ╚════════════════════════════════════════════╝")
                print("                                                                                       ")
                print("                                                                                       ")
                print("                         ╔════════════════════════════════════════════╗  ")
                print("+---------------------------------   THANKS FOR LOGGING IN  ---------------------------------+      ")
                print("                         ╚════════════════════════════════════════════╝")
                print("                                                                                       ")
                
                
                
            else:
                print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
                print("█                                                                                       █")
                print("█                                  ***WRONG CAPTCHA***                                  █")
                print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█")
                
                otp=OTPgen()
                print("       >>>>>>>>  ",otp)
                print("                                                                                       ")
                f=input("     ENTER YOUR CAPTCHA AGAIN:-  ")
                print("                                                                                       ")
                print("                                                                                       ")
               
                if f==otp:
                    
                   print("                                                                                       ")
                   print("                         ╔════════════════════════════════════════════╗  ")
                   print(f"+----------------------------------  WELCOME  {username}  -----------------------------------+      ")
                   print("                         ╚════════════════════════════════════════════╝")
                   print("                                                                                       ")
                   print("                                                                                       ")
                   print("                         ╔════════════════════════════════════════════╗  ")
                   print("+---------------------------------   THANKS FOR LOGGING IN  ---------------------------------+      ")
                   print("                         ╚════════════════════════════════════════════╝")
                   print("     ")
                   print("    ")
                                                                                                                          
                else:
                    print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
                    print("█                                                                                       █")
                    print("█                                  ***WRONG CAPTCHA***                                  █")
                    print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█")
                    
                    otp=OTPgen()
                    print("       >>>>>>>>  ",otp)
                    print("                                                                                       ")
                    d=input("█     ENTER YOUR CAPTCHA AGAIN:-  ")
                    print("    ")
                    print("   ")
                    if d==otp:
                        print("                                                                                       ")
                        print("                         ╔════════════════════════════════════════════╗  ")
                        print(f"+----------------------------------  WELCOME  {username}  -----------------------------------+      ")
                        print("                         ╚════════════════════════════════════════════╝")
                        print("                                                                                       ")
                        print("                                                                                       ")
                        print("                         ╔════════════════════════════════════════════╗  ")
                        print("+---------------------------------   THANKS FOR LOGGING IN  ---------------------------------+      ")
                        print("                         ╚════════════════════════════════════════════╝")
                        print("   ")
                        print("    ")
                                                                                                     
                    else:
                        print("                                                                                         ")
                        print("                         ╔════════════════════════════════════════════╗  ")
                        print("+---------------------------**-----NO MORE ATTEMPTS AVAILABLE-----**-----------------------+  ")
                        print("                         ╚════════════════════════════════════════════╝")
                

       
   
def mulmenu():
    print("    ")
    print("    ")
    print("    ")
    print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                                      TANAY CHEMICALS                                  █")
    print("█           -=-._.-=-      Naturally extracted, precisely crafted.         -=-._.-=-    █")
    print("█                                                                                       █")
    print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█") 
    print("    ")
    print("    ")
    print("    ")
    print("    ")
    print("                         ╔════════════════════════════════════════════╗  ")
    print("                                     PROFILE INFORMATION                ")
    print("                         ╚════════════════════════════════════════════╝")
    print("    ")
    print("                                 ╭───────────────────────╮                                ")
    print("                                 │                       │                                ")
    print("                                 │      1.DISPLAY        │                                ")
    print("                                 │                       │                                ")
    print("                                 │      2.ADD            │                                ")
    print("                                 │                       │                                ")
    print("                                 │      3.MODIFY         │                                ")
    print("                                 │                       │                                ")
    print("                                 │      4.DELETE         │                                ")
    print("                                 │                       │                                ")
    print("                                 │      5.RETURN         │                                ")
    print("                                 │                       │                                ")
    print("                                 ╰───────────────────────╯                                ")
    print("                                                                                          ")
    b=int(input("                            ENTER YOUR CHOICE:-   "))
    print("    ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    print("    ")  
    
    if(b==1):
        disinfo()
    if(b==2):
        addinfo()
    if(b==3):
        modinfo()
    if(b==4):
        delinfo()
    if(b==5):
        print("   ")
        print("   ")
        midmenu()
        

        
def disinfo():
        print("                                                       ")
        print("                       ┏╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾┓")
        print("                       ╿                                      ╿")
        print("                       ╿      1.   DISPLAY INDIVIDUAL         ╿")
        print("                       ╿                                      ╿")
        print("                       ╿      2.   DISPLAY ALL                ╿")
        print("                       ╿                                      ╿")
        print("                       ╿      3.   BACK TO MENU               ╿")
        print("                       ╿                                      ╿")
        print("                       ┗╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾┛")
        print("                                                       ")
        c=int(input("ENTER YOUR CHOICE:-  "))
        print("        ")
        if c==1:
            disindi()
            
        if c==2:
            disall()
        if c==3:
            mulmenu()
            

def disindi():
    import mysql.connector
    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
    mycursor=mydb.cursor()        
    
    print("        ")
    print("        ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    print("        ")
    print("        ")
    
    id1=int(input("            ENTER THE ID:-    "))
    t=(id1,)
    mycursor.execute("select * from purchase_details where IDno=%s",t)
    data=mycursor.fetchall()

    for i in data:
        print("        ")
        print("            COMPANY NAME:-    ",i[1])
        print("            ADDRESS:-         ",i[2])
        print("            CITY:-            ",i[3])
        print("            STATE:-           ",i[4])
        print("            PINcode:-         ",i[5])
        print("            CONTACT NO:-      ",i[6])
        print("            EmailID:-         ",i[7])
        print("            GSTno:-           ",i[8])
        print("            ID PROOF:-        ",i[9])
        print("            TYPE OF ID:-      ",i[10])
        print("        ")
        print("        ")
        print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
        input()
    disinfo()   


def disall():
    import mysql.connector

    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
    

    c=mydb.cursor()
    
    c.execute("select * from purchase_details")
    data=c.fetchall()
    
    print("        ")
    print("        ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    print("        ")
    print("        ")
    
    print("{:<10}{:<20}{:<20}{:<20}{:<20}".format("IDno","CompanyName","Address",
                                                                                "Contact_No","GST_No"))
    print()
    for i in data:
        print("{:<10}{:<20}{:<20}{:<20}{:<20}".format(i[0],i[1],i[2],i[6],i[8]))
    print("        ")  
    print("        ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    input()    
    disinfo()
        

   

def addinfo():
        
        
        mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
        mycursor=mydb.cursor()
        mycursor.execute("select * from purchase_details")
        data=mycursor.fetchall()
        a=0
        for i in data:
            a=i[0]
    
        a=a+1
        
        
        
        print("                                                                                       ")
        print("          ENTER THE DETAILS AS GIVEN--                                           ")
        print("                                                                                       ")
        print("                   YOUR IDno. IS:-            ",a)
        print("                                                                                   ")
        b=input("                   Enter the company name:-   ")
        c=input("                   Enter the address:-        ")
        d=input("                   Enter the city:-           ")
        e=input("                   Enter the state:-          ")
        f=input("                   Enter the PINcode:-        ")
        g=input("                   Enter the Contact no. :-   ")
        h=input("                   Enter the EmailID:-        ")
        i=input("                   Enter the GSTno:-          ")
        j=input("                   Enter the Idproof:-        ")
        k=input("                   Enter the ID type:-        ")
        n=[a,b,c,d,e,f,g,h,i,j,k]
        mycursor.execute("insert into purchase_details values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)",n)
        mydb.commit()
        print("   ")
        
        print("  ")
        print("                      ╔════════════════════════════════════════════╗               ")
        print("                      ║                RECORD SAVED                ║           ")
        print("                      ╚════════════════════════════════════════════╝             ")
        print("   ")
        input()
        mydb.close()    
        
      
        mulmenu()
      
        
def modinfo():
        import mysql.connector
        mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
        mycursor=mydb.cursor()
    
    
        id1=int(input("                   ENTER THE ID:- "))
        t=(id1,)
        mycursor.execute("select * from purchase_details where IDno=%s",t)
        data=mycursor.fetchall()
        
        mycursor.execute("select IDno from purchase_details")
        data=mycursor.fetchall()
        ans=0
        for i in data:
            if(i[0]==id1):
                ans=1
                break
            else:
                ans=0
        if(ans==1):   
                
                s=(id1,)
                mycursor.execute("select * from purchase_details where IDno=%s",s)
                data=mycursor.fetchall()
    
                for i in data:
                    print("                   COMPANY NAME:-    ",i[1])
                    print("                   ADDRESS:-         ",i[2])
                    print("                   CITY:-            ",i[3])
                    print("                   STATE:-           ",i[4])
                    print("                   PINcode:-         ",i[5])
                    print("                   CONTACT NO:-      ",i[6])
                    print("                   EmailID:-         ",i[7])
                    print("                   GSTno:-           ",i[8])
                    print("                   ID PROOF:-        ",i[9])
                    print("                   TYPE OF ID:-      ",i[10])
                    
                    b=input("DO YOU WANT TO CHANGE THE PROFILE INFORMATION:-(y/n)  ")
                if(b=='y') or b=='Y':
                    print()
                    v=input("                 Enter the company name:-   ")
                    c=input("                 Enter the address:-        ")
                    d=input("                 Enter the city:-           ")
                    e=input("                 Enter the state:-          ")
                    f=input("                 Enter the PINcode:-        ")
                    g=input("                 Enter the Contact no. :-   ")
                    h=input("                 Enter the EmailID:-        ")
                    i=input("                 Enter the GSTno:-          ")
                    j=input("                 Enter the Idproof:-        ")
                    k=input("                 Enter the ID type:-        ")
                    n=[v,c,d,e,f,g,h,i,j,k,id1]
                    dt=("update purchase_details set CompanyName=%s,Address=%s,City=%s,State=%s,PINcode=%s,Contact_No=%s,EmailID=%s,GST_No=%s,ID_Proof=%s,Type_Of_ID=%s where IDno=%s")
                    mycursor.execute(dt,n)
                    mydb.commit()
                    print("   ")
                    print("  ")
                    print("                      ╔════════════════════════════════════════════╗               ")
                    print("                      ║               RECORD CHANGED               ║           ")
                    print("                      ╚════════════════════════════════════════════╝             ")
                    print("   ")
                    input()
                    mydb.close()
                    
                    mulmenu()
        else:
            print("          ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
            input()
            mulmenu()
        
        
        
def delinfo():
        
        import mysql.connector
        mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
        mycursor=mydb.cursor()
    
    
        id1=int(input("                   ENTER THE ID:- "))
        t=(id1,)
        mycursor.execute("select * from purchase_details where IDno=%s",t)
        data=mycursor.fetchall()
        
        mycursor.execute("select IDno from purchase_details")
        data=mycursor.fetchall()
        ans=0
        for i in data:
            if(i[0]==id1):
                ans=1
                break
            else:
                ans=0
        if(ans==1):   
                
                s=(id1,)
                mycursor.execute("select * from purchase_details where IDno=%s",s)
                data=mycursor.fetchall()
        
                for i in data:
                    print("     ")
                    print("                  COMPANY NAME:-         ",i[1])
                    print("                  ADDRESS:-              ",i[2])
                    print("                  CITY:-                 ",i[3])
                    print("                  STATE:-                ",i[4])
                    print("                  PINcode:-              ",i[5])
                    print("                  CONTACT NO:-           ",i[6])
                    print("                  EmailID:-              ",i[7])
                    print("                  GSTno:-                ",i[8])
                    print("                  ID PROOF:-             ",i[9])
                    print("                  TYPE OF ID:-           ",i[10])
                    
                    print("    ")
                    b=input("DO YOU WANT TO DELETE THIS PROFILE INFORMATION(y/n)  :--- ")
            
                if(b=='y' or b=='Y'):
                    sql=("delete from purchase_details where IDno=%s")
                    mycursor.execute(sql,t)
                    mydb.commit()
                    print("   ")
                    print("  ")
                    print("                      ╔════════════════════════════════════════════╗               ")
                    print("                      ║               RECORD DELETED               ║           ")
                    print("                      ╚════════════════════════════════════════════╝             ")
                    print("   ") 
                    print("   ")
                    input()
                    mydb.close()
                    
                    mulmenu()
                if(b=='n' or b=='N'):
                    delinfo()
        else:
           print("          ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
           input()
           mulmenu()

        
def purchoption():
    print("    ")
    print("    ")
    print("    ")
    print("    ")
    print("    ")
    print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                                      TANAY CHEMICALS                                  █")
    print("█           -=-._.-=-      Naturally extracted, precisely crafted.         -=-._.-=-    █")
    print("█                                                                                       █")
    print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█") 
    print("    ")
    print("    ")
    
    print("                        ┏╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾┓ ")
    print("                        ╿                                      ╿ ")
    print("                        ╿       1. MENTHA OIL                  ╿ ")
    print("                        ╿                                      ╿ ")
    print("                        ╿       2. MENTHA CRYSTALS             ╿ ")
    print("                        ╿                                      ╿ ")
    print("                        ╿       3. BACK                        ╿ ")
    print("                        ╿                                      ╿ ")
    print("                        ┗╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾┛ ")
    
    print("  ")
    c=int(input("         ENTER THE PRODUCT YOU WANT TO PURCHASE:-   "))
    print("  ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    
    if(c==1):
        menoil()
        
    if(c==2):
        mencrys()

    if(c==3):
        print("   ")
        print("   ")
        midmenu()




def menoil():
        print("  ")
        print("  ")
        print("                     ┌───────────────────────────────────────────────┐     ")
        print("                     │                                               │     ")
        print("                     │                   OIL FORMS                   │     ")
        print("                     │                                               │     ")
        print("                     │                                               │     ")
        print("                     │   1.  MENTHA ARVENSIS [CORNMINT/WILD MINT]    │     ")
        print("                     │                                               │     ")
        print("                     │   2.    MENTHA PIPERITA   (PEPPERMINT)        │     ")
        print("                     │                                               │     ")
        print("                     │   3.                EXIT                      │     ")
        print("                     │                                               │     ")
        print("                     │                                               │     ")
        print("                     └───────────────────────────────────────────────┘     ")
        print(" ")
        d=int(input("       ENTER THE TYPE OF OIL YOU WANT TO PURCHASE:-  "))
        print("  ")
        print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
        
        if(d==1):
            h="101"
            menarven(h)
            
            
            
        if(d==2):
            h="102"
            menpip(h)
            
            
            
        if(d==3):
            purchoption()





def menarven(h):

   import mysql.connector
    

   mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
   mycursor=mydb.cursor() 
   print("  ")
   print("  ")
    
   h=101
   n="101" 
    
   t=(h,)
   mycursor.execute("select * from purchase_order where Itemno=%s",t)
   data=mycursor.fetchall()

   iq=0
   up=4200

   for i in data:
       iq=iq+i[4]
       

   print("            MENTHA ARVENSIS STOCK DETAILS:-   ")
   print("   ")
   print("   ")
   print("                     ITEM CODE:-               ",n)
   print("                     NET QUANTITY:-            ",iq,"Kg")
   print("                     UNIT PRICE (per Kg) :-     ₹",up)    
   print("  ")
   print("  ")
   q=input("              DO YOU WANT TO CONTINUE (Y/N):- ") 


   if q=="y":
       print("  ")
       print("  ")
       id2=int(input("                   ENTER THE DEALER ID :- "))
       print("  ")
       
       
       mycursor.execute("select IDno from purchase_details")
       data=mycursor.fetchall()
       ans=0
       for i in data:
           if(i[0]==id2):
               ans=1
               break
           else:
               ans=0
       if(ans==1):        
       
               s=(id2,)
               mycursor.execute("select * from purchase_details where IDno=%s",s)
               data=mycursor.fetchall()
            
               
            
               for i in data:
                   print("                   COMPANY NAME:-    ",i[1])
                   print("                   ADDRESS:-         ",i[2])
                   print("                   CITY:-            ",i[3])
                   print("                   CONTACT NO:-      ",i[6])
                   print("                   GSTno:-           ",i[8])
                   print("  ")
                   print("  ")
                   
               u=input("             DO YOU WANT TO PURCHASE OIL FROM THE SELECTED DEALER (y/n):- ")  
               print("  ")
               print("  ")
               
               
               
               if u=="y"or u=="Y" or u=="yes" or u=="YES":
                   print(" ")         
                    
                    
                    
                   mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
                   mycursor=mydb.cursor()
                   mycursor.execute("select * from purchase_order")
                   data=mycursor.fetchall()
                   a=0
                   for i in data:
                       a=i[0]
                       
                   a=a+1
                   
                   
                
                
                   print("                                                                               ")
                   print("          ENTER THE DETAILS AS GIVEN--                                         ")
                   print("                                                                               ")
                   print("                   YOUR Purchase Order NO. IS:-    ",a)
                   print("                                                                               ")
                   b=current_time.day
                   b1=current_time.month
                   b2=current_time.year
        
        
                   d=str(b)+str("-")+str(b1)+str("-")+str(b2)
                    
                   print("                   DATE:-  ",d)
                   print("  ")
                   e=input("                   Enter the Qunatity (in kg):-     ")
                   print("  ")
                   k=up*int(e)
                   print("                   SUBTOTAL IS:-      ₹",k)
                   
                   q=(k*18)/100
                   print("                    GST (18%) :- ₹",q)
        
                   s=k+q
                   di=int(input("                   DISCOUNT (in %) :- "))
                   dis=(s*di)/100
                   print("                   DISCOUNTED PRICE:-     ₹",dis)
                   g=s-dis
                   print("                   GRAND TOTAL IS:-       ₹",g)
                   
                   
                   amount = int(g)
                   print("                                          [ ",number_to_words(amount), "Rupees Only ]")
                   
                   
                   
                   input()
                
                   n=[a,d,id2,n,e,up,k,dis,g]
                   mycursor.execute("insert into purchase_order values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",n)
                   mydb.commit()
                   print("   ")
                   print("   ")
                
                   print("  ")
                   print("                      ╔════════════════════════════════════════════╗               ")
                   print("                      ║                RECORD SAVED                ║           ")
                   print("                      ╚════════════════════════════════════════════╝             ")
                   print("   ") 
                   input()
                   mydb.close()    
                
                   menoil()     
        
        
               if u=="n" or u=="N" or u=="no" or u=="NO":
                   menarven(h)
          
       else:
          print("       ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
          input()
          menarven(h)        
               
               
   if q=="n":
      menoil()
    
 



  
 
    
def menpip(h):
         
    import mysql.connector
     

    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
    mycursor=mydb.cursor() 
    print("  ")
    print("  ")
     
    h=102
    n="102" 
     
    t=(h,)
    mycursor.execute("select * from purchase_order where Itemno=%s",t)
    data=mycursor.fetchall()

    iq=0
    up=2000

    for i in data:
        iq=iq+i[4]
        

    print("            MENTHA PIPERITA STOCK DETAILS:-   ")
    print("   ")
    print("   ")
    print("                     ITEM CODE:-               ",n)
    print("                     NET QUANTITY:-            ",iq,"Kg")
    print("                     UNIT PRICE (per Kg) :-     ₹",up)    
    print("  ")
    print("  ")
    q=input("              DO YOU WANT TO CONTINUE (Y/N):- ") 


    if q=="y":
      
        print("  ")
        print("  ")
        id2=int(input("                   ENTER THE DEALER ID :- "))
        print("  ")
        
        mycursor.execute("select IDno from purchase_details")
        data=mycursor.fetchall()
        ans=0
        for i in data:
            if(i[0]==id2):
                ans=1
                break
            else:
                ans=0
        if(ans==1):   
            
            
            s=(id2,)
            mycursor.execute("select * from purchase_details where IDno=%s",s)
            data=mycursor.fetchall()
         
            
         
            for i in data:
                print("                   COMPANY NAME:-    ",i[1])
                print("                   ADDRESS:-         ",i[2])
                print("                   CITY:-            ",i[3])
                print("                   CONTACT NO:-      ",i[6])
                print("                   GSTno:-           ",i[8])
                print("  ")
                print("  ")
                
            u=input("             DO YOU WANT TO PURCHASE OIL FROM THE SELECTED DEALER (y/n):- ")  
            print("  ")
            print("  ")
            
            
            
            if u=="y"or u=="Y" or u=="yes" or u=="YES":
                print(" ")         
                 
                 
                 
                mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
                mycursor=mydb.cursor()
                mycursor.execute("select * from purchase_order")
                data=mycursor.fetchall()
                a=0
                for i in data:
                    a=i[0]
                    
                a=a+1
                
                print("                                                                               ")
                print("          ENTER THE DETAILS AS GIVEN--                                         ")
                print("                                                                               ")
                print("                   YOUR Purchase Order NO. IS:-    ",a)
                print("                                                                               ")
                
                b=current_time.day
                b1=current_time.month
                b2=current_time.year
    
    
                d=str(b)+str("-")+str(b1)+str("-")+str(b2)
                 
                print("                   DATE:-  ",d)
                print("  ")
                e=input("                   Enter the Qunatity:-          ")
                print("  ")
                
                k=up*int(e)
                print("                   SUBTOTAL IS:-      ₹",k)
                
                
                
                
                q=(k*18)/100
                print("                   GST (18%) :- ₹",q)
    
                s=k+q
                di=int(input("                   DISCOUNT (in %) :- "))
                dis=(s*di)/100
                print("                   DISCOUNTED PRICE:-     ₹",dis)
                g=s-dis
                print("                   GRAND TOTAL IS:-       ₹",g)
                
                
                amount = int(g)
                print("                                          [ ",number_to_words(amount), "Rupees Only ]")
                
                
                
                input()
             
                n=[a,d,id2,n,e,up,k,dis,g]
                mycursor.execute("insert into purchase_order values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",n)
                mydb.commit()
                print("   ")
                print("   ")
             
                print("  ")
                print("                      ╔════════════════════════════════════════════╗               ")
                print("                      ║                RECORD SAVED                ║           ")
                print("                      ╚════════════════════════════════════════════╝             ")
                print("   ") 
                input()
                mydb.close()    
                
                menoil()
    
            if u=="n" or u=="N" or u=="no" or u=="NO":
               menpip(h)
            
        else:
          print("         ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
          input()
          menpip(h)       
          
          
    if q=="n":
        menoil()
    
  
    
  
    
def mencrys():
    print("  ")
    print("  ")
    print("                     ┌───────────────────────────────────────────────┐     ")
    print("                     │                                               │     ")
    print("                     │                 CRYSTAL FORMS                 │     ")
    print("                     │                                               │     ")
    print("                     │                                               │     ")
    print("                     │   1.      BOLD CRYSTALS(LARGE CRYSTALS        │     ")
    print("                     │                                               │     ")
    print("                     │   2.       MEDIUM MENTHOL CRYSTALS            │     ")
    print("                     │                                               │     ")
    print("                     │   3.   SMALL FINE CRYSTALS(MENTHOL POWDER)    │     ")
    print("                     │                                               │     ")
    print("                     │   4.             EXIT                         │     ")
    print("                     │                                               │     ")
    print("                     └───────────────────────────────────────────────┘     ")
    print(" ")
    d=int(input("       ENTER THE TYPE OF CRYSTAL YOU WANT TO PURCHASE:-  "))
    print("  ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    
    if(d==1):
        h="201"
        mencbold(h)
        
        
        
    if(d==2):
        h="202"
        mencmed(h)
        
    if(d==3):
        h="203"
        mencsmall(h)
        
    if(d==4):
        purchoption()

       
    
    
    
    
    
    
def mencbold(h):
    import mysql.connector
     

    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
    mycursor=mydb.cursor() 
    print("  ")
    print("  ")
     
    h=201
    n="201" 
     
    t=(h,)
    mycursor.execute("select * from purchase_order where Itemno=%s",t)
    data=mycursor.fetchall()

    iq=0
    up=5000

    for i in data:
        iq=iq+i[4]
        

    print("            BOLD CRYSTALS STOCK DETAILS:-   ")
    print("   ")
    print("   ")
    print("                     ITEM CODE:-               ",n)
    print("                     NET QUANTITY:-            ",iq,"Kg")
    print("                     UNIT PRICE (per Kg) :-     ₹",up)    
    print("  ")
    print("  ")
    q=input("              DO YOU WANT TO CONTINUE (Y/N):- ") 


    if q=="y":
      
        print("  ")
        print("  ")
        id2=int(input("                   ENTER THE DEALER ID :- "))
        print("  ")
        
        mycursor.execute("select IDno from purchase_details")
        data=mycursor.fetchall()
        ans=0
        for i in data:
            if(i[0]==id2):
                ans=1
                break
            else:
                ans=0
        if(ans==1):   
            
                s=(id2,)
                mycursor.execute("select * from purchase_details where IDno=%s",s)
                data=mycursor.fetchall()
             
                
             
                for i in data:
                    print("                   COMPANY NAME:-    ",i[1])
                    print("                   ADDRESS:-         ",i[2])
                    print("                   CITY:-            ",i[3])
                    print("                   CONTACT NO:-      ",i[6])
                    print("                   GSTno:-           ",i[8])
                    print("  ")
                    print("  ")
                    
                u=input("             DO YOU WANT TO PURCHASE CRYSTALS FROM THE SELECTED DEALER (y/n):- ")  
                print("  ")
                print("  ")
                
                
                
                if u=="y"or u=="Y" or u=="yes" or u=="YES":
                    print(" ")         
                     
                     
                     
                    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
                    mycursor=mydb.cursor()
                    mycursor.execute("select * from purchase_order")
                    data=mycursor.fetchall()
                    a=0
                    for i in data:
                        a=i[0]
                        
                    a=a+1
                    
                    
                 
                 
                    print("                                                                               ")
                    print("          ENTER THE DETAILS AS GIVEN--                                         ")
                    print("                                                                               ")
                    print("                   YOUR Purchase Order NO. IS:-    ",a)
                    print("                                                                               ")
                    b=current_time.day
                    b1=current_time.month
                    b2=current_time.year
        
        
                    d=str(b)+str("-")+str(b1)+str("-")+str(b2)
                     
                    print("                   DATE:-  ",d)
                    print("  ")
                    e=input("                   Enter the Qunatity (in kg):-     ")
                    print("  ")
                    
                    k=up*int(e)
                    print("                   SUBTOTAL IS:-      ₹",k)
                    
                    
                    
                    
                    q=(k*18)/100
                    print("                   GST (18%) :- ₹",q)
        
                    s=k+q
                    di=int(input("                   DISCOUNT (in %) :- "))
                    dis=(s*di)/100
                    print("                   DISCOUNTED PRICE:-     ₹",dis)
                    g=s-dis
                    print("                   GRAND TOTAL IS:-       ₹",g)
                    
                    
                    amount = int(g)
                    print("                                          [ ",number_to_words(amount), "Rupees Only ]")
                    
                    
                    
                 
                    n=[a,d,id2,n,e,up,k,dis,g]
                    mycursor.execute("insert into purchase_order values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",n)
                    mydb.commit()
                    print("   ")
                    print("   ")
                 
                    print("  ")
                    print("                      ╔════════════════════════════════════════════╗               ")
                    print("                      ║                RECORD SAVED                ║           ")
                    print("                      ╚════════════════════════════════════════════╝             ")
                    print("   ") 
                    input()
                    mydb.close()    
                 
                    mencrys()     
             
                if u=="n" or u=="N" or u=="no" or u=="NO":
                  mencbold(h)
            
        else:
                print("            ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
                mencbold(h) 
                input()
         

    if q=="n":
       mencrys()

  


  

def mencmed(h):
    
    import mysql.connector
     

    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
    mycursor=mydb.cursor() 
    print("  ")
    print("  ")
     
    h=202
    n="202" 
     
    t=(h,)
    mycursor.execute("select * from purchase_order where Itemno=%s",t)
    data=mycursor.fetchall()

    iq=0
    up=5200

    for i in data:
        iq=iq+i[4]
        

    print("            MEDIUM CRYSTALS STOCK DETAILS:-   ")
    print("   ")
    print("   ")
    print("                     ITEM CODE:-               ",n)
    print("                     NET QUANTITY:-            ",iq,"Kg")
    print("                     UNIT PRICE (per Kg) :-     ₹",up)    
    print("  ")
    print("  ")
    q=input("              DO YOU WANT TO CONTINUE (Y/N):- ") 


    if q=="y":
      
        print("  ")
        print("  ")
        id2=int(input("                   ENTER THE DEALER ID :- "))
        print("  ")
        
        mycursor.execute("select IDno from purchase_details")
        data=mycursor.fetchall()
        ans=0
        for i in data:
            if(i[0]==id2):
                ans=1
                break
            else:
                ans=0
        if(ans==1):   
                
                
                s=(id2,)
                mycursor.execute("select * from purchase_details where IDno=%s",s)
                data=mycursor.fetchall()
             
                
             
                for i in data:
                    print("                   COMPANY NAME:-    ",i[1])
                    print("                   ADDRESS:-         ",i[2])
                    print("                   CITY:-            ",i[3])
                    print("                   CONTACT NO:-      ",i[6])
                    print("                   GSTno:-           ",i[8])
                    print("  ")
                    print("  ")
                    
                u=input("             DO YOU WANT TO PURCHASE CRYSTALS FROM THE SELECTED DEALER (y/n):- ")  
                print("  ")
                print("  ")
                
                
                
                if u=="y"or u=="Y" or u=="yes" or u=="YES":
                    print(" ")         
                     
                     
                     
                    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
                    mycursor=mydb.cursor()
                    mycursor.execute("select * from purchase_order")
                    data=mycursor.fetchall()
                    a=0
                    for i in data:
                        a=i[0]
                        
                    a=a+1
                    
                 
                    print("                                                                               ")
                    print("          ENTER THE DETAILS AS GIVEN--                                         ")
                    print("                                                                               ")
                    print("                   YOUR Purchase Order NO. IS:-    ",a)
                    print("                                                                               ")
                    b=current_time.day
                    b1=current_time.month
                    b2=current_time.year
        
        
                    d=str(b)+str("-")+str(b1)+str("-")+str(b2)
                     
                    print("                   DATE:-  ",d)
                    print("  ")
                    e=input("                   Enter the Qunatity (in kg):-     ")
                    print("  ")
                    
                    k=up*int(e)
                    print("                   SUBTOTAL IS:-      ₹",k)
                    
                    
                    
                    
                    q=(k*18)/100
                    print("                   GST (18%) :- ₹",q)
        
                    s=k+q
                    di=int(input("                   DISCOUNT (in %) :- "))
                    dis=(s*di)/100
                    print("                   DISCOUNTED PRICE:-     ₹",dis)
                    g=s-dis
                    print("                   GRAND TOTAL IS:-       ₹",g)
                    
                    
                    amount = int(g)
                    print("                                          [ ",number_to_words(amount), "Rupees Only ]")
                    
                    
                    
                 
                    n=[a,d,id2,n,e,up,k,dis,g]
                    mycursor.execute("insert into purchase_order values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",n)
                    mydb.commit()
                    print("   ")
                    print("   ")
                 
                    print("  ")
                    print("                      ╔════════════════════════════════════════════╗               ")
                    print("                      ║                RECORD SAVED                ║           ")
                    print("                      ╚════════════════════════════════════════════╝             ")
                    print("   ") 
                    input()
                    mydb.close()    
                 
                    mencrys()     
         
                if u=="n" or u=="N" or u=="no" or u=="NO":
                  mencmed(h)
          
        else:
                print("          ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
                input()
                mencmed(h)    
                    
         

    if q=="n":
       mencrys()





        
    
def mencsmall(h):
    import mysql.connector
     

    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
    mycursor=mydb.cursor() 
    print("  ")
    print("  ")
     
    h=203
    n="203" 
     
    t=(h,)
    mycursor.execute("select * from purchase_order where Itemno=%s",t)
    data=mycursor.fetchall()

    iq=0
    up=5500

    for i in data:
        iq=iq+i[4]
        

    print("            SMALL FINE CRYSTALS STOCK DETAILS:-   ")
    print("   ")
    print("   ")
    print("                     ITEM CODE:-               ",n)
    print("                     NET QUANTITY:-            ",iq,"Kg")
    print("                     UNIT PRICE (per Kg) :-     ₹",up)    
    print("  ")
    print("  ")
    q=input("              DO YOU WANT TO CONTINUE (Y/N):- ") 


    if q=="y":
      
        print("  ")
        print("  ")
        id2=int(input("                   ENTER THE DEALER ID :- "))
        print("  ")
        
        mycursor.execute("select IDno from purchase_details")
        data=mycursor.fetchall()
        ans=0
        for i in data:
            if(i[0]==id2):
                ans=1
                break
            else:
                ans=0
        if(ans==1):   
                
                s=(id2,)
                mycursor.execute("select * from purchase_details where IDno=%s",s)
                data=mycursor.fetchall()
             
                
             
                for i in data:
                    print("                   COMPANY NAME:-    ",i[1])
                    print("                   ADDRESS:-         ",i[2])
                    print("                   CITY:-            ",i[3])
                    print("                   CONTACT NO:-      ",i[6])
                    print("                   GSTno:-           ",i[8])
                    print("  ")
                    print("  ")
                    
                u=input("             DO YOU WANT TO PURCHASE CRYSTALS FROM THE SELECTED DEALER (y/n):- ")  
                print("  ")
                print("  ")
                
                
                
                if u=="y"or u=="Y" or u=="yes" or u=="YES":
                    print(" ")         
                     
                     
                     
                    mydb=mysql.connector.connect(host="localhost",user="root",passwd="kasiga",database="tan")
                    mycursor=mydb.cursor()
                    mycursor.execute("select * from purchase_order")
                    data=mycursor.fetchall()
                    a=0
                    for i in data:
                        a=i[0]
                        
                    a=a+1
                    
                    
                 
                 
                    print("                                                                               ")
                    print("          ENTER THE DETAILS AS GIVEN--                                         ")
                    print("                                                                               ")
                    print("                   YOUR Purchase Order NO. IS:-    ",a)
                    print("                                                                               ")
                    b=current_time.day
                    b1=current_time.month
                    b2=current_time.year
        
        
                    d=str(b)+str("-")+str(b1)+str("-")+str(b2)
                     
                    print("                   DATE:-  ",d)
                    print("  ")
                    e=input("                   Enter the Qunatity (in kg):-     ")
                    print("  ")
                    
                    k=up*int(e)
                    print("                   SUBTOTAL IS:-      ₹",k)
                    
                    
                    
                    
                    q=(k*18)/100
                    print("                   GST (18%) :- ₹",q)
        
                    s=k+q
                    di=int(input("                   DISCOUNT (in %) :- "))
                    dis=(s*di)/100
                    print("                   DISCOUNTED PRICE:-     ₹",dis)
                    g=s-dis
                    print("                   GRAND TOTAL IS:-       ₹",g)
                    
                    
                    amount = int(g)
                    print("                                          [ ",number_to_words(amount), "Rupees Only ]")
                    
                    
                    
                    
                    input()
                 
                    n=[a,d,id2,n,e,up,k,dis,g]
                    mycursor.execute("insert into purchase_order values(%s,%s,%s,%s,%s,%s,%s,%s,%s)",n)
                    mydb.commit()
                    print("   ")
                    print("   ")
                 
                    print("  ")
                    print("                      ╔════════════════════════════════════════════╗               ")
                    print("                      ║                RECORD SAVED                ║           ")
                    print("                      ╚════════════════════════════════════════════╝             ")
                    print("   ") 
                    input()
                    mydb.close()    
                 
                    mencrys()     

                if u=="n" or u=="N" or u=="no" or u=="NO":
                  mencsmall(h)
            
        else:
                print("            ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉  DEALER ID DOES'NT MATCH ┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉┉")
                input()
                mencsmall(h)   
         
      
    if q=="n":
       mencrys()
    



def number_to_words(n):
    ones = ["", "One", "Two", "Three", "Four", "Five", "Six", "Seven", "Eight", "Nine"]
    teens = ["Ten", "Eleven", "Twelve", "Thirteen", "Fourteen", "Fifteen",
             "Sixteen", "Seventeen", "Eighteen", "Nineteen"]
    tens = ["", "", "Twenty", "Thirty", "Forty", "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"]
    thousands = ["", "Thousand", "Lakh", "Crore"]

    def two_digits(num):
        if num < 10:
            return ones[num]
        elif num < 20:
            return teens[num-10]
        else:
            return tens[num//10] + (" " + ones[num%10] if num%10 != 0 else "")

    def three_digits(num):
        if num == 0:
            return ""
        elif num < 100:
            return two_digits(num)
        else:
            return ones[num//100] + " Hundred" + (" " + two_digits(num%100) if num%100 != 0 else "")

    # Break into Indian number system parts: crore, lakh, thousand, hundred
    parts = []
    crore = n // 10000000
    if crore > 0:
        parts.append(three_digits(crore) + " Crore")
        n %= 10000000

    lakh = n // 100000
    if lakh > 0:
        parts.append(three_digits(lakh) + " Lakh")
        n %= 100000

    thousand = n // 1000
    if thousand > 0:
        parts.append(three_digits(thousand) + " Thousand")
        n %= 1000

    if n > 0:
        parts.append(three_digits(n))

    return " ".join(parts).strip()











def selloption():
    print("    ")
    print("    ")
    print("    ")
    print("    ")
    print("    ")
    print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                                      TANAY CHEMICALS                                  █")
    print("█           -=-._.-=-      Naturally extracted, precisely crafted.         -=-._.-=-    █")
    print("█                                                                                       █")
    print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█") 
    print("    ")
    print("    ")
    
    print("                        ┏╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾┓ ")
    print("                        ╿                                      ╿ ")
    print("                        ╿       1. MENTHA CRYSTALS             ╿ ")
    print("                        ╿                                      ╿ ")
    print("                        ╿       2. MENTHA OIL                  ╿ ")
    print("                        ╿                                      ╿ ")
    print("                        ╿       3. BACK                        ╿ ")
    print("                        ╿                                      ╿ ")
    print("                        ┗╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾╾┛ ")
    
    print("  ")
    c=int(input("         ENTER THE PRODUCT YOU WANT TO PURCHASE:-   "))
    print("  ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    
    
    if c==1:
        menscrys()
        
    if c==2:
        mensoil()
        
    if c==3:
        midmenu()



def menscrys():
    print("  ")
    print("  ")
    print("                     ┌───────────────────────────────────────────────┐     ")
    print("                     │                                               │     ")
    print("                     │                 CRYSTAL FORMS                 │     ")
    print("                     │                                               │     ")
    print("                     │                                               │     ")
    print("                     │   1.      BOLD CRYSTALS(LARGE CRYSTALS)       │     ")
    print("                     │                                               │     ")
    print("                     │   2.       MEDIUM MENTHOL CRYSTALS            │     ")
    print("                     │                                               │     ")
    print("                     │   3.   SMALL FINE CRYSTALS(MENTHOL POWDER)    │     ")
    print("                     │                                               │     ")
    print("                     │   4.             EXIT                         │     ")
    print("                     │                                               │     ")
    print("                     └───────────────────────────────────────────────┘     ")
    print(" ")
    d=int(input("       ENTER THE TYPE OF CRYSTAL YOU WANT TO PURCHASE:-  "))
    print("  ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    

    if(d==1):
        h="201"
        mencsbold(h)
        
        
        
    if(d==2):
        h="202"
        mencsmed(h)
        
    if(d==3):
        h="203"
        mencssmall(h)
        
    if(d==4):
        selloption()




def mencsbold():
    print("  ")


def mencsmed():
    print("  ")



def mencssmall():
    print("  ")







def mensoil():
    print("  ")
    print("  ")
    print("                     ┌───────────────────────────────────────────────┐     ")
    print("                     │                                               │     ")
    print("                     │                   OIL FORMS                   │     ")
    print("                     │                                               │     ")
    print("                     │                                               │     ")
    print("                     │   1.  MENTHA ARVENSIS [CORNMINT/WILD MINT]    │     ")
    print("                     │                                               │     ")
    print("                     │   2.    MENTHA PIPERITA   (PEPPERMINT)        │     ")
    print("                     │                                               │     ")
    print("                     │   3.                EXIT                      │     ")
    print("                     │                                               │     ")
    print("                     │                                               │     ")
    print("                     └───────────────────────────────────────────────┘     ")
    print(" ")
    d=int(input("       ENTER THE TYPE OF OIL YOU WANT TO PURCHASE:-  "))
    print("  ")
    print("-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-._")
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    
    


    
def main():
    

    print(".-=~=-.                                                                           .-=~=-.")
    print("█▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀▀█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                                      TANAY CHEMICALS                                  █")
    print("█         -=-._.-=-         Refreshing Nature, Refined By Science          -=-._.-=-    █")
    print("█                                                                                       █")
    print("█-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█",current_time.day,"-",current_time.month,"-",current_time.year,"                                                           ",current_time.hour,":",current_time.minute,":",current_time.second,           "█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█                         Tanay Crystals Ltd. (est.1988, Moradabad)                     █") 
    print("█                   extracts Mentha arvensis oil via steam distillation,                █")                                 
    print("█                    freezes it to around –10°C to crystallize menthol,                 █") 
    print("█                             then filters and dries ≥99%                               █") 
    print("█                pure menthol crystals for use in pharmaceuticals, cosmetics,           █")                                                 
    print("█             confectionery, and aromatherapy—all locally sourced and processed.        █")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-█")
    print("█-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.-=-._.--=-._.-=-._.--=-._.-=-█")
    print("█                                                                                       █")
    print("█                                                                                       █")
    print("█▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄▄█")
    print("    ")
    up()                                                           
    midmenu()
    
    
 
    
main()
   


    







