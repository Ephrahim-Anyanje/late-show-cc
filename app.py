from flask import Flask, request, jsonify
from models import db, Episode, Guest, Appearance
from flask_migrate import Migrate

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lateshow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/episodes', methods=['GET'])
def get_episodes():
    episodes = Episode.query.all()
    return jsonify([episode.to_dict() for episode in episodes])

@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode(id):
    episode = Episode.query.get(id)
    if episode:
        appearances = []
        for appearance in episode.appearances:
            appearances.append({
                'id': appearance.id,
                'episode_id': appearance.episode_id,
                'guest_id': appearance.guest_id,
                'rating': appearance.rating,
                'guest': appearance.guest.to_dict()
            })
        return jsonify({
            'id': episode.id,
            'date': episode.date,
            'number': episode.number,
            'appearances': appearances
        })
    else:
        return jsonify({'error': 'Episode not found'}), 404

@app.route('/guests', methods=['GET'])
def get_guests():
    guests = Guest.query.all()
    return jsonify([guest.to_dict() for guest in guests])

@app.route('/appearances', methods=['POST'])
def create_appearance():
    data = request.get_json()
    try:
        appearance = Appearance(
            rating=data['rating'],
            episode_id=data['episode_id'],
            guest_id=data['guest_id']
        )
        db.session.add(appearance)
        db.session.commit()
        return jsonify(appearance.to_dict()), 201
    except ValueError as e:
        return jsonify({'errors': [str(e)]}), 400
    except Exception as e:
        return jsonify({'errors': ['Invalid data']}), 400

if __name__ == '__main__':
    app.run(debug=True)
