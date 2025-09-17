# Linear Regression from Scratch (Pure Python)

# Example dataset: Hours studied vs Exam Score
X = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]        # Hours studied
Y = [15, 25, 35, 50, 60, 68, 75, 85, 92, 98]  # Exam scores


# ----------------------------
# Step 1: Mean function
# ----------------------------
def mean(values):
    return sum(values) / len(values)


# ----------------------------
# Step 2: Linear Regression Formulas
# ----------------------------
def calculate_coefficients(X, Y):
    """
    Calculates slope (m) and intercept (c).
    Formula:
    m = Σ((Xi - mean(X)) * (Yi - mean(Y))) / Σ((Xi - mean(X))^2)
    c = mean(Y) - m * mean(X)
    """
    x_mean = mean(X)
    y_mean = mean(Y)

    numerator = sum((X[i] - x_mean) * (Y[i] - y_mean) for i in range(len(X)))
    denominator = sum((X[i] - x_mean) ** 2 for i in range(len(X)))

    m = numerator / denominator
    c = y_mean - m * x_mean
    return m, c


# ----------------------------
# Step 3: Prediction
# ----------------------------
def predict(X, m, c):
    return [m * x + c for x in X]


# ----------------------------
# Step 4: Error Function (MSE)
# ----------------------------
def mean_squared_error(Y_true, Y_pred):
    return sum((Y_true[i] - Y_pred[i]) ** 2 for i in range(len(Y_true))) / len(Y_true)


# ----------------------------
# Main Execution
# ----------------------------
if __name__ == "__main__":
    # 1. Calculate coefficients
    m, c = calculate_coefficients(X, Y)
    print(f"Slope (m): {m}")
    print(f"Intercept (c): {c}")

    # 2. Predictions
    predictions = predict(X, m, c)
    print("\nPredictions:", predictions)

    # 3. Error
    mse = mean_squared_error(Y, predictions)
    print(f"\nMean Squared Error (MSE): {mse}")
