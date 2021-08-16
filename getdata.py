from mysql.connector import cursor
import pandas as pd
def d(cxn):
    query="SELECT * FROM users"
    print(query)
    cxn.execute("SELECT * FROM users")
    myresult = cxn.fetchall()
    return myresult
    
def showdata(cxn):
    query="SELECT * FROM myimages"
    print(query)
    cxn.execute("SELECT * FROM myimages")
    myresult = cxn.fetchall()
    return myresult

def checkuser(email,cxn):
    query='SELECT email FROM users'
    print(query)
    #e=(email)
    #data=pd.read_sql(query,cxn)
    cxn.execute(query)
    myresult = cxn.fetchall()
    print("fetched")
    print(type(myresult))
    print(myresult)
    b=0
    if myresult:
        for e in myresult:
            if email in e:
                print(type(e))
                print(e)
                b=1

            else:
                b=0
                print("different id")

        if b==0:
            return 0
        else:
            return 1
    else:
        return 0
    #found = df[df['email'].str.contains(email)]
    #return found
def signupquery(fname,lname,password,email,username,cxn):
    add="INSERT INTO users (username,firstname,lastname,password,email) VALUES (%s, %s, %s, %s,%s)"
    data=(username,fname,lname,password,email)
    cxn.execute(add,data)

def addimgdata(username,name,loc,des,other,date,img,cxn):
    add="INSERT INTO myimages (username,name,location,description,otherdetail,date,img) VALUES (%s, %s, %s, %s,%s,%s,%s)"
    data=(username,name,loc,des,other,date,img)
    cxn.execute(add,data)
    print("data added!!")
    
    


