from flask import Blueprint, jsonify, render_template

# Create a blueprint for the map
map_bp = Blueprint('map_bp', __name__, template_folder='templates', static_folder='static')

# Route to serve the map page
@map_bp.route('/map')
def map_page():
    return render_template('map_page.html')

# API endpoint to fetch country data
@map_bp.route('/countries')
def get_countries():
    countries_data = {
        "USA": {
            "frequency_band": "915 MHz",
            "lorawan_region": "US",
            "rf_testing_required": True,
            "hazloc_cert_required": False,
            "label_requirements": "Standard",
            "iot_cybersecurity_regulations": "FISMA",
            "lora_alliance_certification": True
        },
        "Canada": {
            "frequency_band": "915 MHz",
            "lorawan_region": "NA",
            "rf_testing_required": True,
            "hazloc_cert_required": False,
            "label_requirements": "Standard",
            "iot_cybersecurity_regulations": "PIPEDA",
            "lora_alliance_certification": True
        },
        # Add more countries...
    }
    return jsonify(countries_data)
