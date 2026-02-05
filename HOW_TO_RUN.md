# How to Run the Sales Forecasting Project

## 1. Run the Main Pipeline (The "Backend")
**Where:** In your VS Code Terminal (Command Prompt/PowerShell)
**File:** `main.py`

This script runs the entire data processing, analysis, and modeling chain.

**Step-by-Step:**
1.  Open your terminal in VS Code (ensure you are in `x:\project`).
2.  Type the following command and press Enter:
    ```bash
    python main.py
    ```
3.  **What happens:**
    *   It cleans the data.
    *   It trains the machine learning models.
    *   It generates a business report (`business_report.md`).
    *   It saves static charts to `visualizations/`.

---

## 2. Run the Graphical Visualization (The "Frontend")
**Where:** In your Web Browser or VS Code Notebook Editor
**File:** `Data_Graphical_Representation.ipynb`

This is for the interactive charts, network graphs, and diagrams.

**Step-by-Step:**
1.  In your terminal, type:
    ```bash
    jupyter notebook Data_Graphical_Representation.ipynb
    ```
    *(Note: You might already have this running. Check your open browser tabs or terminal output).*
2.  This will open a web page in your browser.
3.  Click on the cell (the box with code) and press `Shift + Enter` to run it, or click the "Run All" button at the top.
4.  **What happens:**
    *   You will see the Architecture Diagrams.
    *   You will see the interactive Sunburst and Line charts.
    *   You will see the Correlation Network and Decision Tree.

---

## 3. Where to Find Results
After running `python main.py`, check these folders in your file explorer:

*   **`business_report.md`**: Read this for the executive summary.
*   **`visualizations/` folder**: Contains all the saved PNG images of charts.
*   **`results/` folder**: Contains the CSV files with the actual forecast numbers.
