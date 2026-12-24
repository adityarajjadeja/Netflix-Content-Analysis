# 🎬 Netflix Content Analysis & Business Intelligence Dashboard

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas" />
  <img src="https://img.shields.io/badge/Plotly-Visualization-3F4F75?logo=plotly" />
  <img src="https://img.shields.io/badge/Streamlit-Dashboard-FF4B4B?logo=streamlit&logoColor=white" />
  <img src="https://img.shields.io/badge/Project-Portfolio%20Ready-success" />
</p>

<p align="center">
  <b>An end-to-end data analytics project exploring Netflix's global content catalogue through data cleaning, exploratory data analysis, business intelligence and interactive visualization.</b>
</p>

<p align="center">
  <a href="#-overview">Overview</a> •
  <a href="#-objectives">Objectives</a> •
  <a href="#-features">Features</a> •
  <a href="#-dashboard-preview">Dashboard</a> •
  <a href="#-technologies">Technologies</a> •
  <a href="#-installation">Installation</a>
</p>

---

## 📌 Overview

Netflix is one of the world's leading entertainment streaming platforms, offering a wide variety of movies and television shows across different countries and genres.

This project analyzes Netflix's content catalogue to discover meaningful patterns, trends and insights using Python and data analytics techniques.

The project includes data cleaning, exploratory data analysis (EDA), statistical analysis and an interactive Streamlit Business Intelligence Dashboard.

The goal is to transform raw Netflix catalogue data into meaningful business insights through data visualization and analytical storytelling.

## 🎯 Project Objectives

- Analyze the distribution of Movies and TV Shows.
- Identify the most common content genres.
- Explore Netflix content across different countries.
- Understand content addition and release trends.
- Analyze movie duration patterns.
- Investigate TV show season distributions.
- Examine content ratings and classifications.
- Develop an interactive business intelligence dashboard.
- Communicate analytical findings through visualizations.

## ✨ Key Features

| Feature | Description |
|---|---|
| Content Analysis | Movies vs TV Shows distribution |
| Country Analysis | Geographical distribution of content |
| Genre Analysis | Explore popular content categories |
| Release Trends | Analyze content releases over time |
| Ratings Analysis | Explore Netflix content classifications |
| Movie Duration | Analyze movie running times |
| TV Show Seasons | Analyze season distributions |
| Interactive Dashboard | Explore insights using Streamlit |

## 📊 Dashboard Preview

The project includes an interactive Netflix-inspired dashboard developed using Streamlit and Plotly.

🎬 Netflix Business Intelligence Dashboard

<p align="center">
  <img src="https://raw.githubusercontent.com/adityarajjadeja/Netflix-Content-Analysis/main/images/dashboard_overview.jpeg" alt="Netflix Dashboard Overview" width="100%">
</p>

<p align="center">
  <i>Interactive Netflix Business Intelligence Dashboard</i>
</p>

### Dashboard Components

- KPI metrics and content overview.
- Movies and TV Shows comparison.
- Genre distribution charts.
- Country-wise content analysis.
- Content release trends.
- Ratings distribution.
- Movie duration analysis.
- TV show season analysis.

## 🔍 Exploratory Data Analysis

The EDA process explores different dimensions of the Netflix dataset.

### 1. Content Distribution

Compare Movies and TV Shows to understand the composition of Netflix's catalogue.

### 2. Country Analysis

Investigate the geographical distribution of Netflix content and identify countries contributing to the catalogue.

### 3. Genre Analysis

Explore genre combinations and identify frequently represented content categories.

### 4. Release Trend Analysis

Analyze how Netflix's content catalogue has evolved across different release years.

### 5. Movie Duration Analysis

Study movie running times and identify duration patterns.

### 6. TV Show Seasons Analysis

Explore the distribution of TV shows based on the number of seasons.

### 7. Ratings Analysis

Understand how Netflix content is distributed across different audience rating categories.

## 🛠️ Technologies Used

| Technology | Application |
|---|---|
| Python | Core programming |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Plotly | Interactive charts |
| Streamlit | Interactive dashboard |
| Jupyter Notebook | Data analysis and experimentation |
| Git & GitHub | Version control and project hosting |

## 📸 Project Analysis Screenshots

1. Netflix Content Analysis

<p align="center">   <img src="https://raw.githubusercontent.com/adityarajjadeja/Netflix-Content-Analysis/main/images/content_analysis.jpeg" alt="Netflix Content Analysis" width="100%"> </p>

2. Netflix Genre Analysis

<p align="center">   <img src="https://raw.githubusercontent.com/adityarajjadeja/Netflix-Content-Analysis/main/images/genre_analysis.jpeg" alt="Netflix Genre Analysis" width="100%"> </p>

3. Movies vs TV Shows Distribution

<p align="center">
  <img src="https://raw.githubusercontent.com/adityarajjadeja/Netflix-Content-Analysis/main/images/Movies%20vs%20TV%20Shows%20Distribution.jpeg" alt="Movies vs TV Shows Distribution" width="100%">
</p>


## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Netflix Dataset] --> B[Data Loading]
    B --> C[Data Cleaning]
    C --> D[Data Preprocessing]
    D --> E[Exploratory Data Analysis]
    E --> F[Statistical Analysis]
    F --> G[Data Visualization]
    G --> H[Streamlit Dashboard]
    H --> I[Business Insights]
```

## 📁 Project Structure

```text
Netflix-Content-Analysis/
│
├── data/
│   ├── raw/
│   │   └── netflix_titles.csv
│   │
│   └── processed/
│       └── netflix_cleaned.csv
│
├── notebooks/
│   ├── 02_data_cleaning.ipynb
│   └── 03_exploratory_data_analysis.ipynb
│
├── dashboard/
│   └── app.py
│
├── images/
│   ├── dashboard_overview.png
│   ├── content_analysis.png
│   └── genre_analysis.png
│
├── README.md
├── requirements.txt
└── .gitignore
```

*Note: Update the folder structure if your actual filenames differ.*

## ⚙️ Installation

Follow these steps to run the project locally.

### 1. Clone the repository

```bash
git clone https://github.com/adityarajjadeja/Netflix-Content-Analysis
```

### 2. Navigate to the project directory

```bash
cd Netflix-Content-Analysis
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the Streamlit dashboard

```bash
streamlit run dashboard/app.py
```

The dashboard should open in your browser.

## 📈 Business Insights

This project aims to uncover insights such as:

- The balance between Movies and TV Shows.
- Differences in content distribution across countries.
- Frequently represented genres.
- Changes in content release patterns.
- Typical movie duration patterns.
- Distribution of TV shows by season count.
- Content rating patterns.

*Actual quantified findings will be added after validating the completed EDA results.*

## 🚀 Future Improvements

Potential improvements include:

- Develop a content recommendation system.
- Apply machine learning techniques for content analysis.
- Add advanced geographical visualizations.
- Integrate additional datasets for richer insights.
- Develop automated data update pipelines.
- Deploy the dashboard publicly.

## 🎓 Skills Demonstrated

Through this project, the following practical skills are demonstrated:

- Python programming.
- Data cleaning and preprocessing.
- Exploratory Data Analysis.
- Statistical analysis.
- Data visualization.
- Business intelligence.
- Dashboard development.
- Data storytelling.
- Git and GitHub.

## 👨‍💻 Author

**Adityasinh Jadeja**

MCA Graduate | Aspiring Data Scientist

Interested in Data Science, Machine Learning, Business Intelligence and Artificial Intelligence.

---

