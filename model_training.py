
import pandas as pd
import re
import joblib

from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import VotingClassifier
from sklearn.pipeline import Pipeline

from sklearn.metrics import (
    accuracy_score,
    classification_report,
    confusion_matrix
)

# 1. Load dataset
data = pd.read_csv(
    "spam.csv.csv",
    encoding="latin-1",
    engine="python"
)

# 2. Normalize common dataset column names
data.columns = data.columns.str.strip()

if 'v1' in data.columns and 'v2' in data.columns:
    data = data.rename(columns={
        'v1': 'Category',
        'v2': 'Message'
    })

# If your CSV already has Category and Message,
# no renaming is necessary.

data = data[['Message', 'Category']].dropna()

# 3. Clean text
def clean_text(text):
    text = str(text).lower()
    text = re.sub(r'[^a-zA-Z\s]', '', text)
    text = re.sub(r'\s+', ' ', text).strip()
    return text

data['Message'] = data['Message'].apply(clean_text)

# 4. Prepare input and output
X = data['Message']
y = data['Category'].str.lower().str.strip()

# 5. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

# 6. Create individual models
nb = MultinomialNB()

lr = LogisticRegression(max_iter=1000)

# 7. Create Soft Voting Classifier
voting = VotingClassifier(
    estimators=[
        ('naive_bayes', nb),
        ('logistic_regression', lr)
    ],
    voting='soft'
)

# 8. Create complete ML pipeline
model = Pipeline([
    ('tfidf', TfidfVectorizer(
        max_features=5000,
        ngram_range=(1, 2)
    )),
    ('classifier', voting)
])


# 9. Train model
model.fit(X_train, y_train)

# 10. Test model
y_pred = model.predict(X_test)

# 11. Evaluate model
print("Accuracy:",
      accuracy_score(y_test, y_pred))

print("\nClassification Report:")
print(classification_report(y_test, y_pred))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, y_pred))

# 12. Save trained model
joblib.dump(model, "spam_model.pkl")

print("\nModel saved successfully!")
