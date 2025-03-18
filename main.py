from flask import Flask
from public import public
from admin import admin
from user import user



app=Flask(__name__)


app.secret_key="gggggg"
app.register_blueprint(public)
app.register_blueprint(admin)
app.register_blueprint(user)

app.run(debug=True,port=5008)