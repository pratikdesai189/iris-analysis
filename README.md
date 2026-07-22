# Iris Flower Data Analysis

A data analysis project exploring the famous Iris dataset using Python, Pandas, NumPy, and Matplotlib to understand characteristics and patterns across different flower species.

## 📋 Project Overview

This project demonstrates core data science skills including data loading, exploration, analysis, and visualization. The Iris dataset contains measurements of 150 iris flowers across three species (Setosa, Versicolor, and Virginica).

## 🎯 Project Goals

- Load and explore the Iris dataset
- Identify and handle missing values
- Analyze flower characteristics by species
- Visualize patterns and relationships
- Present findings through clear visualizations

## 📊 Key Findings

**Average Petal Width by Species:**
- **Setosa**: 0.246 cm (narrowest)
- **Versicolor**: 1.326 cm
- **Virginica**: 2.026 cm (widest)

**Insight**: Petal width is a strong indicator of species type, with Virginica flowers having significantly wider petals than Setosa flowers.

## 📁 Project Structure

```
iris-analysis/
├── main.py                          # Main analysis script
├── iris.csv                         # Iris dataset (150 samples)
├── README.md                        # Project documentation
├── petal_width_comparison.png       # Bar chart visualization
├── sepal_scatter.png                # Scatter plot visualization
├── pyproject.toml                   # Project configuration
└── .gitignore                       # Git ignore rules
```

## 🛠️ Technologies Used

- **Python 3** - Programming language
- **Pandas** - Data manipulation and analysis
- **NumPy** - Numerical computing
- **Matplotlib** - Data visualization
- **Scikit-learn** - Dataset loading

## 📈 Analysis Steps

### 1. Data Loading & Exploration
```python
# Load iris dataset
iris = datasets.load_iris()
df = pd.DataFrame(iris.data, columns=iris.feature_names)
df['species'] = iris.target

# Explore structure
print(df.head())
print(df.shape)       # (150, 6)
print(df.info())
```

### 2. Data Cleaning
- Verified all 150 rows have complete data
- Confirmed 0 missing values across all features
- Data is clean and ready for analysis

### 3. Statistical Analysis
```python
# Average measurements by species
df.groupby('species')['petal width (cm)'].mean()
```

### 4. Data Visualization
- **Bar Chart**: Average petal width by species
- **Scatter Plot**: Relationship between sepal length and width

## 🚀 How to Run

### Prerequisites
```bash
pip install pandas numpy matplotlib scikit-learn
```

### Execute Analysis
```bash
python main.py
```

This will:
1. Load the Iris dataset
2. Display first 5 rows
3. Show dataset shape and info
4. Check for missing values
5. Calculate average measurements by species
6. Generate visualization PNG files
7. Display analysis results

### Output Files
- `petal_width_comparison.png` - Bar chart of petal widths
- `sepal_scatter.png` - Scatter plot of sepal measurements

## 💡 Key Learnings

This project demonstrates:
- ✅ Loading datasets with Pandas/Scikit-learn
- ✅ Data exploration and validation
- ✅ Statistical analysis (mean, groupby)
- ✅ Data filtering and subsetting
- ✅ Data visualization with Matplotlib
- ✅ Professional code organization
- ✅ Version control with Git

## 📚 Concepts Applied

**Pandas:**
- DataFrame creation and manipulation
- Column access and filtering
- GroupBy operations
- Missing value detection

**NumPy:**
- Array operations
- Statistical calculations

**Matplotlib:**
- Bar charts
- Scatter plots
- Plot customization (titles, labels)
- File export

## 🎓 Skills Demonstrated

- Data Analysis
- Statistical Thinking
- Python Programming
- Data Visualization
- Problem Solving
- Git & Version Control

## 🔄 Next Steps

- Extend analysis with additional statistical measures
- Implement machine learning classification
- Create interactive visualizations
- Build predictive model for species classification

## 📝 License

This project is open source and available for educational purposes.

## 🤝 About

This is a beginner-to-intermediate data analysis project created to demonstrate practical data science skills.

---

**Created:** 2026
**Status:** Complete ✅
