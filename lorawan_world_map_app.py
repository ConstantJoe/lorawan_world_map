from flask import Blueprint, jsonify, render_template, send_from_directory, current_app

# Create a blueprint for the map
map_bp = Blueprint('map_bp', __name__, template_folder='templates', static_folder='static')

# Route to serve the map page
@map_bp.route('/map')
def map_page():
    return render_template('map_page.html')

# Example country data
countries_data = {
    "United States": {
        "frequency_band": "915 MHz",
        "lorawan_region": "US915",
        "rf_testing_required": "Yes",
        "hazloc_cert_required": "Yes",
        "label_requirements": "None",
        "iot_cybersecurity_regulations": "CMMC",
        "lora_alliance_certification": "Available"
    },
    "Germany": {
        "frequency_band": "868 MHz",
        "lorawan_region": "EU868",
        "rf_testing_required": "Yes",
        "hazloc_cert_required": "Yes",
        "label_requirements": "CE Mark",
        "iot_cybersecurity_regulations": "GDPR",
        "lora_alliance_certification": "Available"
    },
    # More countries as needed...
}

# API endpoint to fetch country data
@map_bp.route('/countries')
def get_countries():
    return jsonify(countries_data)

# API endpoint to fetch the GeoJSON file
@map_bp.route('/countries.geojson')
def get_geojson():
    # Using send_from_directory to serve the file from the static folder
    return send_from_directory(current_app.static_folder, 'countries.geojson')
