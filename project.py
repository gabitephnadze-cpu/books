from flask import Flask, Response, jsonify

app = Flask(__name__)

quiz_data = {
    "geography": [
        {
            "question": "What is the capital of France?",
            "choices": ["Paris", "Rome", "Madrid"],
            "answer": "Paris"
        },
        {
            "question": "Which continent is Brazil in?",
            "choices": ["Asia", "South America", "Europe"],
            "answer": "South America"
        },
        {
            "question": "What ocean borders Japan?",
            "choices": ["Atlantic", "Pacific", "Indian"],
            "answer": "Pacific"
        }
    ],
    "history": [
        {
            "question": "Who was the first president of the United States?",
            "choices": ["George Washington", "Abraham Lincoln", "Thomas Jefferson"],
            "answer": "George Washington"
        },
        {
            "question": "In which year did World War II end?",
            "choices": ["1945", "1939", "1918"],
            "answer": "1945"
        },
        {
            "question": "What ancient civilization built the pyramids?",
            "choices": ["Romans", "Greeks", "Egyptians"],
            "answer": "Egyptians"
        }
    ],
    "football": [
        {
            "question": "Which country won the 2018 FIFA World Cup?",
            "choices": ["Brazil", "France", "Germany"],
            "answer": "France"
        },
        {
            "question": "Who has the most Ballon d'Or awards?",
            "choices": ["Messi", "Ronaldo", "Modric"],
            "answer": "Messi"
        },
        {
            "question": "Which club does Mohamed Salah play for?",
            "choices": ["Liverpool", "Real Madrid", "PSG"],
            "answer": "Liverpool"
        }
    ],
    "music": [
        {
            "question": "Who is known as the King of Pop?",
            "choices": ["Michael Jackson", "Elvis Presley", "Prince"],
            "answer": "Michael Jackson"
        },
        {
            "question": "Which band released the song 'Hey Jude'?",
            "choices": ["The Beatles", "Queen", "Pink Floyd"],
            "answer": "The Beatles"
        },
        {
            "question": "Which instrument has 88 keys?",
            "choices": ["Piano", "Guitar", "Violin"],
            "answer": "Piano"
        }
    ]
}

@app.route('/')
def home():
    html = """
    <h1>Welcome to the Quiz API</h1>
    <p>Use the following endpoints to get the quiz questions: </p>
    <ul>
        <li>/quiz/geography</li>
        <li>/quiz/history</li>
        <li>/quiz/football</li>
        <li>/quiz/music</li>
    </ul>
    <p>Example: <a href='/quiz/history'>/quiz/history</a></p>
    """
    return Response(html, mimetype='text/html')

@app.route('/quiz/<category>')
def get_quiz(category):
    category = category.lower()
    if category in quiz_data:
        return jsonify(quiz_data[category])
    else:
        return jsonify({'error': 'Category not found'}) 

if __name__ == '__main__':
    app.run(debug=True)