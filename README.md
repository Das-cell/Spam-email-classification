# 📧 Spam Email Classification Using Machine Learning

## 🌟 Project Overview

Spam Email Classification is a Machine Learning project that identifies whether a text message is **Spam** or **Ham (Not Spam)**.

This project uses Natural Language Processing (NLP) techniques and Machine Learning algorithms to analyze text messages and classify them automatically.

An interactive web application is developed using **Streamlit**, allowing users to enter a message and instantly check whether it is spam or legitimate.

## 🌐 Live Web Application

🚀 **Try the Web Application Here:**

[Open Spam Email Classification Web App](http://10.185.46.7:8501)

> **Note:** This application uses a local network IP address. It may only be accessible when the Streamlit server is running and the user is connected to the same network. It is not a permanent public URL.

---

## 🎯 Project Objectives

- To identify unwanted spam messages automatically.
- To classify messages into Spam and Ham categories.
- To apply Natural Language Processing techniques for text processing.
- To convert text data into numerical features using TF-IDF.
- To train and evaluate Machine Learning models.
- To develop an interactive web application using Streamlit.

---

## 🛠️ Technologies and Tools Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas | Data handling and analysis |
| NumPy | Numerical operations |
| Scikit-learn | Machine Learning algorithms |
| NLP | Text preprocessing |
| TF-IDF | Text feature extraction |
| Joblib | Saving and loading trained models |
| Streamlit | Web application development |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

---

## 📂 Dataset

This project uses the **SMS Spam Collection Dataset**, containing approximately 5,572 text messages.

The dataset contains two important columns:

- `v1` – Message category (spam or ham).
- `v2` – Actual message text.

### Dataset Categories

- **Spam:** Unwanted messages, promotional messages, or fraudulent messages.
- **Ham:** Normal and legitimate messages.

---

## ⚙️ Project Workflow

The project follows these steps:

1. **Data Collection:** Load the SMS Spam Collection dataset.
2. **Data Preprocessing:** Convert text into lowercase and remove unnecessary characters and extra spaces.
3. **Feature Extraction:** Apply TF-IDF Vectorization to convert text into numerical features.
4. **Model Training:** Train Multinomial Naive Bayes and Logistic Regression models.
5. **Model Combination:** Combine the models using a Soft Voting Classifier.
6. **Model Evaluation:** Evaluate performance using accuracy, precision, recall, F1-score, and confusion matrix.
7. **Deployment:** Develop an interactive web application using Streamlit.

---

## 🤖 Machine Learning Algorithms

### 1. Multinomial Naive Bayes

Multinomial Naive Bayes is a probabilistic Machine Learning algorithm commonly used for text classification. It calculates the probability of a message belonging to a particular category.

### 2. Logistic Regression

Logistic Regression is a supervised Machine Learning algorithm used to classify messages into Spam and Ham categories.

### 3. Soft Voting Classifier

The Soft Voting Classifier combines the predicted probabilities from multiple Machine Learning models to generate the final classification.

---

## 📊 Model Performance

The trained model achieved approximately **96.95% accuracy** on the test dataset.

| Evaluation Metric | Ham | Spam |
|---|---:|---:|
| Precision | 97% | 100% |
| Recall | 100% | 77% |
| F1-Score | 98% | 87% |

### Confusion Matrix

| Actual / Predicted | Ham | Spam |
|---|---:|---:|
| Ham | 966 | 0 |
| Spam | 34 | 115 |

**Overall Accuracy: 96.95%**

---

## 💻 Installation and Setup

Follow these steps to run the project on your local machine.

### Step 1: Clone the Repository

```bash
git clone https://github.com/Das-cell/Spam-email-classification.git
```

### Step 2: Navigate to the Project Directory

```bash
cd Spam-email-classification
```

### Step 3: Install Required Libraries

```bash
pip install pandas numpy scikit-learn streamlit joblib
```

### Step 4: Run the Streamlit Application

```bash
python -m streamlit run streamlit_app.py
```

### Step 5: Open the Application

After running the command, Streamlit will provide a local URL in the terminal.

Open that URL in your web browser to use the application.

---

## 🖥️ Application Features

- User-friendly and interactive interface.
- Accepts text messages as input.
- Automatically processes the entered message.
- Predicts whether the message is Spam or Ham.
- Displays the prediction result instantly.
- Uses a trained Machine Learning model for classification.

---

## 🔍 Example Predictions

### Example 1: Spam Message

**Input:**

```text
Congratulations! You have won a free prize.
Click here to claim your reward.
```

**Expected Output:**

```text
Prediction: SPAM
```

### Example 2: Ham Message

**Input:**

```text
Hey, are you coming to college tomorrow?
```

**Expected Output:**

```text
Prediction: HAM
```

---

## 📁 Project Structure

```text
Spam-email-classification/
│
├── dataset/
│   └── spam.csv.csv
│
├── streamlit_app.py
│
├── README.md
│
├── requirements.txt
│
└── model files
```

> The exact file structure may vary depending on the files included in the repository.

---

## 🚀 Future Improvements

- Improve spam detection recall.
- Use larger and more diverse datasets.
- Add email classification support.
- Implement additional Machine Learning algorithms.
- Improve the user interface and user experience.
- Deploy the application on a public hosting platform.

---

## 👨‍💻 Author

**Pritam Das**

B.Tech Student

GitHub: [Das-cell](https://github.com/Das-cell)

Project Repository: [Spam Email Classification](https://github.com/Das-cell/Spam-email-classification)

---

## 📜 License

This project is developed for educational and academic purposes.

---

⭐ **If you find this project useful, consider giving it a star on GitHub!**
