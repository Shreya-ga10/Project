from flask import Flask, render_template, request, redirect, url_for, flash
from pathlib import Path
import sqlite3
app=Flask(__name__)
app.secret_key='local-demo-change-before-deployment'
DB=Path(__file__).with_name('college.db')
FIELDS={'students':['name','roll_no','course','email'],'faculty':['name','department','email'],'courses':['name','department','duration'],'attendance':['student_id','date','status'],'fees':['student_id','amount','paid','date']}
def db():
 c=sqlite3.connect(DB); c.row_factory=sqlite3.Row; c.execute('PRAGMA foreign_keys=ON'); return c
def init():
 with db() as c:
  c.executescript('''CREATE TABLE IF NOT EXISTS students(id INTEGER PRIMARY KEY,name TEXT NOT NULL,roll_no TEXT UNIQUE NOT NULL,course TEXT NOT NULL,email TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS faculty(id INTEGER PRIMARY KEY,name TEXT NOT NULL,department TEXT NOT NULL,email TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS courses(id INTEGER PRIMARY KEY,name TEXT NOT NULL,department TEXT NOT NULL,duration TEXT NOT NULL);
CREATE TABLE IF NOT EXISTS attendance(id INTEGER PRIMARY KEY,student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,date TEXT NOT NULL,status TEXT NOT NULL CHECK(status IN ('Present','Absent')),UNIQUE(student_id,date));
CREATE TABLE IF NOT EXISTS fees(id INTEGER PRIMARY KEY,student_id INTEGER NOT NULL REFERENCES students(id) ON DELETE CASCADE,amount REAL NOT NULL CHECK(amount>=0),paid REAL NOT NULL CHECK(paid>=0 AND paid<=amount),date TEXT NOT NULL);''')
@app.route('/')
def dashboard():
 with db() as c: counts={t:c.execute('SELECT COUNT(*) FROM '+t).fetchone()[0] for t in FIELDS}
 return render_template('dashboard.html',counts=counts)
@app.route('/<module>')
def listing(module):
 if module not in FIELDS: return 'Not found',404
 with db() as c:
  rows=c.execute('SELECT * FROM '+module+' ORDER BY id DESC').fetchall(); students=c.execute('SELECT id,name FROM students ORDER BY name').fetchall()
 return render_template('list.html',module=module,fields=FIELDS[module],rows=rows,students=students,edit=None)
@app.route('/<module>/add',methods=['POST'])
@app.route('/<module>/edit/<int:id>',methods=['GET','POST'])
def save(module,id=None):
 if module not in FIELDS: return 'Not found',404
 fields=FIELDS[module]
 if request.method=='GET':
  with db() as c:
   row=c.execute('SELECT * FROM '+module+' WHERE id=?',(id,)).fetchone(); rows=c.execute('SELECT * FROM '+module+' ORDER BY id DESC').fetchall(); students=c.execute('SELECT id,name FROM students ORDER BY name').fetchall()
  if row is None: return 'Not found',404
  return render_template('list.html',module=module,fields=fields,rows=rows,students=students,edit=row)
 values=[request.form.get(f,'').strip() for f in fields]
 try:
  if not all(values): raise ValueError('All fields are required.')
  if module in ('attendance','fees'): values[0]=int(values[0])
  if module=='fees':
   values[1]=float(values[1]); values[2]=float(values[2]);
   import math
   if not all(math.isfinite(v) for v in values[1:3]) or not 0<=values[2]<=values[1]: raise ValueError('Paid must be between zero and total amount.')
  with db() as c:
   if id is None: c.execute('INSERT INTO '+module+' ('+','.join(fields)+') VALUES ('+','.join('?' for _ in fields)+')',values)
   else:
    cur=c.execute('UPDATE '+module+' SET '+','.join(f+'=?' for f in fields)+' WHERE id=?',values+[id])
    if not cur.rowcount: raise ValueError('Record not found.')
  flash('Record saved.')
 except (ValueError,sqlite3.IntegrityError) as e: flash('Unable to save: '+str(e))
 return redirect(url_for('listing',module=module))
@app.route('/<module>/delete/<int:id>',methods=['POST'])
def delete(module,id):
 if module not in FIELDS: return 'Not found',404
 with db() as c: c.execute('DELETE FROM '+module+' WHERE id=?',(id,))
 flash('Record deleted.'); return redirect(url_for('listing',module=module))
if __name__=='__main__':
 init(); app.run(host='127.0.0.1',port=5000,debug=False)
