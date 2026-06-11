import pandas as pd

movies = pd.read_csv("movies.csv")

movie_name = input("Enter a movie name: ")

selected_movie = movies[movies["Movie"] == movie_name]

if selected_movie.empty:
    print("Movie not found!")
else:
    genre = selected_movie.iloc[0]["Genre"]

    recommendations = movies[movies["Genre"] == genre]

    recommendations = recommendations[
        recommendations["Movie"] != movie_name
    ]

    print("\nRecommended Movies:\n")
    print(recommendations[["Movie", "Genre"]])