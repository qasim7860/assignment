from fastapi import FastAPI, Form,UploadFile,File
import datetime
import uvicorn
import mysql.connector
import getdata
app = FastAPI()
global usernam 
usernam=""
#To set datatime for login session
datestamp = datetime.datetime.utcnow()
mydb=mysql.connector.connect(user='root', password='root1234',host='localhost', database='lostnfound')
cxn = mydb.cursor()
#mycursor.execute("SHOW DATABASES")
server='localhost\sqlexpress'
database='lostnfound'
#strr=f'DRIVER={"SQL Server Native Client 11.0"};SERVER= {"0.0.0.0"};DATABASE={"lostnfound"};Trusted_Connection={"yes"}'
#cnxn = pyodbc.connect(strr)

for d in pyodbc.drivers():
    print(d)

#cxn=connect_db('root123')

@app.get("/home")
def ret():
    return('Welcome')
@app.get('/gett')
def fetch():
    df = getdata.d(cxn)
    return df




@app.post("/signup/")
async def signup(fname : str = Form(...), lname : str = Form(...),password : str=Form(...) , email : str=Form(...) , usernamee : str = Form(...)):
    if '@gmail.com' not in email:
        print("Email invalid!!")
    else:
        print("valid email!!")
    user_exists=getdata.checkuser(email,cxn)
    print(user_exists)
    if user_exists==0:
        getdata.signupquery(fname,lname,password,email,usernamee,cxn)
        
        
        return{"status":"Your account has been created, please proceed to login!"}
    else:
        return{"status":"Your email already exists,Try with a different email ID!!"}

@app.post("/login/")
async def login( email : str=Form(...) , username : str = Form(...),password : str=Form(...)):
    df = getdata.d(cxn)
    b=0
    for e in df:
        print("data",e)
        if (email in e) and (username in e) and (password in e):
            print(type(e))
            print(e)
            b=1

            

    if b==0:
        print("Wrong Credentials")
        return ("Wrong Credentials")
    else:
        print("login successful")
        global usernam
        usernam=username
        return("login successful")
import shutil
@app.post("/insert/")
async def insert( namei : str=Form(...) , location : str = Form(...),description : str=Form(...),date : str=Form(...),other : str=Form(...),uploadfile: UploadFile= File(...)):
    if not usernam:
        print("username->",usernam)
        return("Please login  first")
    print("username->",usernam)
    file_loc=f"files/{uploadfile.filename}"
    getdata.addimgdata(usernam,namei,location,description,other,date,file_loc,cxn)
    #mydb.commit()
    u=getdata.showdata(cxn)
    return dict(["DATA",u]) 

if __name__ == "__main__":
    uvicorn.run(app,host='127.0.0.1')