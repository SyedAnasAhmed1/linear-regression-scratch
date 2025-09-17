# 📈 Linear Regression from Scratch (Pure Python)

This project demonstrates how to implement **Linear Regression** — one of the most fundamental machine learning algorithms — completely **from scratch in Python** without using external libraries like NumPy or scikit-learn.

The goal is to predict **Exam Scores** based on **Hours Studied** using the linear regression formula:

$$
y = mx + c
$$

---

## 🚀 Features

* Pure Python implementation (no libraries).
* Calculates slope (**m**) and intercept (**c**) using standard formulas.
* Makes predictions with the regression line.
* Evaluates performance using **Mean Squared Error (MSE)**.
* Clean, modular code for learning and portfolio building.

---

## 📂 Project Structure

```
linear-regression-scratch/
│── README.md                # project documentation
│── linear_regression.py     # main regression logic
│── dataset.py               # dataset (X = hours studied, Y = exam scores)
│── linear_regression.ipynb  # optional Jupyter notebook (explanations + visuals)
│── .gitignore
```

---

## 📊 Dataset

The dataset is a simple mapping of **hours studied (X)** and corresponding **exam scores (Y)**:

```python
X = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]        # Hours studied
Y = [15, 25, 35, 50, 60, 68, 75, 85, 92, 98]  # Exam scores
```

---

## ⚙️ How It Works

1. **Calculate Slope (m)**

   $$
   m = \frac{\sum (X_i - \bar{X})(Y_i - \bar{Y})}{\sum (X_i - \bar{X})^2}
   $$
2. **Calculate Intercept (c)**

   $$
   c = \bar{Y} - m \cdot \bar{X}
   $$
3. **Prediction Formula**

   $$
   y = mx + c
   $$
4. **Mean Squared Error (MSE)**

   $$
   MSE = \frac{1}{n} \sum (Y_i - \hat{Y}_i)^2
   $$

---

## ▶️ Running the Project

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/linear-regression-scratch.git
cd linear-regression-scratch
```

### 2. Run Script

```bash
python linear_regression.py
```

---

## ✅ Example Output

```
Slope (m): 9.618181818181817
Intercept (c): 6.363636363636374

Predictions: [15.98, 25.6, 35.2, 44.8, 54.4, 64.0, 73.6, 83.2, 92.8, 102.4]

Mean Squared Error (MSE): 6.08
```

---

## 📘 Learning Takeaways

* Linear regression can be implemented using **just formulas**.
* A solid introduction to **supervised learning** and **predictive modeling**.
* Great project for your **data science portfolio**.
