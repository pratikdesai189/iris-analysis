import pandas as pd
import matplotlib.pyplot as plt
def main():
    print("Hello from iris!")

    df=pd.read_csv("iris.csv")
    print(df.head(5))
    print(df.shape)
    print(df.info()) 
    print(df.isnull().sum())
    print(df.groupby("Species_name")["Petal_width"].mean())
    import matplotlib.pyplot as plt

    # After your analysis, add:

    # Visualization 1: Bar chart of average petal width
    df.groupby('Species_name')['Petal_width'].mean().plot(kind='bar')
    plt.title('Average Petal Width by Species')
    plt.ylabel('Petal Width (cm)')
    plt.savefig('petal_width_comparison.png')
    plt.close()

    # Visualization 2: Scatter plot
    plt.scatter(df['Sepal_length'], df['Sepal_width'])
    plt.title('Sepal Length vs Width')
    plt.xlabel('Sepal Length (cm)')
    plt.ylabel('Sepal Width (cm)')
    plt.savefig('sepal_scatter.png')
    plt.close()

    print("Visualizations saved!")



if __name__ == "__main__":
    main()
