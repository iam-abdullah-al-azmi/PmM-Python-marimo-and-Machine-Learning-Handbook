import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Okay, so far, we have learned what is statistics, it's type and the description of some descriptive method. In this module, we will dive into other method of descriptive methods. So, without further delay, let's dive into this!
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    4. _Variance_: Variance means how far a sets of numbers are spread our from their average (mean) value. It can be two types, including sample variance, and population variance. Population variance measures the spread of data points across an entire, complete group. On the other hand, sample variance measures the spread of data points across a smaller subset of a group.

    - _Formulae_:

      $$

        \text{Population variance} \; (\sigma^2) = \frac{1}{n} \sum_{i=1}^{n} \left(x_i-\bar{x}\right)^2 \\[1em]
      \text{Sample variance} \; (\text{s}^2) = \frac{1}{n-1} \sum_{i=1}^{n} \left(x_i-\bar{x}\right)^2 \\[1em]

        \text{Here}, n = \text{No of sample}, x_i = \text{Sample point}, \; \text{and} \; \bar{x} = \text{Mean}


      $$

    - _Example_:

      A student got 70, 80, and 90 in Physics, Chemistry, and Math subjects. Now, calculate the Population and Sample variance.

    - Step 01: Mean

      $$

        \bar{x} = \frac{70 + 80 + 90}{3} = 80


      $$

    - Step 02: Differences from mean

      $$

        70 \rightarrow \left(70-80\right)^2 = 100 \\[1em]
      80 \rightarrow \left(80-80\right)^2 = 000 \\[1em]
      90 \rightarrow \left(90-80\right)^2 = 100 \\[1em]


      $$

    - Step 03: Sum of squared differences = 100 + 000 + 100 = 200

    - Step 04: Variances

      $$

        \text{Population Variance} \; (\sigma^2) = \frac{1}{3} \cdot 200 = 66.6667 \\[1em]
      \text{Sample Variance} \; (\text{s}^2) = \frac{1}{3-1} \cdot 200 = 100


      $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    5. _Standard Deviation_: Standard deviation means how far a sets of numbers are spread out from their average (mean) value. It is the same as variance, but differ on how it calculated. It is the square root of variance. The significance of standard deviation is that it helps to understand the deviation in data more accurately since the unit is as same as data, while the variance unit is squared causing some understanding disruption!

    - Formulae:

      $$

        \text{Population Standard Deviation} \; \left(\sigma \right) = \left(\sigma^2 \right)^\frac{1}{2} \\[1em]

        \text{Sample Standard Deviation} \; \left(s \right) = \left(s^2 \right)^\frac{1}{2} \\[1em]


      $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, let's take a look how to above concepts, variance and standard deviation help us in machine learning.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    - _Feature Scaling_: Suppose, we have different data points, including outliers. Outlier means when the data point is much bigger or larger than the regular data points. For example: The following dataset contains a outlier, which is 600. The dataset is the collection of data points. [10, 20, 30, 40, 600]. Now, if we use any distance based algorithm, obviously, it will be biased on outliers. So, to solve this issue, we use feature scaling.

    - _Formulae_:

      $$

        \text{Feature Scaling} \; (z_i) = \frac{x_i - \bar{x}}{\sigma} \\[1em]

        \text{Here}, \; z_i = \text{Scaled Data Point}, \bar{x} = \text{Mean}, and \; \sigma = \text{Standard Deviation}


      $$

    The feature scaling scale the data point between 0, and 1, make it easier to analysis the data in scale and to mitigate the biasness in distance based algorithm.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, let's implement the concepts in code!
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
    data = [10, 20, 30, 40, 50, 600]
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
def _(df, np):
    mean = np.mean(df["Temperature"])
    return (mean,)


@app.cell
def _(mean):
    mean
    return


@app.cell
def _(df, np):
    pop_var = np.var(df["Temperature"], ddof=0)
    return (pop_var,)


@app.cell
def _(pop_var):
    pop_var
    return


@app.cell
def _(df, np):
    samp_var = np.var(df["Temperature"], ddof=1)
    return (samp_var,)


@app.cell
def _(samp_var):
    samp_var
    return


@app.cell
def _(df, np):
    pop_sd = np.std(df["Temperature"], ddof=0)
    return (pop_sd,)


@app.cell
def _(pop_sd):
    pop_sd
    return


@app.cell
def _(df, np):
    sam_sd = np.std(df["Temperature"], ddof=1)
    return (sam_sd,)


@app.cell
def _(sam_sd):
    sam_sd
    return


@app.cell
def _(df, mean, plt, sns):
    sns.histplot(df["Temperature"])
    plt.axvline(mean, color="orange", linestyle="--", label="Mean")
    plt.legend()
    plt.title("Temperature VS Count")
    plt.tight_layout()
    plt.show()
    return


if __name__ == "__main__":
    app.run()
