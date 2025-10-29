import pandas as pd

def load_data():
    #Loads TSV files as pandas DataFrames
    title_basics = pd.read_csv("data/title.basics.tsv", sep="\t",na_values="\\N")
    title_ratings = pd.read_csv("data/title.ratings.tsv", sep="\t",na_values="\\N")
    return title_basics, title_ratings

if __name__ == "__main__":
    basics, ratings = load_data()
    