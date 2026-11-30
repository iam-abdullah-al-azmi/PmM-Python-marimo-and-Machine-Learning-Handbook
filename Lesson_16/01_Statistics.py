import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    What is statistics?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Statistics is the science of collecting, summarizing, analyzing, and interpreting data to understand the real-world through numbers.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Examples:

    Suppose we collect the marks of all students in class.

    1. The *mean* tells us the average performance of the class.
    2. The *median* tells us the middle score of the marks.
    3. The *standard deviation* tells us how the marks are spread.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    So, now, how the *statistics* helps us to understand machine learning well?
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Well, that's a good question! To answer that we have to understood the pre-requisites of machine learning which is data. Most of the time, in machine learning will be dealing with data. So, understanding them, especially, what is the *mean*, *median*, *standard deviation* and etc. of the data, will help us to choose the correct model. Also, understanding the data properly will help us to mitigate the bias in the models.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, types of statistics:

    1. *Descriptive Statistics*: In this domain, we talk about the description of the data. For example: *mean*, *median*, *mode*, *standard deviation*, *variance*, *percentile*, *quartiles*, *IQR*, *z-score*, *distribution shape*, and etc.
    2. *Inferential Statistics*: In this domain, we use data to draw a conclusion about a population from sample. I know, there two keywords, might seems difficult for someone to get! Population means a group from a community. And, the community is the sample. For example: Using the exam mark of one class to estimate the mark of a certain batch in the university.

    In machine learning, we mostly deal with *Descriptive Statistics* because it helps us to understand the data better and properly.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, let's deep dive into some of the examples of descriptive statistics:
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    1. *Mean:* Mean means what we usually call average. For example: you add up all the marks of all subjects of a student and divide it by the no. of subject and you will get the average subject mark.

    *Formulae*:

    $$

    \text{Mean} = \frac{\sum_{i=1}^{n} x_i}{n}

    $$

    *Example*:

    A student got 90, 92, 94 in three subjects. So, the mean is

    $$

    \text{Mean} = \frac{90 + 92 + 94}{3} = 92

    $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    2. *Median*: Median is the middle value when the data is sorted. This splits the data into two equal halves.

    **Formulae**:

    $$

    \text{Median} =

    \begin{cases}

    x_{\left(\frac{n+1}{2}\right)}, & \text{if } n \text{ is odd} \\

    \frac{x_{\left(\frac{n}{2}\right)} + x_{\left(\frac{n}{2}+1\right)}}{2}, & \text{if } n \text{ is even}

    \end{cases}

    $$

    *Example*:

    A student got 92, 90, 94 in three subjects. Since the no. of sample, n is 3 which is odd, so, we will use the first formulae.

    Before using the formulae, we have to sort the values in ascending order. So, the sorted data is: 90, 92, 94.

    $$

    \text{Median} = 92

    $$

    Now, a student got 92, 90, 96, 94 in four subjects. Since, the no. of sample is 4 which is even, we will use the second formulae.

    But, again, before using the formulae, we have to sort the values in ascending order. So, the sorted data is: 90, 92, 94, 96.

    $$

    x_{\left(\frac{n}{2}\right)} = 92 \\

    x_{\left(\frac{n}{2}+1\right)} = 94 \\

    \text{Median} = \frac{x_{\left(\frac{n}{2}\right)} + x_{\left(\frac{n}{2}+1\right)}}{2} = \frac{92 + 94}{2} = 93

    $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    3. *Mode*: Mode is the most frequent value in the data.

    *Example*:

    A student got 90, 90, 92 marks in three subjects. Since, the 90 appears most.

    $$

    \text{Mode} = 90

    $$
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Now, we will implement whatever we learned so far in coding:
    """)
    return


@app.cell
def _():
    import numpy as np  # For numerical calculation
    import pandas as pd  # For manipulating the data

    return np, pd


@app.cell
def _():
    data = [120, 125, 122, 126, 124, 122, 600]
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
    df["Temperature"].mean()
    return


@app.cell
def _(df):
    df["Temperature"].median()
    return


@app.cell
def _(df):
    df["Temperature"].mode()[0]  # Try to use it without [0], see what changes
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Manual implementation
    """)
    return


@app.cell
def _(data, np):
    sum = 0

    for i in data:
        sum += np.sum(i)
    mean = sum / len(data)

    print("Mean", mean)
    return


if __name__ == "__main__":
    app.run()
