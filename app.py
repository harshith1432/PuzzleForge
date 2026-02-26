from flask import Flask, render_template, request, jsonify, send_file
from flask_cors import CORS
from crossword_generator import CrosswordGenerator
from export_utils import export_to_pdf, export_to_png
import io

app = Flask(__name__)
CORS(app)

# Store the last generated grid in memory for export
# In a real app, this would be in a session or database
last_grid = None

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/generate', methods=['POST'])
def generate():
    global last_grid
    data = request.json
    words = data.get('words', [])
    
    if not words:
        return jsonify({'error': 'No words provided'}), 400
        
    generator = CrosswordGenerator(words)
    result = generator.generate()
    
    if not result:
        return jsonify({'error': 'Could not generate crossword with these words'}), 400
        
    last_grid = result
    return jsonify(result)

@app.route('/export', methods=['GET', 'POST'])
def export_puzzle():
    global last_grid
    if not last_grid:
        print("Export failed: No grid generated yet")
        return jsonify({'error': 'No crossword generated yet'}), 400
        
    if request.method == 'POST':
        data = request.json
        export_format = data.get('format', 'pdf')
    else:
        export_format = request.args.get('format', 'pdf')
    
    print(f"Exporting as {export_format}...")
    
    try:
        if export_format == 'pdf':
            pdf_buffer = export_to_pdf(last_grid)
            size = len(pdf_buffer.getvalue())
            print(f"Sending PDF of size: {size} bytes")
            return send_file(
                pdf_buffer,
                as_attachment=True,
                download_name='crossword.pdf',
                mimetype='application/pdf'
            )
        elif export_format == 'png':
            png_buffer = export_to_png(last_grid)
            size = len(png_buffer.getvalue())
            print(f"Sending PNG of size: {size} bytes")
            return send_file(
                png_buffer,
                as_attachment=True,
                download_name='crossword.png',
                mimetype='image/png'
            )
    except Exception as e:
        print(f"Export internal error: {e}")
        return jsonify({'error': str(e)}), 500
    
    return jsonify({'error': 'Invalid format'}), 400

if __name__ == '__main__':
    app.run(debug=True, port=5000)
