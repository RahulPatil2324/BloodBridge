from flask import Blueprint, render_template, request, flash, redirect
from database import get_connection

blood_request_bp = Blueprint('blood_request', __name__)


# ==========================
# CREATE BLOOD REQUEST
# ==========================
@blood_request_bp.route('/create-request', methods=['GET', 'POST'])
def create_request():

    if request.method == 'POST':

        hospital_id = request.form['hospital_id']
        blood_group = request.form['blood_group']
        units_required = request.form['units_required']
        priority = request.form['priority']

        conn = get_connection()
        cursor = conn.cursor()

        sql = """
        INSERT INTO blood_requests
        (hospital_id, blood_group, units_required, priority)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(sql, (
            hospital_id,
            blood_group,
            units_required,
            priority
        ))

        conn.commit()

        cursor.close()
        conn.close()

        flash("Blood Request Created Successfully!", "success")
        return redirect('/create-request')

    return render_template('blood_request.html')


# ==========================
# VIEW BLOOD REQUESTS
# ==========================
@blood_request_bp.route('/view-requests')
def view_requests():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM blood_requests")
    requests = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        'view_requests.html',
        requests=requests
    )


# ==========================
# DELETE REQUEST
# ==========================
@blood_request_bp.route('/delete-request/<int:id>')
def delete_request(id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM blood_requests WHERE request_id=%s",
        (id,)
    )

    conn.commit()

    cursor.close()
    conn.close()

    flash("Blood Request Deleted Successfully!", "success")

    return redirect('/view-requests')


# ==========================
# UPDATE REQUEST
# ==========================
@blood_request_bp.route('/update-request/<int:id>', methods=['GET', 'POST'])
def update_request(id):

    conn = get_connection()
    cursor = conn.cursor()

    if request.method == 'POST':

        blood_group = request.form['blood_group']
        units_required = request.form['units_required']
        priority = request.form['priority']

        cursor.execute("""
            UPDATE blood_requests
            SET blood_group=%s,
                units_required=%s,
                priority=%s
            WHERE request_id=%s
        """, (
            blood_group,
            units_required,
            priority,
            id
        ))

        conn.commit()

        cursor.close()
        conn.close()

        flash("Blood Request Updated Successfully!", "success")
        return redirect('/view-requests')

    cursor.execute(
        "SELECT * FROM blood_requests WHERE request_id=%s",
        (id,)
    )

    request_data = cursor.fetchone()

    cursor.close()
    conn.close()

    return render_template(
        'update_request.html',
        request_data=request_data
    )