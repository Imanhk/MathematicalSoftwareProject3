***

# Mathematical Software - Project 3

This repository contains the Python scripts and the comprehensive LaTeX report for the third project of the Mathematical Software course. The project focuses on three main computational areas: numerical interpolation, algorithm performance analysis, and numerical integration.

## Author
* **Name**: Iman Hassan Khani
* **Student ID**: 40113007
* **Institution**: Amirkabir University of Technology

---

## Project Structure

### 1. Interpolation (`Q1.py`)
This script models a specified set of data points using two numerical interpolation methods in Python:
* **Lagrange Interpolation**: Computes the interpolating polynomial (which results in a polynomial of degree 5) and displays it.
* **Cubic Spline**: Calculates the piecewise cubic spline, extracting and printing the exact equation and coefficients for each individual interval.

### 2. Data Analysis & Visualization (`Q2.py`)
This script reads algorithm execution time data from an Excel file to analyze the performance of three different algorithms. It utilizes `pandas` and `matplotlib` to generate the following visualizations:
* **Line Plot**: Illustrates the trend of execution time as data size increases.
* **Bar Plot**: Provides a side-by-side comparison of the runtimes for each specific input size, highlighting how execution time differences become much more prominent at larger data scales.
* **Box Plot**: Displays the distribution and variance of the execution times for each algorithm.
* **Data Update**: Appends a new data record (size `700KB`) to the dataset and regenerates the comparative charts.
* **Statistical Analysis**: Calculates the average execution time of Algorithm 2 for data sizes ranging from 100KB to 600KB.

### 3. Numerical Integration (`Q3.py`)
Evaluates the definite integral of the exponential function $f(x)=e^{x^2}$ over the interval $(0, 1)$. The script compares the exact reference value against three numerical methods to evaluate their accuracy:
* **Trapezoidal Rule**: Uses $n=100$ points.
* **Simpson's Rule**: Uses $n=100$ points, achieving high accuracy with an error magnitude of $10^{-9}$.
* **Gaussian Quadrature**: Highly efficient, using only $n=5$ evaluation points to achieve a remarkable error magnitude of $10^{-8}$. This highlights its superiority over Newton-Cotes methods (like the Trapezoidal rule), which require significantly more points for comparable accuracy.

### 4. Project Report (`report.tex`)
The LaTeX source code for the final Persian report document. The report features:
* Embedded and syntax-highlighted Python code snippets along with console outputs.
* Visualizations of the performance charts generated before and after adding new data.
* Detailed analytical commentary on the behavior and stability of the algorithms and integration methods.

---

## Dependencies
To execute the Python scripts, you will need the following libraries installed:
* `numpy`
* `scipy`
* `pandas`
* `matplotlib`
* `openpyxl` (Required by pandas to read Excel files)

You can install the dependencies via `pip`:
```bash
pip install numpy scipy pandas matplotlib openpyxl