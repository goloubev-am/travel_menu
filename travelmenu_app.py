from flask import Flask, render_template, request, jsonify, session
from database import init_db, db, Interview, Recommendation
from recommendations import generate_recommendations
import json

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///travel_recommendations.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

init_db(app)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/interview')
def interview():
    return render_template('interview.html')

@app.route('/submit_interview', methods=['POST'])
def submit_interview():
    try:
        data = request.get_json()
        
        # Сохраняем ответы в сессии
        session['interview_answers'] = data
        
        # Сохраняем в базу данных
        interview = Interview(
            destination=data.get('destination', ''),
            travel_type=data.get('travel_type', ''),
            duration=data.get('duration', ''),
            budget=data.get('budget', ''),
            season=data.get('season', ''),
            activities=json.dumps(data.get('activities', [])),
            special_needs=json.dumps(data.get('special_needs', []))
        )
        
        db.session.add(interview)
        db.session.commit()
        
        # Генерируем рекомендации
        recommendations = generate_recommendations(data)
        
        # Сохраняем рекомендации
        for rec in recommendations:
            recommendation = Recommendation(
                interview_id=interview.id,
                category=rec['category'],
                product=rec['product'],
                description=rec['description'],
                reason=rec['reason'],
                priority=rec['priority']
            )
            db.session.add(recommendation)
        
        db.session.commit()
        
        return jsonify({
            'success': True,
            'interview_id': interview.id,
            'recommendations': recommendations
        })
        
    except Exception as e:
        return jsonify({'success': False, 'error': str(e)})

@app.route('/results/<int:interview_id>')
def results(interview_id):
    interview = Interview.query.get_or_404(interview_id)
    recommendations = Recommendation.query.filter_by(
        interview_id=interview_id
    ).order_by(Recommendation.priority).all()
    
    return render_template('results.html', 
                         interview=interview,
                         recommendations=recommendations)

@app.route('/api/recommendations', methods=['POST'])
def api_recommendations():
    try:
        data = request.get_json()
        recommendations = generate_recommendations(data)
        return jsonify({'recommendations': recommendations})
    except Exception as e:
        return jsonify({'error': str(e)}), 400

if __name__ == '__main__':
    app.run(debug=True)