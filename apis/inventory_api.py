from flask import Blueprint, render_template
from database import get_connection

inventory_bp = Blueprint('inventory', __name__)


@inventory_bp.route('/inventory')
def inventory():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM inventory")

    inventory_data = cursor.fetchall()

    cursor.close()
    conn.close()

    return render_template(
        'inventory.html',
        inventory=inventory_data
    )