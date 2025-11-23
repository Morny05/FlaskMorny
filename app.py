from flask import Flask, render_template, request, redirect, session
from model import db, Test
import config

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = config.DATABASE_URI
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['SECRET_KEY'] = 'your-secret-key'  

db.init_app(app)

@app.route('/')
@app.route('/home')
def home():
    return render_template('home.html')

@app.route('/about')
def about():
    # fetch all contact records ordered by id ascending
    all_contacts = Test.query.order_by(Test.id.asc()).all()
    return render_template('about.html', all_contacts=all_contacts)

@app.route('/delete_contact/<int:contact_id>', methods=['POST'])
def delete_contact(contact_id):
    contact = Test.query.get(contact_id)
    if contact:
        try:
            db.session.delete(contact)
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            # Log or handle the error as needed
            print(f"Error deleting contact: {e}")
    else:
        # Log or handle case when contact not found
        print(f"Contact with id {contact_id} not found.")
    return redirect('/about')


@app.route('/edit/<int:contact_id>', methods=['GET', 'POST'])
def edit_contact(contact_id):
    contact = Test.query.get(contact_id)
    if not contact:
        # Handle not found case, redirect or 404
        return redirect('/about')
    if request.method == 'POST':
        # Validate required fields
        required_fields = ['first_name', 'last_name', 'company', 'phone_number', 'email']
        errors = []
        for field in required_fields:
            if not request.form.get(field):
                errors.append(f"{field.replace('_', ' ').title()} is required.")
        if errors:
            return render_template('edit.html', contact=contact, errors=errors, request=request)
            
        contact.first_name = request.form['first_name']
        contact.last_name = request.form['last_name']
        contact.company = request.form['company']
        contact.phone_number = request.form['phone_number']
        contact.email = request.form['email']

        try:
            db.session.commit()
        except Exception as e:
            db.session.rollback()
            errors.append(str(e))
            return render_template('edit.html', contact=contact, errors=errors, request=request)

        return redirect('/about')
    return render_template('edit.html', contact=contact)


@app.route('/services')
def services():
    return render_template('services.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        required_fields = ['first_name', 'last_name', 'company', 'phone_number', 'email']
        errors = []
        for field in required_fields:
            if not request.form.get(field):
                errors.append(f"{field.replace('_', ' ').title()} is required.")
        if errors:
            return render_template('contact.html', errors=errors, request=request)

        # Create a new Test record
        new_contact = Test(
            first_name=request.form.get('first_name'),
            last_name=request.form.get('last_name'),
            company=request.form.get('company'),
            phone_number=request.form.get('phone_number'),
            email=request.form.get('email')
        )
        db.session.add(new_contact)
        db.session.commit()

        # Also save latest contact info to session for convenience if needed
        session['contact_info'] = {
            'first_name': new_contact.first_name,
            'last_name': new_contact.last_name,
            'company': new_contact.company,
            'phone_number': new_contact.phone_number,
            'email': new_contact.email
        }

        return redirect('/about')
    return render_template('contact.html')

if __name__ == "__main__":
    app.run(debug=config.DEBUG)
