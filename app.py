from flask import Flask,render_template,request,redirect,url_for
import sqlite3

app=Flask(__name__)

conn=sqlite3.connect("students.db")
cursor=conn.cursor()

#create table 
cursor.execute("""create table if not exists stud(
               id integer primary key autoincrement,
               name text,
               age integer)""")

conn.commit()
conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["post"])
def add():
    name=request.form["name"]
    age=request.form["age"]

    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute("insert into stud(name,age) values(?,?)",(name,age))
    conn.commit()
    conn.close()

    return redirect(url_for("students"))

@app.route("/students")
def students():
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute("select * from stud")
    data=cursor.fetchall()

    return render_template("students.html",students=data)

@app.route("/delete/<int:id>")
def delete(id):
    conn=sqlite3.connect("students.db")
    cursor=conn.cursor()

    cursor.execute("delete from stud where id = ?",(id,))
    conn.commit()
    conn.close()

    return redirect(url_for("students"))


@app.route("/edit/<int:id>")
def edit(id):
    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM stud WHERE id = ?", (id,))
    student = cursor.fetchone()

    conn.close()

    return render_template("edit.html", student=student)

@app.route("/update/<int:id>", methods=["POST"])
def update(id):
    name = request.form["name"]
    age=request.form["age"]

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("UPDATE stud SET name = ?, age=?  WHERE id = ?", (name, age, id))
    conn.commit()
    conn.close()

    return redirect(url_for("students"))

if __name__=="__main__":
    app.run(debug=True)
