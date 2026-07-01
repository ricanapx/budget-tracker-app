from flask import Flask, session, flash, render_template, request, redirect, url_for 
from dotenv import load_dotenv
from pymongo import MongoClient
from bson.objectid import ObjectId
import os

load_dotenv()

app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY")

MONGO_URI = os.getenv("MONGO_URI")
DB_NAME = os.getenv("DB_NAME")

client = MongoClient(MONGO_URI)
db = client["DB_NAME"]

income_collection = db["income"]
outgoings_collection = db["outgoings"]

# Income routes
# view
@app.route('/income')
def view_income():
    # GET method only
    income_entries = list(income_collection.find().sort("date", -1))

    return render_template("view_income", income_entries=income_entries)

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

        return redirect(url_for('view_income'))
    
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
        return redirect(url_for('view_income'))
 

    return render_template('edit_income.html', entry=entry)
    
# delete
@app.route('/income/delete/<id>', methods=[ 'POST'])
def delete_income(id):
        income_collection.delete_one({"_id": ObjectId(id)})
        flash("Income entry deleted.")
        return redirect(url_for('view_income'))     

# Outgoing routes 
# add
# view
# edit
# delete

# Budget routes 
# monthly
# weekly

# Analysis routes
# spending
# recommendations 

# Dashboard

if __name__ == '__main__':
    app.run