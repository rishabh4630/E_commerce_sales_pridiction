# 🛒 E-Commerce Sales Prediction

A Machine Learning based web application developed using **Python and Streamlit** to predict the profit category of an e-commerce transaction.

The application takes customer, product, sales, delivery, rating, and transaction-related information as input and predicts whether the transaction is likely to result in **High Profit** or **Low Profit**.

## 📌 Project Overview

The **E-Commerce Sales Prediction** project uses a trained Machine Learning model integrated with a Streamlit web interface.

The application performs:

* User input collection
* Feature engineering
* One-hot encoding
* Feature alignment
* Feature scaling
* Machine Learning prediction
* Profit category classification

The trained model and scaler are stored as `.pkl` files and loaded by the Streamlit application.

## ✨ Features

* Interactive Streamlit user interface
* Customer age input
* Gender selection
* City selection
* Product category selection
* Quantity input
* Unit price input
* Discount input
* Shipping cost input
* Delivery days input
* Sales and profit input
* Customer rating
* Month and year selection
* Day-of-week selection
* Automatic weekend feature generation
* Profit margin calculation
* Revenue-per-item calculation
* One-hot encoding of categorical features
* Feature scaling
* Profit category prediction

## 🧠 Machine Learning Workflow

```text
User Input
     ↓
DataFrame Creation
     ↓
Feature Engineering
     ↓
One-Hot Encoding
     ↓
Feature Alignment
     ↓
Feature Scaling
     ↓
Trained ML Model
     ↓
Prediction
     ↓
High Profit / Low Profit
```

## 📊 Input Features

The application uses the following features:

| Feature      | Description            |
| ------------ | ---------------------- |
| Customer Age | Age of the customer    |
| Gender       | Customer gender        |
| City         | Customer's city        |
| Category     | Product category       |
| Qty          | Quantity purchased     |
| Unit Price   | Price of one item      |
| Discount     | Discount percentage    |
| Shipping     | Shipping cost          |
| Delivery     | Delivery time in days  |
| Sales        | Total sales amount     |
| Profit       | Profit amount          |
| Rating       | Rating value           |
| Month        | Transaction month      |
| Year         | Transaction year       |
| Day of Week  | Day of the transaction |

## 🏙️ Available Cities

The application provides the following city options:

* Bengaluru
* Lucknow
* Jaipur
* Pune
* Delhi
* Chennai
* Hyderabad
* Mumbai

## 🛍️ Product Categories

The available product categories are:

* Beauty
* Electronics
* Fashion
* Furniture
* Grocery
* Sports

## ⚙️ Feature Engineering

The application creates additional features from the provided inputs.

### Weekend

Saturday and Sunday are treated as weekend days.

```python
weekend = 1 if day in ["Saturday", "Sunday"] else 0
```

### Profit Margin

```python
profit_margin = (profit / sales) * 100
```

If sales are zero, the application uses `0` as the profit margin.

### Revenue Per Item

```python
revenue_per_item = sales / qty
```

If quantity is zero, the value is set to `0`.

## 🔄 Data Preprocessing

Categorical variables are converted into numerical features using **One-Hot Encoding**.

```python
data = pd.get_dummies(data)
```

The resulting DataFrame is then aligned with the features expected by the trained model:

```python
data = data.reindex(
    columns=model.feature_names_in_,
    fill_value=0
)
```

The processed input is then transformed using the saved scaler before prediction.

## 🤖 Prediction

The application loads the trained model and scaler using Joblib:

```python
model = joblib.load("profit_prediction_model.pkl")
scaler = joblib.load("scaler.pkl")
```

The processed data is passed to the model:

```python
prediction = model.predict(data)[0]
```

The prediction is classified as:

```text
1 → High Profit
0 → Low Profit
```

The Streamlit application displays the result accordingly.

## 📁 Repository Structure

```text
E_commerce_sales_pridiction/
│
├── app.py
├── profit_prediction_model.pkl
├── scaler.pkl
├── requirements.txt
├── LICENSE
└── README.md
```

The current GitHub repository contains the application, trained model, scaler, requirements file, and MIT license.

## 🛠️ Technologies Used

* **Python**
* **Streamlit**
* **Pandas**
* **NumPy**
* **Scikit-learn**
* **Joblib**
* **Matplotlib**
* **Seaborn**

## 📦 Installation

### 1. Clone the repository

```bash
git clone https://github.com/rishabh4630/E_commerce_sales_pridiction.git
```

### 2. Open the project directory

```bash
cd E_commerce_sales_pridiction
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment

#### macOS / Linux

```bash
source venv/bin/activate
```

#### Windows

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

## ▶️ Run the Application

Run:

```bash
streamlit run app.py
```

After running the command, Streamlit will provide a local URL. Open that URL in your browser to use the application.

## 🖥️ How to Use

1. Open the Streamlit application.
2. Enter the customer's age.
3. Select gender.
4. Select the city.
5. Select the product category.
6. Enter quantity.
7. Enter unit price.
8. Enter discount.
9. Enter shipping cost.
10. Enter delivery days.
11. Enter sales and profit.
12. Select the rating.
13. Select month and year.
14. Select the day of the week.
15. Click **Predict**.
16. The application displays the predicted profit category.

## 🎯 Project Objective

The main objective of this project is to demonstrate how Machine Learning can be integrated into an interactive e-commerce application to classify transactions according to their expected profit category.

The project demonstrates practical concepts including:

* Machine Learning
* Data preprocessing
* Feature engineering
* Categorical encoding
* Feature scaling
* Model deployment
* Streamlit application development

## 📜 License

This project is licensed under the **MIT License**.

Copyright © 2026 **Rishabh Singh Rajput**.

## 👨‍💻 Author

**Rishabh Singh Rajput**

GitHub: `rishabh4630`

Repository: (https://github.com/rishabh4630/E_commerce_sales_pridiction)
