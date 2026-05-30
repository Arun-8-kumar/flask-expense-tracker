import pandas as pd
from datetime import datetime 
from flask import Flask,request,render_template
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import text
app = Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"] = 'mysql+pymysql://root:Arun%408317@localhost:3306/mydatabase'
app.config["SQLALCHEMY_MODIFICATIONS"] = False
db = SQLAlchemy(app)
class database(db.Model):
    __tablename__ = "Expence Tracker"
    id = db.Column(db.Integer,primary_key=True)
    Date_time = db.Column(db.DATETIME)
    Category = db.Column(db.String(100),nullable=False)
    Price = db.Column(db.Integer,nullable=False)
    def __repr__(self):
        return f'<ID {self.id}>'
    
@app.route("/")
def home():
    return "add_info to add data and show_data to view data"

@app.route("/add",methods=["POST",'GET'])
def method_1():
    if request.method == "POST":
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        category = request.form["category"]
        price = request.form["price"]
        db.session.add(database(Date_time=time,Category=category,Price=price))
        db.session.commit()
        return "info added"
    elif request.method == "GET":
        return render_template("index.html")
    
@app.route("/show_data")
def show_info():
    data = database.query.all()
    if data==None:
        return "Empty database"
    return (pd.DataFrame([{"ID":_.id,"venue":_.Date_time,"category":_.Category,"price":_.Price} for _ in data])).to_html(index=False)

@app.route("/edit",methods=["GET","POST"])
def edit_exp():
    if request.method == "POST":
        i_d = request.form['id']
        rep_with = database.query.get(i_d)
        if rep_with is None:
            return "Id not available in database"
        rep_with.Category = request.form["category"]
        rep_with.Price = request.form['price']
        db.session.commit()
        return f"modified succesfully"
    elif request.method == "GET":
        data = database.query.all()
        data = (pd.DataFrame([{"ID":_.id,"wenue":_.Date_time,"category":_.Category,"price":_.Price} for _ in data])).to_html(index=False)
        return render_template("index.html",table_data=data)
    return "NOTHING WORKED"

@app.route("/delete",methods=["POST","GET","DELETE"])
def delete_record():
    if request.method == "POST":
        i_d = request.form['id']
        rep_with = database.query.get(i_d)
        if rep_with is None:
            return "Id not available in database"
        db.session.execute(text("DELETE from `expence tracker` where id=:id"),{"id":i_d})
        db.session.commit()
        return f"modified succesfully"
    elif request.method == "GET":
        data = database.query.all()
        data = (pd.DataFrame([{"ID":_.id,"wenue":_.Date_time,"category":_.Category,"price":_.Price} for _ in data])).to_html(index=False)
        return render_template("index.html",table_data=data)
    return "NOTHING WORKED"

    return "Deleted"
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
