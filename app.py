from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_movie, get_all_movies, delete_movie
from datetime import datetime

app = Flask(__name__)

# Initialize DB on startup
init_db()

@app.route('/')
def index():
    movies = get_all_movies()
    total_watched = len(movies)
    return render_template('index.html', movies=movies, total_watched=total_watched)

@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        title = request.form['title']
        rating = int(request.form['rating'])
        review = request.form['review']
        date_str = request.form['date_watched']
        
        # Convert string date to object if needed for logic, but sqlite stores as string/date usually
        # For simplicity passing the string straight to DB which expects DATE (ISO8601 string works best safely)
        
        add_movie(title, rating, review, date_str)
        return redirect(url_for('index'))
    return render_template('add_movie.html')

@app.route('/delete/<int:movie_id>')
def delete(movie_id):
    delete_movie(movie_id)
    return redirect(url_for('index'))

if __name__ == '__main__':
    app.run(debug=True)
