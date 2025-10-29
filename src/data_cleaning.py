import pandas as pd
from data_loading import load_data

def clean_data():
    #cleans data and saves cleaned vsc to data/cleaned_movies.csv
    #'C' indicates cleaning step

    title_basics, title_ratings = load_data()
    #TO DO: Kopyalıyor mu ref mi pass ediyor dikkat et

    #Step C1: Only keep movies
    movies = title_basics[title_basics["titleType"] == "movie"]

    #Step C2: Remove adult content
    movies = movies[movies["isAdult"] == 0]  #TO DO: Kopyalıyor mu ref mi pass ediyor dikkat et: moviesi kopyaladı mı

    #TO DO: isAdult ne kadar iptal ediyor logla

    #Step C3: Convert runtimeMinutes to numeric
    movies["runtimeMinutes"] = pd.to_numeric(movies["runtimeMinutes"], errors="coerce")

    #Step C4: Remove rows with missing values
    movies = movies.dropna(subset=["startYear", "runtimeMinutes"])

    #TO DO: .dropna ne kadar iptal ediyor logla

    #Step C5: Convert startYear to integer
    movies["startYear"] = movies["startYear"].astype(int)

    #Step C6: Keep only 'useful' columns
    movies = movies[["tconst", "primaryTitle", "startYear", "runtimeMinutes", "genres"]]
    
    #Step 7: Merge with title_ratings
    merged = pd.merge(movies, title_ratings, on="tconst")

    #Step 8: Save cleaned data
    merged.to_csv("data/cleaned_movies.csv", index=False)

    print(merged.head())

    return merged

if __name__ == "__main__":
    clean_data()