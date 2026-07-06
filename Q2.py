import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

### Question 2.A

# این تابع صرفا نمودار ها را رسم میکند
def plot_algorithm_performance(df):

    x_col = df.columns[0]
    algorithms = df.columns[1:]
    
    fig, axes = plt.subplots(1, 3, figsize=(18, 5.5))

    for col in algorithms:
        axes[0].plot(df[x_col], df[col], marker='o', linewidth=2, label=col)
    
    axes[0].set_title('Line Plot (Trend Over Data Size)')
    axes[0].set_xlabel('Data Size')
    axes[0].set_ylabel('Run Time')
    axes[0].legend()
    axes[0].grid(True, linestyle='--', alpha=0.7)


    x = np.arange(len(df[x_col]))
    width = 0.8 / len(algorithms)
    offset = -0.4 + width / 2
    
    for col in algorithms:
        axes[1].bar(x + offset, df[col], width, label=col)
        offset += width

    axes[1].set_title('Bar Plot (Comparison per Size)')
    axes[1].set_xlabel('Data Size')
    axes[1].set_ylabel('Run Time')
    axes[1].set_xticks(x)
    axes[1].set_xticklabels(df[x_col], rotation=45)
    axes[1].legend()


    data_for_boxplot = [df[col].values for col in algorithms]
    
    axes[2].boxplot(data_for_boxplot, labels=algorithms, patch_artist=True)
    axes[2].set_title('Box Plot (Distribution & Variance)')
    axes[2].set_ylabel('Run Time')
    
    plt.tight_layout()
    plt.show()


file_name = 'data.xlsx'
df = pd.read_excel(file_name)
# plot_algorithm_performance(df)

### Question 2.B

new_row = {
    df.columns[0]: '700KB', 
    'Alg.1': 80, 
    'Alg.2': 320, 
    'Alg.3': 700
}

df = pd.concat([df, pd.DataFrame([new_row])], ignore_index=True)

plot_algorithm_performance(df)

### Question 2.C

alg2_subset = df.loc[0:5, 'Alg.2']
average_alg2 = alg2_subset.mean()

print(f"Average Run Time Alg.2: {average_alg2}")