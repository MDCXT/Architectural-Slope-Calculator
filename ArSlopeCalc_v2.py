import marimo

__generated_with = "unknown"
app = marimo.App(width="medium")


@app.cell
def cell_1_import_libraries():
    import marimo as mo
    import matplotlib.pyplot as plt
    import numpy as np
    return mo, np, plt


@app.cell
def _(mo):
    mo.md("""
    #Architectural Slope Calculator
    Adjust the **Rise** and **Run**
    """)
    return


@app.cell
def _(mo):
    #Create Mode Selector
    mode = mo.ui.radio(
        ["Find Slope (Given Run)","Find Run (Given Slope %)"],
       value="Find Slope (Given Run)",
        label="**Calculation Mode**"
    )

    #2. Define ALL Possible inputs (Text boxes)
    rise = mo.ui.number(value=1.0, label="Rise")
    run = mo.ui.number(value=12.0,label="Run")
    target_slope = mo.ui.number(value=8.33,label="Target Slope %")

    return mode, rise, run, target_slope


@app.cell
def _(mo, mode, rise, run, target_slope):
    #3. Dynamic Display Logic
    # If mode is "Find Slope", show Rise + Run
    # If mode is "Find Run", show Rise + Target slope
    if mode.value == "Find Slope (Given Run)":
        input_group = mo.hstack([rise,run], justify="start")
    else:
        input_group = mo.hstack([rise, target_slope], justify="start")

    #Display the Switch and the relevant Inputs stacked vertically
    mo.vstack([mode, input_group])
    return


@app.cell
def _(mode, np, rise, run, target_slope):
    #Always get the Rise (it is used in both modes)
    h =  rise.value

    # --- Branching Logic ---
    if mode.value == "Find Slope (Given Run)":
        #Mode A: Standard Calculation
        d=run.value

        #Calculate Slope % (Avoid division by 0)
        if d !=0:
            slope_pct = (h /d)*100
        else:
            slope_pct = 0

    else:
        #Mode B: Target Calculation 
        slope_pct = target_slope.value

        #Calculate Run (d) based on target slope
        if slope_pct != 0:
            d = (h*100)/slope_pct
        else:
            d = 0.001 #Avoid divison by zero

    #Shared Logic (Same as before)

    length = np.sqrt(h**2 + d**2)

    if d !=0:
        angle_rad = np.arctan(h/d)
        ratio_val = d/h
    else:
        angle_rad = np.pi/2 #90 degrees if run is 0 
        ratio_val =  0

    angle_deg = np.degrees(angle_rad)
    return angle_deg, d, h, length, ratio_val, slope_pct


@app.cell
def cell_5_visualization_plotting(
    angle_deg,
    d,
    h,
    length,
    mo,
    plt,
    ratio_val,
    slope_pct,
):
    # Create the figure
    fig, ax = plt.subplots(figsize=(10, 5))

    # Coordinates for the triangle
    x = [0, d, d, 0]
    y = [0, 0, h, 0]

    # Plot Shape
    ax.plot(x, y, color="#2563EB", linewidth=2)
    ax.fill(x, y, color="#2563EB", alpha=0.1)

    # Annotations
    ax.text(
        d + (d * 0.02),
        h / 2,
        f"Rise: {h}",
        ha="left",
        va="center",
        color="black",
        fontweight="bold",
    )
    ax.text(
        d / 2,
        -(h * 0.1),
        f"Run: {d}",
        ha="center",
        va="top",
        color="black",
        fontweight="bold",
    )
    ax.text(
        d * 0.15, h * 0.05, f"{angle_deg:.1f} Degrees", color="red", fontsize=10
    )

    # Formatting
    ax.set_aspect("equal", adjustable="box")
    ax.grid(True, linestyle="--", alpha=0.5)
    ax.set_title("Slope Section View")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Create the stats text block
    stats = mo.md(
        f"""
        ###Results
        * **Slope Percentage:** {slope_pct:.2f}%
        * **Angle:** {angle_deg:.2f}Degrees
        * **Ratio:** 1 : {ratio_val:.2f}
        * **Slope Length:** {length:.2f}
        """
    )

    # Show Plot and Stats together
    mo.hstack([mo.as_html(fig), stats], align="center")
    return


if __name__ == "__main__":
    app.run()
