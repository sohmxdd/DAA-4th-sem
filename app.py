from flask import Flask, render_template, request, jsonify
from algorithms.dijkstra import dijkstra

app = Flask(__name__)

# GRAPH DEFINITION: Adjacency list of Indian cities with distances in km
# Each city maps to a list of (neighbor_city, distance) tuples
GRAPH = {
    'Delhi': [
        ('Noida', 25),
        ('Gurgaon', 30),
        ('Jaipur', 250),
        ('Bijnor', 80)
    ],
    'Noida': [
        ('Delhi', 25),
        ('Meerut', 60),
        ('Gurgaon', 35)
    ],
    'Gurgaon': [
        ('Delhi', 30),
        ('Noida', 35),
        ('Jaipur', 240)
    ],
    'Jaipur': [
        ('Delhi', 250),
        ('Gurgaon', 240),
        ('Agra', 240)
    ],
    'Agra': [
        ('Jaipur', 240),
        ('Mathura', 60),
        ('Lucknow', 380)
    ],
    'Mathura': [
        ('Agra', 60),
        ('Lucknow', 340),
        ('Panipat', 180)
    ],
    'Lucknow': [
        ('Agra', 380),
        ('Mathura', 340),
        ('Panipat', 450)
    ],
    'Bijnor': [
        ('Delhi', 80),
        ('Meerut', 40),
        ('Panipat', 120)
    ],
    'Meerut': [
        ('Noida', 60),
        ('Bijnor', 40),
        ('Panipat', 100)
    ],
    'Panipat': [
        ('Mathura', 180),
        ('Bijnor', 120),
        ('Meerut', 100),
        ('Lucknow', 450)
    ]
}

# Store the list of all cities for frontend dropdown
CITIES = sorted(list(GRAPH.keys()))

@app.route('/')
def home():
    """Render home page with city selection"""
    return render_template('index.html', cities=CITIES)

@app.route('/result')
def result():
    """Render result page"""
    return render_template('result.html')

@app.route('/find-route', methods=['POST'])
def find_route():
    """
    API endpoint to find shortest route between two cities
    
    Expected JSON: {"source": "Delhi", "destination": "Agra"}
    Returns JSON: {
        "status": "success" | "error",
        "path": [...],
        "distance": number,
        "cities_visited": number,
        "message": "error message if applicable"
    }
    """
    try:
        # Parse JSON request
        data = request.get_json()
        source = data.get('source', '').strip()
        destination = data.get('destination', '').strip()
        
        # Validation
        if not source or not destination:
            return jsonify({
                'status': 'error',
                'message': 'Please select both source and destination cities'
            }), 400
        
        if source not in GRAPH or destination not in GRAPH:
            return jsonify({
                'status': 'error',
                'message': 'Invalid city selected'
            }), 400
        
        if source == destination:
            return jsonify({
                'status': 'success',
                'path': [source],
                'distance': 0,
                'cities_visited': 1,
                'message': 'Source and destination are the same'
            }), 200
        
        # Run Dijkstra algorithm
        path, distance = dijkstra(GRAPH, source, destination)
        
        # Check if path was found
        if not path or distance == -1:
            return jsonify({
                'status': 'error',
                'message': f'No route found between {source} and {destination}'
            }), 404
        
        # Return successful result
        return jsonify({
            'status': 'success',
            'path': path,
            'distance': distance,
            'cities_visited': len(path),
            'message': 'Route found successfully'
        }), 200
    
    except Exception as e:
        return jsonify({
            'status': 'error',
            'message': f'Server error: {str(e)}'
        }), 500

if __name__ == '__main__':
    # Run Flask development server
    # Visit http://localhost:5000 in browser
    print("Starting Smart Route Finder...")
    print("Visit: http://localhost:5000")
    app.run(debug=True, host='localhost', port=5000)
