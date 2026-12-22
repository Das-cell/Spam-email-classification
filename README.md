# Spam Email Classification Using Machine Learning

## 1. Project Overview

Spam Email Classification is a Machine Learning project that identifies whether a text message is Spam or Ham (Not Spam).

The project uses Natural Language Processing (NLP) techniques and Machine Learning algorithms to classify messages based on their text content.

The complete implementation is performed using Python in Google Colab.

## 2. Objectives

- To identify spam and legitimate messages.
- To understand basic Natural Language Processing techniques.
- To clean and preprocess text data.
- To convert text into numerical features using TF-IDF.
- To train and evaluate Machine Learning models.
- To predict whether a new message is spam or legitimate.

## 3. Technologies Used

- Python
- Google Colab
- Pandas
- NumPy
- Scikit-learn
- Matplotlib
- Seaborn
- Joblib
- Natural Language Processing (NLP)

## 4. Dataset

This project uses the SMS Spam Collection Dataset.

The dataset contains approximately 5,572 text messages classified into two categories:

- **Ham:** Normal and legitimate messages.
- **Spam:** Unwanted or promotional messages.

Dataset columns:

| Column | Description |
|---|---|
| v1 | Message category (spam/ham) |
| v2 | Message text |

Dataset file: `spam.csv.csv`

## 5. Machine Learning Algorithms

### Multinomial Naive Bayes

A probabilistic classification algorithm commonly used for text classification. It calculates the probability of a message belonging to a particular category.

### Logistic Regression

A supervised Machine Learning algorithm that predicts the probability of a message belonging to a particular class.

### Soft Voting Classifier

Combines the predicted probabilities of Multinomial Naive Bayes and Logistic Regression to make the final classification.

## 6. Text Preprocessing

The following preprocessing steps are performed:

1. Convert text into lowercase.
2. Remove special characters and numbers.
3. Remove extra spaces.
4. Prepare cleaned messages for feature extraction.

## 7. Feature Extraction

TF-IDF (Term Frequency-Inverse Document Frequency) converts text messages into numerical features.

Configuration:

- Maximum features: 5000
- N-gram range: (1, 2)

## 8. Project Workflow

1. Load the dataset.
2. Explore the dataset.
3. Clean and preprocess text messages.
4. Divide the dataset into training and testing sets (80:20).
5. Extract text features using TF-IDF.
6. Train Multinomial Naive Bayes and Logistic Regression.
7. Combine both algorithms using Soft Voting.
8. Evaluate the model.
9. Test the model with new messages.

## 9. Model Evaluation

The model performance is evaluated using:

- Accuracy
- Precision
- Recall
- F1-score
- Confusion Matrix

The actual evaluation results are displayed when the Google Colab notebook is executed.

## 10. Project Structure

```text
Spam-email-classification/
│
├── Spam_Email_Classification_Colab.ipynb
├── spam.csv.csv
├── README.md
└── requirements.txt
```

## 11. How to Run the Project

### Step 1: Open Google Colab

Visit: https://colab.research.google.com/

### Step 2: Open the Project Notebook

[Open Spam Email Classification in Google Colab](https://colab.research.google.com/github/Das-cell/Spam-email-classification/blob/main/Spam_Email_Classification_Colab.ipynb)

### Step 3: Execute the Notebook

Run all cells from top to bottom.

The notebook will automatically:

- Clone the GitHub repository.
- Load the dataset.
- Preprocess the text messages.
- Train the Machine Learning model.
- Display evaluation results.
- Predict new messages.

## 12. Example Prediction

**Input:**

```text
Congratulations! You have won a free prize. Claim now!
```

**Expected output:**

```text
SPAM MESSAGE
```

**Input:**

```text
Hey, are you coming to college tomorrow?
```

**Expected output:**

```text
HAM (NOT SPAM)
```

*These are illustrative examples. Actual predictions depend on the trained model.*

## 13. Future Improvements

- Improve spam detection performance.
- Increase spam message recall.
- Use a larger dataset.
- Experiment with advanced NLP techniques.
- Add email-based spam detection.
- Explore deep learning algorithms.

## 14. Conclusion

This project demonstrates how Machine Learning and Natural Language Processing can be used to classify text messages as Spam or Ham.

By combining TF-IDF feature extraction with Multinomial Naive Bayes and Logistic Regression using Soft Voting, the project provides a practical understanding of text classification.

## Author

**Pritam Das**

GitHub: https://github.com/Das-cell/Spam-email-classification

## License

This project is created for educational purposes.
