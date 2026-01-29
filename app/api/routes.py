from flask import Blueprint, request, jsonify
from app.engine.calculator import VedicCalculator
import datetime

api_bp = Blueprint('api', __name__)

@api_bp.route('/calculate-chart', methods=['POST'])
def calculate_chart():
    try:
        data = request.get_json()
        if not data:
            return jsonify({"error": "No input data provided"}), 400
            
        # expected keys: dob (YYYY-MM-DD), tob (HH:MM), lat, lon, tz
        required_fields = ['dob', 'tob', 'lat', 'lon', 'tz']
        for field in required_fields:
            if field not in data:
                return jsonify({"error": f"Missing field: {field}"}), 400
        
        dob_str = data['dob']
        tob_str = data['tob']
        lat = float(data['lat'])
        lon = float(data['lon'])
        tz = float(data['tz'])
        
        # Parse Dates
        try:
            date_parts = dob_str.split('-')
            year = int(date_parts[0])
            month = int(date_parts[1])
            day = int(date_parts[2])
            
            time_parts = tob_str.split(':')
            hour = int(time_parts[0])
            minute = int(time_parts[1])
        except (ValueError, IndexError):
             return jsonify({"error": "Invalid date/time format. Use YYYY-MM-DD and HH:MM"}), 400

        calculator = VedicCalculator()
        chart_data = calculator.calculate_planetary_positions(
            year, month, day, hour, minute, lat, lon, tz
        )
        
        return jsonify({
            "status": "success",
            "data": chart_data
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500

try:
    from weasyprint import HTML
    WEASYPRINT_AVAILABLE = True
except OSError:
    # On Windows without GTK3, WeasyPrint will fail to load shared libraries
    WEASYPRINT_AVAILABLE = False
    print("Warning: WeasyPrint (GTK3) not found. PDF generation will be disabled locally.")

from io import BytesIO
from flask import send_file

@api_bp.route('/generate-pdf', methods=['POST'])
def generate_pdf():
    if not WEASYPRINT_AVAILABLE:
        return jsonify({
            "error": "PDF Generation is not available in this environment. "
                     "Please run in Docker or install GTK3 for Windows."
        }), 501

    try:
        data = request.get_json()
        if not data or 'html' not in data:
             return jsonify({"error": "Missing HTML content"}), 400
        
        html_content = data['html']
        
        # Determine base URL for static assets if needed
        pdf_file = HTML(string=html_content).write_pdf()
        
        return send_file(
            BytesIO(pdf_file),
            mimetype='application/pdf',
            as_attachment=True,
            download_name='report.pdf'
        )

    except Exception as e:
        return jsonify({"error": str(e)}), 500
