from flask import Flask
from flask import Flask, render_template, request
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)

# ✅ Force DB in current folder
app.config['SQLALCHEMY_DATABASE_URI'] = "sqlite:///./todo.db"
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Todo(db.Model):
    Sno = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(200), nullable=False)
    desc = db.Column(db.String(500), nullable=False)
    date_created = db.Column(db.DateTime, default=datetime.utcnow)
    #Action = db.Column()

    def __repr__(self):
        return f"{self.Sno} - {self.title}"


# ✅ CREATE DATABASE HERE
with app.app_context():
    db.create_all()
    print("✅ Database created successfully!")


@app.route('/', methods=['GET', 'POST']) 
def todolist():
    if request.method=='POST':
        # print(request.form['title'])
        title = request.form['title']
        desc = request.form['desc']
        todo = Todo(title=title, desc=desc)
        # todo = Todo(title = "First Todo", desc = "Start investing in stock market")
        db.session.add(todo)
        db.session.commit()

    allTodo = Todo.query.all()
    #print(allTodo) 
    return render_template('index.html', allTodo=allTodo)


@app.route('/show') 
def products():  
    # allTodo = Todo.query.all()
    # print(allTodo) 
    return 'this is products page'


@app.route('/update') 
def update():  
    allTodo = Todo.query.all() 
    return 'this is products page'


@app.route('/delete') 
def delete(): 
    todo = Todo.query.filter_by(sno=sno)
    db.session.delete(todo)  
    db.session.commit()
    return 'this is products page'



if __name__ == "__main__":
    app.run(debug=True)