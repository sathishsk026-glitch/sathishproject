from flask import Flask
from flask_mail import Mail, Message

app = Flask(__name__)


app.config['MAIL_SERVER'] = 'smtp.gmail.com'
app.config['MAIL_PORT'] = 587
app.config['MAIL_USE_TLS'] = True
app.config['MAIL_USERNAME'] = 'sathishsk026@gmail.com'
app.config['MAIL_PASSWORD'] = 'llyp qmjc jepk uxdm'

mail = Mail(app)



@app.route('/')
def send_email():
    msg = Message(
        "Welcome!",
        sender="sathishsk026@gmail.com",
        recipients=["sathishsk026@gmail.com","sarvananmuniqtechnologies13@gmail.com","nareshkumarm447@gmail.com ","sunilbharathimss@gmail.com"]
    )
    msg.body = "Hello, this is your welcome email!"
    
    with app.app_context():                    
        mail.send(msg)

    return "Email Sent Successfully!"


mail = Mail(app)

@app.route('/audio')
def send_audio():
    msg = Message(
        'Audio File Attached',
        sender='sathishsk026@gmail.com',
        recipients=["sathishsk026@gmail.com","nareshkumarm447@gmail.com ","sunilbharathimss@gmail.com","saravananmuniqtechnologies13@gmail.com"]
    )
    msg.body = "Hi, I am sending you an audio file."

    # Attach audio
    with app.open_resource("thalapathy.mp3") as audio:
        msg.attach(
            "thalapathy.mp3",                   # file name
            "audio/mpeg",                   # audio type (mp3)
            audio.read()
        )

    with app.app_context():
        mail.send(msg)

    return "Audio Email Sent!"



app.run(debug=True)
