from flask import Blueprint, render_template, request
from flask import flash, redirect
from database import get_connection

donation_bp = Blueprint('donation', __name__)


@donation_bp.route('/donations', methods=['GET', 'POST'])
def donations():

    if request.method == 'POST':

        donor_id = request.form['donor_id']
        request_id = request.form['request_id']

        conn = get_connection()
        cursor = conn.cursor()

        try:

            sql = """
            INSERT INTO donations
            (donor_id, request_id)
            VALUES (%s, %s)
            """

            cursor.execute(sql, (
                donor_id,
                request_id
            ))

            conn.commit()

            flash(
                "Donation Recorded Successfully!",
                "success"
            )

        except Exception as e:

            conn.rollback()

            flash(
                f"Error: {str(e)}",
                "error"
            )

        finally:

            cursor.close()
            conn.close()

        return redirect('/donations')

    return render_template('donations.html')


@donation_bp.route('/view-donations')
def view_donations():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM donations"
    )

    donations = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        'view_donations.html',
        donations=donations
    )