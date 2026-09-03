from flask import Flask, request, jsonify
from flask_cors import CORS
import ai_model

app = Flask(__name__)
CORS(app)

@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        data = request.get_json()
        height = data['height']
        weight = data['weight']
        chest = data.get('chest', 0)
        activity = data['activity']
        climate = data['climate']
        lang = data.get('lang', 'ar')
        garment = data.get('garment', 'any')

        size = ai_model.predict_size(height, weight, chest)
        fabric = ai_model.predict_fabric(activity, climate, lang)
        design = ai_model.predict_design(activity, lang, garment)
        advice = ai_model.get_advice(activity, climate, lang)

        return jsonify({
            'size': size,
            'fabric': fabric,
            'design': design,
            'advice': advice
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)