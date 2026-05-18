from flask import Flask, render_template, request, redirect, url_for,flash
from flask_sqlalchemy import SQLAlchemy


app=Flask(__name__)
app.secret_key='my_secret_key'

#Database configuration
app.config['SQLALCHEMY_DATABASE_URI']='sqlite:///portfolio.db'
# app.config['SECRET_KEY']='your_secret_key'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS']=False

db=SQLAlchemy(app)

# Database model 
class Project(db.Model):
    id=db.Column(db.Integer, primary_key=True)
    title=db.Column(db.String(100), nullable=False)
    description=db.Column(db.Text, nullable=False)
    image_url=db.Column(db.String(200), nullable=False)
    link=db.Column(db.String(200),nullable=False)

#Initialize the Database
with app.app_context():
    db.create_all()

#Home Route
@app.route('/')
def home():
    projects=Project.query.all()
    return render_template('index.html', projects=projects)

#Add Project Route
@app.route('/projects')
def projects():
    projects=Project.query.all()
    return render_template('projects.html', projects=projects)

#About Route
@app.route('/about')
def about():
    return render_template('about.html')

#Contact Route
@app.route('/contact',methods=['GET','POST'])
def contact():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        message=request.form['message']
        if not name or not email or not message:
            flash('Please fill out all fields.','danger')
            return redirect(url_for('contact'))
        flash('Thank you for your message! We will get back to you soon.','success')
        return redirect(url_for('home'))
    return render_template('contact.html')

if __name__=='__main__':
    app.run(debug=True)