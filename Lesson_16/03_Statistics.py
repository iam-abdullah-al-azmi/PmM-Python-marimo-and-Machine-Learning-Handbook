import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    6. _Percentiles_: Percentiles means the percentage in a dataset that fall at or below a specific value. For example, if a student's mark is in the 90th percentile, that means the student score is equal to or higher than 90% of all the other students.

    - _Formulae_:

      $$

            \text{Percentile} = \frac{\text{Number of values below the datapoint}}{\text{Total numbers of values}} \cdot 100


      $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    7. _Quartiles_: Quartiles are special percentiles that divide the data point into four parts.

    - _Q1 (25th Quartile)_: Q1 or 25th Quartile means 25% of the data point lies below this parts.
    - _Q2 (50th Quartile)_: Q2 or 50th Quartile means 50% of the data point lies below this parts. This is also called median.
    - _Q3 (75th Quartile)_: Q3 or 75th Quartile means 75% of the data point lies below this parts.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    8. _Inter Quartile Range (IQR)_: Inter Quartile Range (IQR) measures the spread or data in between Q3 (75th Quartile) and Q1 (25th Quartile). This quantity tells us whether data is tightly packed or contains high variability. If the IQR is low, then, the data is tightly packed, and if the IQR is large, then, the data contains high variability. It also help us to detect the outliers presented in the dataset.

    - _Formulae_:

      $$
          IQR = Q3 - Q1
      $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    8. _Z-Score_: Z-Score tells us how a value is deviated from it's standard deviation.

    - _Formulae_:

      $$

            Z = \frac{x-\mu}{\sigma} \\[1em]

            Here, \; x = \text{Data Point}, \; \mu = \text{Mean of the Dataset}, \; \sigma = \text{Standard Deviation}


      $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
 
    """)
    return


@app.cell
def _():
    import numpy as np
    import pandas as pd
    import seaborn as sns
    import matplotlib.pyplot as plt

    return np, pd, plt, sns


@app.cell
def _():
    data = [10, 12, 13, 15, 18, 21, 23, 25, 28, 30, 34, 35, 37, 40, 900, 1200]
    return (data,)


@app.cell
def _(data, pd):
    df = pd.DataFrame({"Temperature": data})
    return (df,)


@app.cell
def _(df):
    df
    return


@app.cell
def _(df):
    # Q1 = np.percentile(data, 25)    # Q1 or 25th Quartile
    # Q2 = np.percentile(data, 50)    # Q2 or 50th Quartile
    # Q3 = np.percentile(data, 75)    # Q3 or 75th Quartile

    Q1 = df["Temperature"].quantile(0.25)    # Q1 or 25th Quartile
    Q2 = df["Temperature"].quantile(0.50)    # Q2 or 50th Quartile
    Q3 = df["Temperature"].quantile(0.75)    # Q3 or 75th Quartile

    IQR = Q3 - Q1

    lower_bound = Q1 - 1.5 * IQR
    upper_bound = Q1 + 1.5 * IQR

    outliers = df[(df["Temperature"] < lower_bound) | (df["Temperature"] > upper_bound)]
    return (outliers,)


@app.cell
def _(outliers):
    outliers
    return


@app.cell
def _(data, np):
    numpy_array_data = np.array(data)
    return (numpy_array_data,)


@app.cell
def _(np, numpy_array_data):
    std = np.std(numpy_array_data)      # Standard Deviation
    mean = np.mean(numpy_array_data)    # Mean
    return mean, std


@app.cell
def _(data, mean, std):
    z_scores = [(x - mean) / std for x in data]
    return (z_scores,)


@app.cell
def _(np, z_scores):
    np.round(z_scores, 2)
    return


@app.cell
def _(plt, sns, z_scores):
    sns.histplot(z_scores, kde=True)
    plt.tight_layout()
    plt.show()
    return


@app.cell
def _(df):
    df["Z-Score"] = df["Temperature"] - df["Temperature"].mean() / df["Temperature"].std()
    return


@app.cell
def _(df):
    df
    return


@app.cell
def _(df):
    df["Mod Z-Score"] = 0.6745 * (df["Temperature"] - df["Temperature"].median() / df["Temperature"].std())
    return


@app.cell
def _(df):
    df
    return


@app.cell
def _(df, np):
    z_outliers = df[np.abs(df["Z-Score"]) > 2.5]
    return (z_outliers,)


@app.cell
def _(z_outliers):
    z_outliers
    return


@app.cell
def _(df, np):
    mod_z_outliers = 0.6745 * df[np.abs(df["Mod Z-Score"]) > 3.5]
    return (mod_z_outliers,)


@app.cell
def _(mod_z_outliers):
    mod_z_outliers
    return


if __name__ == "__main__":
    app.run()
