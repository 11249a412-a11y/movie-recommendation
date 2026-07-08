# Movie Recommendation System

movies = {
    "Action": [
        "John Wick",
        "Avengers: Endgame",
        "Mad Max: Fury Road",
        "The Dark Knight",
        "Mission Impossible"
    ],
    "Comedy": [
        "3 Idiots",
        "The Mask",
        "Home Alone",
        "Jumanji",
        "Free Guy"
    ],
    "Horror": [
        "The Conjuring",
        "Insidious",
        "Annabelle",
        "The Nun",
        "IT"
    ],
    "Romance": [
        "Titanic",
        "The Notebook",
        "La La Land",
        "Me Before You",
        "A Walk to Remember"
    ],
    "Sci-Fi": [
        "Interstellar",
        "Inception",
        "The Matrix",
        "Avatar",
        "The Martian"
    ]
}

print("=" * 40)
print("🎬 Movie Recommendation System")
print("=" * 40)

print("\nAvailable Genres:")
for genre in movies:
    print("-", genre)

choice = input("\nEnter your favorite genre: ").title()

if choice in movies:
    print(f"\nRecommended {choice} Movies:")
    for i, movie in enumerate(movies[choice], start=1):
        print(f"{i}. {movie}")
else:
    print("\nSorry! Genre not found.")