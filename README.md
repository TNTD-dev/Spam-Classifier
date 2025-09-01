# 📧 Spam Email Classifier

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![scikit-learn](https://img.shields.io/badge/scikit--learn-1.0+-orange.svg)](https://scikit-learn.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

A machine learning-based spam email classifier that achieves **99% accuracy** using Logistic Regression and TF-IDF vectorization. This project demonstrates effective text preprocessing, feature extraction, and model training for email classification.

## 🎯 Features

- **High Accuracy**: 99% accuracy on test dataset
- **Robust Preprocessing**: Advanced text cleaning and normalization
- **TF-IDF Vectorization**: Effective feature extraction from text
- **Logistic Regression**: Fast and interpretable classification model
- **Easy Integration**: Simple API for training and prediction
- **Google Colab Support**: Ready-to-use notebook for cloud training

## 📊 Performance Metrics

| Metric | Value |
|--------|-------|
| **Accuracy** | 99.00% |
| **Precision (Ham)** | 99% |
| **Recall (Ham)** | 100% |
| **F1-Score (Ham)** | 99% |
| **Precision (Spam)** | 99% |
| **Recall (Spam)** | 95% |
| **F1-Score (Spam)** | 97% |

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- pip package manager

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/your-username/Spam-Classifier.git
   cd Spam-Classifier
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the classifier**
   ```bash
   python main.py
   ```

## 📁 Project Structure

```
Spam-Classifier/
├── datasets/                 # Email datasets
│   └── spam/
│       ├── easy_ham/        # Ham emails
│       └── spam/            # Spam emails
├── src/                     # Source code
│   ├── data_loader.py      # Dataset loading utilities
│   ├── preprocess.py       # Text preprocessing functions
│   ├── model.py           # Model architecture
│   ├── train.py           # Training pipeline
│   └── evaluate.py        # Evaluation metrics
├── notebooks/              # Jupyter notebooks
│   ├── eda.ipynb          # Exploratory data analysis
│   └── ggcolab_train.ipynb # Google Colab training notebook
├── models/                 # Trained models (generated)
├── main.py                # Main execution script
├── requirements.txt       # Python dependencies
└── README.md             # This file
```



### Google Colab Training

For GPU-accelerated training, use the provided Google Colab notebook:

1. Open `notebooks/ggcolab_train.ipynb` in Google Colab
2. Run all cells to train the model with GPU acceleration
3. The trained model will be saved to Google Drive

## 🧠 Model Architecture

### Text Preprocessing
- **HTML Removal**: Strips HTML tags from email content
- **Character Normalization**: Removes special characters and numbers
- **Case Normalization**: Converts text to lowercase
- **Whitespace Normalization**: Standardizes spacing

### Feature Extraction
- **TF-IDF Vectorization**: Converts text to numerical features
- **Stop Words Removal**: Filters out common English stop words
- **Feature Limit**: Uses top 5000 most frequent terms

### Classification Model
- **Algorithm**: Logistic Regression
- **Optimization**: L2 regularization
- **Max Iterations**: 1000 for convergence

## 📈 Dataset

The model is trained on the **SpamAssassin Public Corpus**:
- **Ham Emails**: 2,500 legitimate emails
- **Spam Emails**: 500 spam emails
- **Total**: 3,000 emails for training and evaluation

### Data Distribution
- **Training Set**: 80% (2,400 emails)
- **Test Set**: 20% (600 emails)
- **Class Balance**: 83% Ham, 17% Spam

## 🔬 Technical Details

### Dependencies
- `scikit-learn`: Machine learning algorithms and utilities
- `numpy`: Numerical computing
- `pandas`: Data manipulation
- `joblib`: Model serialization

### Model Performance
The model achieves excellent performance across all metrics:
- **High Precision**: Minimizes false positives
- **High Recall**: Captures most spam emails
- **Balanced F1-Score**: Optimal precision-recall trade-off


⭐ **Star this repository if you find it helpful!**
