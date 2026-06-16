from flask import Flask, redirect

from apis.auth_api import auth_bp
from apis.blood_request_api import blood_request_bp
from apis.donation_api import donation_bp
from apis.inventory_api import inventory_bp

app = Flask(__name__)

# Secret Key (Session साठी)
app.secret_key = "bloodbridge_secret_key"

# Register Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(blood_request_bp)
app.register_blueprint(donation_bp)
app.register_blueprint(inventory_bp)

# Default Route
@app.route('/')
def home():
    return redirect('/login')

if __name__ == '__main__':
    print(app.url_map)   
    app.run(debug=True)