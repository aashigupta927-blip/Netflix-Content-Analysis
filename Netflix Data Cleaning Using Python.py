import pandas as pd

# Load the CSV file
file_path = input("Enter the path of your Netflix CSV file: ")
df = pd.read_csv(file_path)

print("\nOriginal Shape of Data:", df.shape)

# 1️⃣ Remove Duplicate Rows
df = df.drop_duplicates()

# 2️⃣ Remove Completely Blank Rows
df = df.dropna(how='all')

# 3️⃣ Fix Errors

# Remove extra spaces from column names
df.columns = df.columns.str.strip()

# Remove leading and trailing spaces from text columns
for col in df.select_dtypes(include='object').columns:
    df[col] = df[col].str.strip()

# Fill missing values for important columns
df['director'] = df['director'].fillna('Unknown')
df['cast'] = df['cast'].fillna('Not Available')
df['country'] = df['country'].fillna('Unknown')

# Convert date_added to datetime
df['date_added'] = pd.to_datetime(df['date_added'], errors='coerce')

# Fix duration spacing
df['duration'] = df['duration'].str.replace("  ", " ")

print("\nCleaned Shape of Data:", df.shape)

# Load CSV File
# df = pd.read_csv("C:/Users/hp/Downloads/netflix_Clean_titles.csv")
# print(df.head())

df['duration'] = df['duration'].str.extract(r'(\d+)').astype(float)
data = df[['release_year','duration']].dropna()
# print(data)





# function to categorize audience
def categorize_content(genre):

    genre = str(genre)

    if "Dramas" in genre:
        return "Drama Lover"
    
    elif "International Movies" in genre:
        return "International Movie Lover"
    
    elif "Documentaries" in genre:
        return "Documentary Lover"
    
    elif "Stand-Up Comedy" in genre:
        return "Stand-Up Comedy Lover"
    
    else:
        return "Other"

# new column create
df["Audience_Category"] = df["listed_in"].apply(categorize_content)

# category count
print("\nCategory Distribution:\n")
print(df["Audience_Category"].value_counts())


print(df)

print(df["Audience_Category"].value_counts())


download = input("\nDo you want to download the cleaned file? (yes/no): ")

if download.lower() == 'yes':
    save_path = input("Enter the full path where you want to save the cleaned file (example: C:/Users/YourName/Downloads/netflix_cleaned.csv): ")
    
    df.to_csv(save_path, index=False)
    print("\n✅ File saved successfully at:", save_path)

else:
    print("\nFile not saved.")