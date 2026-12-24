import marimo

__generated_with = "0.19.0"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    return (mo,)


@app.cell
def _(mo):
    mo.md(
        """
        # Learning notebook

        This small marimo notebook is an example for learning Python,
        data analysis, and AI experimentation.
        """
    )
    return


@app.cell
def _(mo):
    width = mo.ui.slider(start=100, stop=2000, step=50, value=600, label="Width (mm)")
    height = mo.ui.slider(start=100, stop=2400, step=50, value=900, label="Height (mm)")
    mo.vstack([width, height])
    return height, width


@app.cell
def _(height, mo, width):
    area_m2 = width.value * height.value / 1_000_000
    mo.md(f"**Panel area:** {area_m2:.3f} m²")
    return


if __name__ == "__main__":
    app.run()
