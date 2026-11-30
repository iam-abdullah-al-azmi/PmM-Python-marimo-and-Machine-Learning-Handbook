import marimo

__generated_with = "0.25.2"
app = marimo.App()


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    In this lesson, we will learn about distribution.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    01. _Symmetric Distribution_: A symmetric distribution looks the same on both sides of its center. The most common example is the Normal Distribution. In normal distribution, mean, median, and mode all lie at the center.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    2. _Skewed Distributions_: A skewed distributions is not the symmetric one. It can be either positively skewed (right-skewed) or negitavely skewed (left-skewed). The mean, median, and mode in these distribution do not lie on the center all together.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ![Normal Distribution with Mean, Median, and Mode Annotation](images/normal_distribution.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Image adapted from [Sociology 3112](https://soc.utah.edu/sociology3112/normal-distribution.php)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    3. _Pareto Distribution_: A pareto distribution means where a small fraction of a population accounts for the majority effect.
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    ![Pareto Distribution](images/pareto_distribution.png)
    """)
    return


@app.cell(hide_code=True)
def _(mo):
    mo.md(r"""
    Image adapted from [Pareto Distribution](https://www.geeksforgeeks.org/engineering-mathematics/pareto-distribution/)
    """)
    return


if __name__ == "__main__":
    app.run()
