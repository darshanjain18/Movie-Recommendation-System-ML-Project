from flask import Flask, render_template, request, jsonify
from flask_cors import CORS  # <-- 1. Import CORS
import pandas as pd
import numpy as np
from movico import search, find_similar_movies
from pyngrok import ngrok, conf

app = Flask(__name__)
# <-- 2. Initialize CORS to allow browser requests
CORS(app) 

@app.route('/')
def home():
    return render_template('index.html') 

@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        # <-- 3. Better error checking
        data = request.get_json()
        if not data or 'movie_name' not in data:
            return jsonify({'status': 'error', 'error': 'Missing "movie_name" in request body.'}), 400

        movie_name = data['movie_name'].strip() # Clean up any extra spaces
        if not movie_name:
            return jsonify({'status': 'error', 'error': 'Movie name cannot be empty.'}), 400
        
        # --- Your logic ---
        results = search(movie_name)
        if results.empty:
            return jsonify({'status': 'error', 'error': f'Movie "{movie_name}" not found in the database.'}), 404
        
        best_match_id = results.iloc[0]["movieId"]
        best_match_title = results.iloc[0]["title"]
        recs_df = find_similar_movies(best_match_id)
        recommendations_list = recs_df["title"].tolist()
        
        return jsonify({
            'status': 'success',
            'input_movie': best_match_title,
            'suggestions': recommendations_list
        })
        
    except Exception as e:
        # <-- 4. Better server-side logging for debugging
        app.logger.error(f"An unexpected error occurred: {str(e)}") 
        return jsonify({'status': 'error', 'error': 'An internal server error occurred.'}), 500

if __name__ == '__main__':
    conf.get_default().ngrok_path = "C:\\ngrok\\ngrok.exe"
    
    public_url = ngrok.connect(5000)
    print("==================================================================")
    print(f"✅ Your app is live! Access it at:")
    print(f"   {public_url}")
    print("==================================================================")
    
    # <-- 5. Added debug=True but with use_reloader=False (best for ngrok)
    app.run(port=5000, debug=True, use_reloader=False)