# what_to_watch/opinions_app.py

from datetime import datetime
from flask import Flask, render_template
from flask_sqlalchemy import SQLAlchemy
from random import randrange

app = Flask(__name__)
app.json.ensure_ascii = False

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///db.sqlite3'
db = SQLAlchemy(app)


class Opinion(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(128), nullable=False)
    text = db.Column(db.Text, unique=True, nullable=False)
    source = db.Column(db.String(256))
    timestamp = db.Column(db.DateTime, index=True, default=datetime.utcnow)


@app.route('/')
def index_view():
    quantity = Opinion.query.count()
    if not quantity:
        return 'Пока что нет ни одного мнения о фильме. Добавьте его!'
    offset_value = randrange(quantity)
    print('offset=', offset_value)
    opinion = Opinion.query.offset(offset_value).first()

    return render_template('index.html', opinion=opinion)


@app.route('/add')
def add_opinion_view():
    return 'Страница в разработке'


if __name__ == '__main__':
    app.run()
