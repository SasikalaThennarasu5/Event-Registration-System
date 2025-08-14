from flask import Flask, render_template, redirect, url_for, flash, request
from flask_sqlalchemy import SQLAlchemy
from forms import AttendeeForm
from models import db, Attendee

app = Flask(__name__)
app.config['SECRET_KEY'] = 'supersecretkey'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///attendees.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

with app.app_context():
    db.create_all()

@app.route('/', methods=['GET', 'POST'])
def index():
    form = AttendeeForm()
    if form.validate_on_submit():
        attendee = Attendee(
            name=form.name.data,
            email=form.email.data,
            event_name=form.event_name.data
        )
        db.session.add(attendee)
        db.session.commit()
        flash('Registration successful!', 'success')
        return redirect(url_for('index'))
    return render_template('index.html', form=form)

@app.route('/attendees')
def attendees():
    all_attendees = Attendee.query.all()
    return render_template('attendees.html', attendees=all_attendees)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_attendee(id):
    attendee = Attendee.query.get_or_404(id)
    form = AttendeeForm(obj=attendee)
    if form.validate_on_submit():
        attendee.name = form.name.data
        attendee.email = form.email.data
        attendee.event_name = form.event_name.data
        db.session.commit()
        flash('Attendee updated!', 'success')
        return redirect(url_for('attendees'))
    return render_template('edit_attendee.html', form=form)

@app.route('/delete/<int:id>')
def delete_attendee(id):
    attendee = Attendee.query.get_or_404(id)
    db.session.delete(attendee)
    db.session.commit()
    flash('Attendee removed!', 'danger')
    return redirect(url_for('attendees'))

if __name__ == '__main__':
    app.run(debug=True)
