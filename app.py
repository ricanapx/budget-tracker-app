from flask import Flask, session, flash, render_template, request, redirect, url_for 
from dotenv import load_dotenv
from pymongo import MongoClient
from bson.objectid import ObjectId
from threading import Timer
import os
import webbrowser

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URI)
db = client["DB_NAME"]

income_collection = db["income"]
outgoings_collection = db["outgoings"]

# Dashboard 
@app.route('/dashboard')
def dashboard():
    income = list(income_collection.find())
    outgoings = list(outgoings_collection.find())

    total_income = sum(i.get('amount', 0) for i in income)
    total_outgoings = sum(o.get('amount', 0) for o in outgoings)

    leftover = total_income - total_outgoings

    monthly_budget = leftover / 12
    weekly_budget = leftover / 52

    return render_template(
        "dashboard.html",
        income=income,
        outgoings=outgoings,
        total_income=total_income,
        total_outgoings=total_outgoings,
        leftover=leftover,
        monthly_budget=monthly_budget,
        weekly_budget=weekly_budget
    )

# Income routes
# view
@app.route('/income')
def view_income():
    # GET method only
    income_entries = list(income_collection.find().sort("date", -1))

    return render_template('dashboard.html', income_entries=income_entries)

# add
@app.route('/income/add', methods=['GET', 'POST'])
def add_income():
    if request.method == 'POST':
        # handle form submission
        source = request.form['source']
        amount = float(request.form['amount']) 
        date = request.form['date']

        income_collection.insert_one({
            "source": source,
            "amount": amount,
            "date": date
        })

        return redirect(url_for('dashboard'))
    
    return render_template('add_income.html')

# edit
@app.route('/income/edit/<id>', methods=['GET', 'POST'])
def edit_income(id):
    entry = income_collection.find_one({"_id": ObjectId(id)})
                                         
    if request.method == 'POST':
        # handle form submission      
        source = request.form['source']
        amount = float(request.form['amount']) 
        date = request.form['date']
        
        income_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": {  
                "source": source,
                "amount": amount,
                "date": date
            }}
        )

        flash("Income entry updated.")
        return redirect(url_for('dashboard'))

    return render_template('edit_income.html', entry=entry)
    
# delete
@app.route('/income/delete/<id>', methods=[ 'POST'])
def delete_income(id):
        income_collection.delete_one({"_id": ObjectId(id)})
        flash("Income entry deleted.")
        return redirect(url_for('view_income'))     

# Outgoing routes 
# view
@app.route('/outgoings')
def view_outgoings():
    outgoings_entries = list(outgoings_collection.find().sort("date", -1))
    return render_template('view_outgoings.html', outgoings_entries=outgoings_entries)

# add
@app.route('/outgoings/add', methods=['GET', 'POST'])
def add_outgoing():
    if request.method == 'POST':
        # handle form submission
        source = request.form['source']
        category = request.form['category']
        amount = float(request.form['amount']) 
        date = request.form['date']

        outgoings_collection.insert_one({
            "source": source,
            "category": category,
            "amount": amount,
            "date": date
        })

        flash("Outgoing added.")
        return redirect(url_for('dashboard'))
    
    return render_template('add_outgoing.html')

# edit
@app.route('/outgoings/edit/<id>', methods=['GET', 'POST'])
def edit_outgoing(id):
    entry = outgoings_collection.find_one({"_id": ObjectId(id)})
                                         
    if request.method == 'POST':
        # handle form submission      
        source = request.form['source']
        category = request.form['category']
        amount = float(request.form['amount']) 
        date = request.form['date']
        
        outgoings_collection.update_one(
            {"_id": ObjectId(id)},
            {"$set": {  
                "source": source,
                "category": category,
                "amount": amount,
                "date": date
            }}
        )

        flash("Outgoing updated.")
        return redirect(url_for('dashboard'))

    return render_template('edit_outgoings.html', entry=entry)
    
# delete
@app.route('/outgoings/delete/<id>', methods=[ 'POST'])
def delete_outgoings(id):
        outgoings_collection.delete_one({"_id": ObjectId(id)})
        flash("Outgoing deleted.")
        return redirect(url_for('dashboard.html'))

# Budget routes 
# monthly
# weekly

# Analysis routes
# spending
# recommendations 


def open_browser():
    webbrowser.open_new('http://localhost:5000/')

def app_run_flask():
     Timer(1, open_browser).start() # Start a timer that will call the open_browser function after 1 second, which will open the web browser to the specified URL.
     app.run(host='0.0.0.0', port=5000, debug=True, use_reloader=False)

app_run_flask() 