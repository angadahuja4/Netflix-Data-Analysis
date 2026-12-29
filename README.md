# Netflix Data Analysis

## Project Overview
This project explores the Netflix Movies and TV Shows dataset to understand content distribution, country-wise contributions, release-year trends, genres, and movie durations.

The goal is to analyse the data, discover meaningful patterns, and communicate insights through visualisations.

## Tools & Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## Dataset
Netflix Movies and TV Shows dataset from Kaggle.

[Dataset Link](https://www.kaggle.com/datasets/shivamb/netflix-shows)

- Total records: 8,807
- Total columns: 12

## Analysis Performed
1. Data cleaning and handling missing values.
2. Movies vs TV Shows distribution.
3. Top 10 countries by Netflix title count.
4. Content distribution by release year.
5. Most common content ratings.
6. Analysis of directors and genres.
7. Longest movies.
8. Average movie duration.
9. Visualisation of trends and relationships.

## Key Findings
- Movies account for approximately 69.62% of the dataset.
- TV Shows account for approximately 30.38%.
- The United States has the highest number of title-country associations (3,690).
- 2018 has the highest number of titles by release year (1,147).
- International Movies is the most frequent genre category (2,752 associations).
- The average movie duration is approximately 99.58 minutes.
- Movie duration and release year have a weak negative correlation (approximately -0.21).

## Visualisations

### Movies vs TV Shows
![Movies vs TV Shows](images/content_types.png)

About 70% of the titles are movies and 30% are TV shows.

### Top 10 Countries
![Top 10 countries](images/top_countries.png)

The United States leads by far, appearing on 3,690 titles.

### Release Years
![Release years](images/release_years.png)

2018 has the most titles of any release year, with 1,147.

### Top 10 Genres
![Top 10 genres](images/top_genres.png)

International Movies is the most common genre, with 2,752 titles.

### Movie Duration
| Histogram | Boxplot |
|---|---|
| ![Histogram](images/duration_histogram.png) | ![Boxplot](images/duration_boxplot.png) |

Most movies are roughly 80 to 120 minutes long.
There are many outliers, both very short and very long movies.

### Correlation Heatmap
![Correlation heatmap](images/correlation_heatmap.png)

Newer movies tend to be slightly shorter, but the link is weak (correlation of about -0.21).

## What I Learned
- Working with Pandas and NumPy.
- Cleaning and exploring real-world datasets.
- Using Matplotlib and Seaborn for data visualisation.
- Interpreting statistical relationships.
- Extracting insights from data.

## How to Run
1. Clone or download this repository.
2. Install the required libraries:
   `pip install -r requirements.txt`
3. Place `netflix_titles.csv` in the project folder.
4. Run:
   `python analysis.py`

## Future Improvements
- Perform deeper analysis of content trends.
- Explore viewer ratings and popularity if suitable data becomes available.
- Build predictive models using machine learning.
