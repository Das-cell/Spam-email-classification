# 📧 Spam Email Classification Using Machine Learning

## 📌 Project Overview

Spam Email Classification is a Machine Learning project that identifies whether a message is **Spam** or **Ham (Not Spam)**.

The project uses Natural Language Processing (NLP) techniques and Machine Learning algorithms to analyze text messages and classify them automatically. It also provides an interactive web application using Streamlit where users can enter a message and check whether it is spam or legitimate.

## 🎯 Objectives

- To identify unwanted spam messages automatically.
- To classify messages as Spam or Ham.
- To apply text preprocessing techniques using Python.
- To convert text into numerical features using TF-IDF.
- To train and evaluate Machine Learning models.
- To develop an interactive user interface using Streamlit.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data handling and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning |
| NLP | Text preprocessing |
| TF-IDF | Text feature extraction |
| Joblib | Model saving and loading |
| Streamlit | Web application |

## 📂 Dataset

The project uses the **SMS Spam Collection Dataset**, which contains approximately 5,572 text messages.

The dataset contains two important columns:

- `v1` – Message category (spam or ham).
- `v2` – Actual message text.

**Dataset Labels:**
- **Spam:** Unwanted or promotional messages.
- **Ham:** Normal and legitimate messages.

## ⚙️ Machine Learning Workflow

1. **Data Collection:** Load the SMS Spam Collection dataset.
2. **Data Preprocessing:** Convert text to lowercase and remove unnecessary characters and extra spaces.
3. **Feature Extraction:** Apply TF-IDF Vectorization to convert text into numerical features.
4. **Model Training:** Train Multinomial Naive Bayes and Logistic Regression models.
5. **Model Combination:** Use a Soft Voting Classifier to combine model predictions.
6. **Model Evaluation:** Evaluate performance using accuracy, precision, recall, F1-score and confusion matrix.
7. **Deployment:** Use Streamlit to create an interactive application.

## 🤖 Machine Learning Algorithms

The project uses the following algorithms:

**1. Multinomial Naive Bayes**

A probabilistic classification algorithm commonly used for text classification tasks.

**2. Logistic Regression**

A supervised Machine Learning algorithm used for classification.

**3. Soft Voting Classifier**

Combines predictions from multiple trained models to produce the final classification.

## 📊 Model Performance

The trained model achieved approximately **96.95% accuracy** on the test dataset.

| Evaluation Metric | Result |
|---|---:|
| Accuracy | 96.95% |
| Ham Precision | 97% |
| Ham Recall | 100% |
| Spam Precision | 100% |
| Spam Recall | 77% |

### Confusion Matrix

| | Predicted Ham | Predicted Spam |
|---|---:|---:|
| Actual Ham | 966 | 0 |
| Actual Spam | 34 | 115 |

## 💻 Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Das-cell/Spam-email-classification.git
```

### 2. Navigate to the Project Folder

```bash
cd Spam-email-classification
```

### 3. Install Required Libraries

```bash
pip install pandas numpy scikit-learn streamlit joblib
```

### 4. Run the Streamlit Application

```bash
python -m streamlit run streamlit_app.py
```

The application will open in your web browser.

## 🖥️ Application Features

- Simple and user-friendly interface.
- Accepts text messages from users.
- Automatically analyzes the entered message.
- Predicts whether the message is Spam or Ham.
- Displays the classification result instantly.

## 🔍 Example

**Input Message:**

```text
Congratulations! You have won a free prize.
Click here to claim your reward.
```

**Expected Output:**

```text
Prediction: SPAM
```

Another example:

```text
Hey, are you coming to college tomorrow?
```

**Expected Output:**

```text
Prediction: HAM
```

## 🚀 Future Improvements

- Improve spam detection recall.
- Add email classification support.
- Integrate a larger and more diverse dataset.
- Improve the user interface.
- Deploy the application online.
- Add additional Machine Learning algorithms.

## 👨‍💻 Author

**Pritam Das**

B.Tech Student

GitHub: [Das-cell](https://github.com/Das-cell)

## 📜 License

This project is developed for educational and academic purposes.
