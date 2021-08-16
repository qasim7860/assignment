Food Delivery App using Flask and mysql

1. Virtual Environment and Python Installations module
    Step#1 Create a virtual environment 
        py -3 -m venv venv
    Step#2 Activate the environment
        venv\Scripts\activate
    Step#3 Installations
        pip install fastapi
        pip install uvicorn
        pip install mysql.connector     

2. Make this tree for the project
    $ tree
    .
    ├── app.py
    ├── Package-Installations-Guide.txt
    ├── SQL_WorkBench.txt
    ├── main.py
    |__ venv
         |__getdata.py


3. Setup mysql for creating database and tables (schema).
    Step#1 Creating a table named "users" in which id is acting as primary key. Run these commands in mysql command line or mysql WorkBench for GUI.
    CREATE DATABASE IF NOT EXISTS FoodX ;
    USE FoodX;

    CREATE TABLE IF NOT EXISTS users (
        username varchar(50) NOT NULL,
        firstname varchar(50) NOT NULL,
        lastname varchar(50) NOT NULL,
        email varchar(100) NOT NULL,
        password varchar(255) NOT NULL,
        PRIMARY KEY (username)
        );
	
    	


    Step#2 Creating a table named "myimages" in which username is acting as primary key. Run these commands in mysql command line or mysql WorkBench for GUI.
    CREATE DATABASE IF NOT EXISTS lostnfound;
    USE lostnfound;

    CREATE TABLE IF NOT EXISTS myimages(username varchar(50) NOT NULL,
                                    name varchar(50) NOT NULL,
                                    location varchar(50) NOT NULL,
				    description varchar(50) NOT NULL,
	                            date DATE NOT NULL,
				    otherdetail varchar(50) NOT NULL,
                                    img varbinary(2000) NOT NULL,
                                    PRIMARY KEY (username)
);

4. Download FoodX.rar or FoodX.zip file
    Unzip the the "rar/zip" file. 
    Run the app.py file in Visual Studio Code.
    Go to this link http://127.0.0.1:8000/.
    
5. Test the web app manually



