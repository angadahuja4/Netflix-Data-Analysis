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
The project includes charts such as:
- Movies vs TV Shows distribution.
- Top 10 countries.
- Top 10 genres.
- Release-year trends.
- Movie duration histogram.
- Movie duration boxplot.
- Correlation heatmap.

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
