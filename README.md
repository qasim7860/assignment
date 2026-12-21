# Lost and Found API

A small web API, written in 2021 as an assignment, built with [FastAPI](https://fastapi.tiangolo.com/) and MySQL. Users sign up and log in, then post items they've lost or found, with a name, location, description, date and photo.

## Endpoints

| Method | Path | Form fields | What it does |
|---|---|---|---|
| GET | `/home` | none | Returns `Welcome`. |
| GET | `/gett` | none | Returns every row of the `users` table. |
| POST | `/signup/` | `fname`, `lname`, `email`, `usernamee`, `password` | Creates an account, unless the email is already registered. |
| POST | `/login/` | `email`, `username`, `password` | Logs in. Only one user is logged in at a time, for the whole server. |
| POST | `/insert/` | `namei`, `location`, `description`, `date`, `other`, `uploadfile` | Adds an item for the logged-in user, then returns all items. |

Once the server is running, FastAPI's interactive docs at http://127.0.0.1:8000/docs let you try each endpoint in the browser.

## Files

| File | Contents |
|---|---|
| `main.py` | The FastAPI app and its endpoints. |
| `getdata.py` | The SQL queries. |
| `README.txt` | The original setup notes (older: they mention Flask and a `FoodX` database). |

## Setup

1. Install the packages:

   ```bash
   pip install fastapi uvicorn python-multipart mysql-connector-python pandas
   ```

2. Create the database and both tables in MySQL (the command line or MySQL Workbench):

   ```sql
   CREATE DATABASE IF NOT EXISTS lostnfound;
   USE lostnfound;

   CREATE TABLE IF NOT EXISTS users (
       username  varchar(50)  NOT NULL,
       firstname varchar(50)  NOT NULL,
       lastname  varchar(50)  NOT NULL,
       email     varchar(100) NOT NULL,
       password  varchar(255) NOT NULL,
       PRIMARY KEY (username)
   );

   CREATE TABLE IF NOT EXISTS myimages (
       username    varchar(50)     NOT NULL,
       name        varchar(50)     NOT NULL,
       location    varchar(50)     NOT NULL,
       description varchar(50)     NOT NULL,
       date        DATE            NOT NULL,
       otherdetail varchar(50)     NOT NULL,
       img         varbinary(2000) NOT NULL,
       PRIMARY KEY (username)
   );
   ```

3. In `main.py`, change the MySQL login on the `mysql.connector.connect(...)` line to your own.

4. Start the server:

   ```bash
   python main.py
   ```

## Known issues

- **It stops at startup** because `main.py` calls `pyodbc.drivers()` without importing `pyodbc`. Delete that `for` loop (two lines) to run it.
- **New users and items aren't saved permanently:** `mydb.commit()` is commented out, so they're lost when the server stops.
- **Passwords are stored as plain text,** and `/gett` returns everyone's password. That's fine for a class exercise, but not for real use.
- **The photo itself isn't saved.** Only the path `files/<filename>` is stored.
- **One item per user:** `myimages` uses `username` as its primary key.
