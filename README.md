Flask Expense Tracker
A simple CRUD web application built with Flask and MySQL to track personal expenses. Built as a hands-on practice project to learn Flask routing, SQLAlchemy ORM, and database operations.
Features

Add new expense records (category + price, auto-timestamped)
View all expenses as an HTML table
Edit existing expense records by ID
Delete expense records by ID

Tech Stack

Backend: Python, Flask
Database: MySQL
ORM: Flask-SQLAlchemy
Other: pandas (for HTML table rendering)

Project Structure
flask-expense-tracker/
│
├── personal_expence_main.py     # Main Flask application
├── templates/
│   └── index.html       # Form template for add/edit/delete
└── requirements.txt
Setup & Installation

Clone the repository

bash   git clone https://github.com/your-username/flask-expense-tracker.git
   cd flask-expense-tracker

Install dependencies

bash   pip install flask flask-sqlalchemy pymysql pandas

Configure your database
In app.py, update the connection string with your MySQL credentials:

python   app.config["SQLALCHEMY_DATABASE_URI"] = 'mysql+pymysql://username:password@localhost:3306/mydatabase'

Run the app

bash   python app.py
The app will automatically create the database table on first run.
API Routes
RouteMethodDescription/GETHome page with route guide/addGETShow add expense form/addPOSTSubmit new expense/show_dataGETView all expenses as table/editGETShow all records with edit form/editPOSTSubmit edited record by ID/deleteGETShow all records with delete form/deletePOSTDelete a record by ID
What I Learned

Setting up Flask with SQLAlchemy and connecting to a MySQL database
Performing CRUD operations using both ORM methods and raw SQL (text())
Handling GET and POST requests in Flask routes
Using parameterized queries to avoid SQL injection
Debugging SQLAlchemy errors like text object is not callable

Status
Work in progress — built as a learning project. Planned improvements:

Proper HTML templates for all routes
Input validation
Total/summary view by category
