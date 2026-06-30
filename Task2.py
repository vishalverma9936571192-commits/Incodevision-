 Simple Movie Recommendation System

# Movie dataset (movie name : genres)
movies = {
    "Avengers": ["Action", "Superhero", "Sci-Fi"],
    "Iron Man": ["Action", "Superhero", "Sci-Fi"],
    "Captain America": ["Action", "Superhero"],
    "Thor": ["Action", "Fantasy", "Superhero"],
    "Batman": ["Action", "Crime", "Superhero"],
    "Superman": ["Action", "Superhero", "Sci-Fi"],
    "Interstellar": ["Sci-Fi", "Drama"],
    "Inception": ["Sci-Fi", "Thriller"],
    "Titanic": ["Romance", "Drama"],
    "Notebook": ["Romance", "Drama"]
}

def recommend_movie(movie_name):
    if movie_name not in movies:
        print("Movie not found in database.")
        return

    selected_genres = movies[movie_name]
    similarity_scores = {}

    for movie, genres in movies.items():
        if movie != movie_name:
            # Count common genres
            common_genres = len(set(selected_genres) & set(genres))
            similarity_scores[movie] = common_genres

    # Sort movies by similarity score
    recommended = sorted(similarity_scores.items(),
                         key=lambda x: x[1],
                         reverse=True)

    print(f"\nMovies similar to '{movie_name}':")
    for movie, score in recommended[:3]:
        if score > 0:
            print("-", movie)

# User input
print("Available Movies:")
for movie in movies:
    print("-", movie)

user_movie = input("\nEnter a movie name: ")
recommend_movie(user_movie)
