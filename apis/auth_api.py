from flask import Blueprint, render_template, request
from database import get_connection
from flask import redirect, session
from flask import redirect
from flask_bcrypt import Bcrypt
from flask import session
auth_bp = Blueprint('auth', __name__)

bcrypt = Bcrypt()


# ==========================
# REGISTER
# ==========================
@auth_bp.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        full_name = request.form['full_name']
        email = request.form['email']
        password = request.form['password']
        blood_group = request.form['blood_group']
        phone = request.form['phone']
        city = request.form['city']
        role = request.form['role']

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO users
        (full_name, email, password, blood_group, phone, city, role)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            full_name,
            email,
            hashed_password,
            blood_group,
            phone,
            city,
            role
        )

        cursor.execute(sql, values)

        conn.commit()

        cursor.close()
        conn.close()

        return "Registration Successful!"

    return render_template('register.html')


# ==========================
# LOGIN
# ==========================
@auth_bp.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = get_connection()
        cursor = conn.cursor()

        sql = "SELECT * FROM users WHERE email=%s"
        cursor.execute(sql, (email,))

        user = cursor.fetchone()

        cursor.close()
        conn.close()

        if user and bcrypt.check_password_hash(
                user['password'], password):

            return redirect('/dashboard')

        return "Invalid Email or Password"

    return render_template('login.html')
# ==========================
# DASHBOARD
# ==========================
@auth_bp.route('/dashboard')
def dashboard():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) AS total_users FROM users")
    total_users = cursor.fetchone()['total_users']

    cursor.execute("SELECT COUNT(*) AS total_requests FROM blood_requests")
    total_requests = cursor.fetchone()['total_requests']

    cursor.execute("SELECT COUNT(*) AS total_donations FROM donations")
    total_donations = cursor.fetchone()['total_donations']

    cursor.execute("SELECT SUM(units_available) AS total_inventory FROM inventory")
    inventory = cursor.fetchone()['total_inventory']


    cursor.execute("""
        SELECT *
        FROM blood_requests
        ORDER BY request_id DESC
        LIMIT 5
    """)

    recent_requests = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        "dashboard.html",
        total_users=total_users,
        total_requests=total_requests,
        total_donations=total_donations,
        inventory=inventory,
        recent_requests=recent_requests
    )
print("AUTH API LOADED")

# ==========================
# LOGOUT
# ==========================

@auth_bp.route('/logout')
def logout():

    session.clear()

    return redirect('/login')