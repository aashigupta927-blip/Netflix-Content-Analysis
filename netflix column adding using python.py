import pandas as pd
from datetime import datetime

df = pd.read_csv("C:/Users/hp/Downloads/Netflix_Data_Clean_File.csv")

# current_year = datetime.now().year

# df['content_age'] = current_year - df['release_year']
# # print(df)

# def genre_category(genre):
#     if 'Drama' in genre:
#         return 'Drama'
#     elif 'Kids' in genre:
#         return 'Kids'
#     elif 'Documentary' in genre:
#         return 'Documentary'
#     elif 'Comedy' in genre:
#         return 'Entertainment'
#     else:
#         return 'Other'

# df['genre_category'] = df['listed_in'].apply(genre_category)
# # print(df)

# def duration_category(duration):

#     if pd.isna(duration):
#         return 'Unknown'

#     duration = str(duration)

#     if 'min' in duration:
#         minutes = int(duration.split()[0])

#         if minutes < 60:
#             return 'Short'
#         elif minutes <= 120:
#             return 'Medium'
#         else:
#             return 'Long'

#     elif 'Season' in duration:
#         return 'Series'

#     else:
#         return 'Other'
# # print(df)

# df.to_csv("C:/Users/hp/Downloads/Netflix_Data_Clean_File.csv", index=False)
# print("Successfully added column")

# import pandas as pd
# from sklearn.preprocessing import LabelEncoder
# from sklearn.cluster import KMeans

# # Dataset load
# df = pd.read_csv("C:/Users/hp/Downloads/Netflix_Data_Clean_File.csv")

# # Encoder object
# le = LabelEncoder()

# # Categorical columns encode
# df['genre_encoded'] = le.fit_transform(df['genre_category'])
# df['type_encoded'] = le.fit_transform(df['type'])
# df['audience_encoded'] = le.fit_transform(df['Audience_Category'])

# # Clustering ke liye features
# X = df[['genre_encoded','type_encoded','audience_encoded','content_age']]

# # KMeans Model
# kmeans = KMeans(n_clusters=3, random_state=42)

# # Cluster prediction
# df['cluster'] = kmeans.fit_predict(X)

# # Result check
# print(df[['title','genre_category','Audience_Category','cluster']].head())


# import pandas as pd


# Function to categorize audience based on rating
import pandas as pd

import pandas as pd

# Load dataset
df = pd.read_csv(r"C:\Users\hp\Downloads\Netflix_Clustered_Data.csv")

def categorize_audience(rating):
    if pd.isna(rating):
        return "Unknown"
    elif rating in ['TV-Y', 'TV-Y7', 'G']:
        return 'Kids'
    elif rating in ['PG', 'TV-G', 'TV-PG']:
        return 'Family'
    else:
        return 'Adult'

df['Audience_Category'] = df['rating'].apply(categorize_audience)

# Save file
df.to_csv(r"C:\Users\hp\Downloads\Netflix data 27.csv", index=False)

print("File successfully saved in Downloads folder")
# # Clustered data save
# df.to_csv("C:/Users/hp/Downloads/Netflix_Clustered_Data.csv", index=False)

# df.to_csv("C:/Users/hp/Downloads/Netflix_Updated_File27.csv", index=False)
# print("File saved successfully")
