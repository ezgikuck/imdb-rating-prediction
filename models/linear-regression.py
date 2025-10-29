import pandas as pd

#Loading IMDb data
title_basics = pd.read_csv("data/title.basics.tsv", sep="\t", na_values="\\N") 
title_ratings = pd.read_csv("data/title.ratings.tsv", sep="\t", na_values="\\N")

#print("\nTitle Basics Info")
print(title_basics.head(10))

#print("\nTitle Ratings Info")
#print(title_ratings.info())
