from flask import Blueprint, jsonify, render_template, send_from_directory, current_app

map_bp = Blueprint('map_bp', __name__, template_folder='templates', static_folder='static')

@map_bp.route('/map')
def map_page():
    return render_template('map_page.html')

# API endpoint to fetch country data
@map_bp.route('/countries')
def get_countries():
    return send_from_directory(map_bp.static_folder, 'countries_data.json')

# API endpoint to fetch the GeoJSON file
@map_bp.route('/countries.geojson')
def get_geojson():
    return send_from_directory(map_bp.static_folder, 'countries.geojson')
