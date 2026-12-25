import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('netflix_titles.csv')
#print(df.head(10))
#print(df.shape)
#print(df.columns)
#print(df.describe())
#df.info()  # Already prints the info. So no need to use print() function
#print(df.shape[1])  # number of columns..
#print(df.shape[0])  # print no of rows
#print(df['title'].head(10))


#print(df.isnull().sum())
#print("Total duplicates:", df.duplicated().sum()) # This will count total duplicate rows
#print(df.dtypes)

df_clean = df.copy()
df_clean['director'] = df_clean['director'].fillna('Unknown') 
#print(df_clean['director'].isnull().sum())
df_clean['cast'] = df_clean['cast'].fillna('Unknown')
df_clean['country'] = df_clean['country'].fillna('Unknown')
df_clean['rating'] = df_clean['rating'].fillna('Unknown')
#print(df_clean['cast'].isnull().sum())
#print(df_clean['country'].isnull().sum())
#print(df_clean['rating'].isnull().sum())
#print(df_clean['date_added'].isnull().sum())
#print(df_clean['duration'].isnull().sum())
#print(df_clean['release_year'].value_counts().head(10)) # Top 10 yrs most watched

#print(df_clean[df_clean['date_added'].isnull()][['title', 'type', 'release_year', 'date_added']])
#print(df_clean[df_clean['duration'].isnull()][['title', 'type', 'duration']])

df_clean['date_added'] = df_clean['date_added'].fillna('Unknown')
df_clean['duration'] = df_clean['duration'].fillna('Unknown')
#print(df_clean.isnull().sum())

#print(df_clean[df_clean['type'] == "Movie"].count()) # This will give u count of every column where type is movie
#print(len(df_clean[df_clean['type'] == "Movie"])) # This will give u count of rows where type is movie
#print(df_clean['type'].value_counts()) # This will give same o/p as above line.

per1 = len(df_clean[df_clean['type'] == "Movie"])/len(df_clean)*100
per2 = len(df_clean[df_clean['type'] == "TV Show"])/len(df_clean)*100
#print(per1)
#print(per2)

#print(df_clean['country'].value_counts().head(10)) # This will give top 10 countries with most content on netflix

countries = df_clean['country'].str.split(',').explode() # seperates countries wherever comma appears and explode() means  converts lists of countries into seperate rows.
countries = countries.str.strip() # removes unnecessary spaces
countries = countries[countries != 'Unknown'] 
#print(countries.value_counts().head(10))

#print(df_clean['release_year'].value_counts().head(10))  # years had the highest number of releases on netflix
#print(df_clean['rating'].value_counts().head(10)) # content ratings that are common in netflix

#print(df_clean['director'].value_counts().head(10)) # directors with the highest number of content on netflix counting unknown also

directors = df_clean[df_clean['director'] != "Unknown"] # removing unknown directors
#print(directors['director'].value_counts().head(10)) # directors with the highest number of content on netflix excluding unknown
directors = directors['director'].str.split(',').explode()
directors = directors.str.strip() 
#print(directors.value_counts().head(10)) # counting multiple directors for a single content and giving the top 10 directors with highest content on netflix

categories = df_clean['listed_in'].str.split(',').explode()
categories = categories.str.strip()
#print(categories.value_counts().head(10))

 # 10 longest movie in the dataset
movies = df_clean[df_clean['type'] == 'Movie'].copy() # Select only movies

movies['duration_num'] = pd.to_numeric(   # coverts the extracted values to numerical data
    movies['duration'].str.extract(r'(\d+)')[0],  # .str -> allows us to perform text operstions , .extract() ->extracts matching pattern , \d+ -> means one or more digits , r'(\d+)'-> captures the number.
    errors='coerce'  # coerce will convert any non-numeric values to NaN
)

movies_sorted = movies.sort_values(
    by='duration_num',
    ascending=False  # largest to smallest
)

#print(movies_sorted[['title', 'duration_num']].head(10))

avg = movies['duration_num'].mean() #avg duration of movies in the dataset
#print(avg)
recent_movies = movies[movies['release_year'] > 2015]

#  print(recent_movies['duration_num'].mean())

# Adding bar chart 

#counts = df_clean['type'].value_counts()    
#print(counts)
#sns.countplot(data=df_clean , x='type', palette=['orange' , 'blue']) # u can use counts or sns. Both will give ame o/p.
#plt.bar(counts.index , counts.values)
#plt.title("Netflix Content Distribution")
#plt.xlabel("Content type")
#plt.ylabel("Number of Titles")
#plt.show() 

#bars = plt.bar(counts.index, counts.values)  # .index represents the categories and .values represents their counts.
#plt.bar_label(bars)

# create top 10 countries horizontal bar chart

#plt.title('Top 10 Countries by Netflix title Count')
#plt.xlabel('Number of Netfix Titles')
#plt.ylabel('Country')

#countries = df_clean['country'].str.split(',').explode()
#countries = countries.str.strip()
#countries = countries[countries != 'Unknown']
#top_10 = countries.value_counts().head(10)
#sns.barplot(x=top_10.values , y=top_10.index) # You can use matplotlib or seaborn to plot the graph.
#plt.barh(countries.value_counts().head(10).index, countries.value_counts().head(10).values)
#plt.show()

# create linechart for content released over the years

#year_data = df_clean[df_clean['release_year'] >= 1990]

# Movies
#movies_year = year_data[year_data['type'] == 'Movie']
#movie_counts = movies_year['release_year'].value_counts().sort_index()

# TV Shows
#tv_year = year_data[year_data['type'] == 'TV Show']
#tv_counts = tv_year['release_year'].value_counts().sort_index()

 #Plot
#plt.figure(figsize=(12, 5))
#plt.plot(movie_counts.index, movie_counts.values, marker='o', label='Movies')
#plt.plot(tv_counts.index, tv_counts.values,marker='s', label='TV Shows')
#plt.title('Movies vs TV Shows by Release Year')
#plt.xlabel('Release Year')
#plt.ylabel('Number of Titles')
#plt.legend()
#plt.show()


#data = movies['duration_num'].dropna()

#plt.figure(figsize =(10,5))
#sns.set_style('darkgrid')
#plt.hist(data , bins = 20)
#
#plt.title('Distribution of Movie Durations')
#plt.xlabel('Duration(in mins)')
#plt.ylabel('Number of Movies')

#plt.show()




#genres = df_clean['listed_in'].str.split(',').explode()
#genres = genres.str.strip()
#top_genres = genres.value_counts().head(10)


#plt.figure(figsize=(10,5))
#sns.barplot(x=top_genres.values , y=top_genres.index)

#plt.title('Top 10 Netflix Genres')
#plt.xlabel('Number of titles')
#plt.ylabel('Genre')
#plt.tight_layout() # In horizontal bar, u can use this to see the label of y-axis

#plt.show()


#data = movies['duration_num'].dropna()

#plt.figure(figsize =(6,7))
#sns.set_style('darkgrid')
#sns.boxplot(y=data)
#plt.title('Distribution of Movie Durations')
#plt.ylabel('Duration(in mins)')

#plt.show()

#correlation = movies[['release_year', 'duration_num']].corr()
#sns.heatmap(correlation , annot = True , cmap ='coolwarm')
#plt.title('Correlation Heatmap')

#plt.show()



