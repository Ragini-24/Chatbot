import cohere
from flask import Flask, render_template, request
from flask_wtf import FlaskForm
from wtforms import StringField, SubmitField
from wtforms.validators import DataRequired
import secrets

app = Flask(__name__)
app.secret_key = secrets.token_hex(16)

class Form(FlaskForm):
    text = StringField('Enter your message', validators=[DataRequired()])
    submit = SubmitField('Send')

@app.route('/', methods=['GET', 'POST'])
def home():
    form = Form()
    co = cohere.Client('aX5MdI6tR9iApG2aC6wdrRnoWZgXecGnoVFpCkv4')  # Replace with your actual API key

    output = None
    if form.validate_on_submit():
        text = form.text.data

        # FIXED: use chat(), not generate()
        response = co.chat(
            model='command-nightly',
            message=text
        )
        output = response.text

    return render_template('home.html', form=form, output=output)

if __name__ == "__main__":
    app.run(debug=True)
