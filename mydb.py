import sqlite3

class DataBase:
    def __init__(self,db):
        self.con = sqlite3.connect(db)
        self.cur = self.con.cursor()

        sql = """ Create Table if not exists employees(
        id integer Primary Key,
        name text,
        age text,
        job text,
        email text,
        gender text,
        phone text,
        address text
        )
        """

        self.cur.execute(sql)
        self.con.commit()
    def insert(self,name,age,job,email,gender,phone,address):
        self.cur.execute("Insert into employees values (Null,?,?,?,?,?,?,?)",
                         (name,age,job,email,gender,phone,address)
                         )
        self.con.commit()

    def fetch(self):
        self.cur.execute("Select * from employees")
        rows = self.cur.fetchall()
        return rows
    def remove(self,id):
        self.cur.execute("delete from employees where id=?",(id,))
        self.con.commit()
    def update(self,id,name,age,job,email,gender,phone,address):
        self.cur.execute("update employees set name=?,age=?,job=?,email=?,gender=?,phone=?,address=? where id = ?",(name,age,job,email,gender,phone,address,id))
        self.con.commit()