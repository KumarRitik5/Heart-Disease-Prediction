"""
Model Training Script for Heart Disease Prediction.

This script trains a LogisticRegression model on preprocessed heart disease data,
evaluates its performance, and saves the model and scaler for inference.
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix


def load_and_preprocess_data(
    data_path: str = 'heart.csv',
    test_size: float = 0.2,
    random_state: int = 42
) -> tuple:
    """
    Load and preprocess the heart disease dataset.

    Args:
        data_path (str): Path to the heart.csv file.
        test_size (float): Proportion of data to use for testing.
        random_state (int): Random seed for reproducibility.

    Returns:
        tuple: X_train, X_test, y_train, y_test, scaler
    """
    # Load dataset
    df = pd.read_csv(data_path)
    print(f"Dataset loaded. Shape: {df.shape}")

    # Separate features and target
    X = df.drop('target', axis=1).astype(float)
    y = df['target']

    # Initialize and fit scaler
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    X_scaled = pd.DataFrame(X_scaled, columns=X.columns)

    # Split the data
    X_train, X_test, y_train, y_test = train_test_split(
        X_scaled,
        y,
        test_size=test_size,
        random_state=random_state,
        stratify=y
    )

    print(f"Training set size: {X_train.shape[0]}")
    print(f"Testing set size: {X_test.shape[0]}")

    return X_train, X_test, y_train, y_test, scaler


def train_model(
    X_train: pd.DataFrame,
    y_train: pd.Series,
    max_iter: int = 1000,
    random_state: int = 42
) -> LogisticRegression:
    """
    Train a LogisticRegression model.

    Args:
        X_train (pd.DataFrame): Training features.
        y_train (pd.Series): Training target variable.
        max_iter (int): Maximum number of iterations for the optimizer.
        random_state (int): Random seed for reproducibility.

    Returns:
        LogisticRegression: Trained model.
    """
    print("\nTraining LogisticRegression model...")
    model = LogisticRegression(max_iter=max_iter, random_state=random_state)
    model.fit(X_train, y_train)
    print("Model training completed.")
    return model


def evaluate_model(
    model: LogisticRegression,
    X_test: pd.DataFrame,
    y_test: pd.Series
) -> dict:
    """
    Evaluate model performance on the test set.

    Args:
        model (LogisticRegression): Trained model.
        X_test (pd.DataFrame): Testing features.
        y_test (pd.Series): Testing target variable.

    Returns:
        dict: Dictionary containing evaluation metrics.
    """
    # Make predictions
    y_pred = model.predict(X_test)

    # Calculate accuracy
    accuracy = accuracy_score(y_test, y_pred)
    print(f"\n{'='*50}")
    print(f"Model Accuracy: {accuracy:.4f}")
    print(f"{'='*50}")

    # Classification report
    print("\nClassification Report:")
    print(classification_report(y_test, y_pred, target_names=['No Disease', 'Disease']))

    # Confusion matrix
    cm = confusion_matrix(y_test, y_pred)
    print("\nConfusion Matrix:")
    print(cm)

    return {
        'accuracy': accuracy,
        'y_pred': y_pred,
        'confusion_matrix': cm
    }


def plot_confusion_matrix(
    confusion_matrix_data: np.ndarray,
    output_path: str = 'confusion_matrix.png'
) -> None:
    """
    Plot and save the confusion matrix.

    Args:
        confusion_matrix_data (np.ndarray): Confusion matrix data.
        output_path (str): Path to save the plot.
    """
    plt.figure(figsize=(8, 6))
    sns.heatmap(
        confusion_matrix_data,
        annot=True,
        fmt='d',
        cmap='Blues',
        xticklabels=['No Disease', 'Disease'],
        yticklabels=['No Disease', 'Disease']
    )
    plt.title('Confusion Matrix - Heart Disease Prediction')
    plt.ylabel('Actual')
    plt.xlabel('Predicted')
    plt.tight_layout()
    plt.savefig(output_path, dpi=100, bbox_inches='tight')
    print(f"\nConfusion matrix plot saved to '{output_path}'")
    plt.close()


def save_model_and_scaler(
    model: LogisticRegression,
    scaler: StandardScaler,
    model_path: str = 'model.pkl',
    scaler_path: str = 'scaler.pkl'
) -> None:
    """
    Save the trained model and scaler to disk.

    Args:
        model (LogisticRegression): Trained model.
        scaler (StandardScaler): Fitted scaler.
        model_path (str): Path to save the model.
        scaler_path (str): Path to save the scaler.
    """
    joblib.dump(model, model_path)
    joblib.dump(scaler, scaler_path)
    print(f"\nModel saved to '{model_path}'")
    print(f"Scaler saved to '{scaler_path}'")


def main() -> None:
    """
    Main function to orchestrate model training and evaluation.
    """
    print("Heart Disease Prediction - Model Training Pipeline")
    print("=" * 50)

    # Load and preprocess data
    X_train, X_test, y_train, y_test, scaler = load_and_preprocess_data()

    # Train the model
    model = train_model(X_train, y_train)

    # Evaluate the model
    eval_results = evaluate_model(model, X_test, y_test)

    # Plot confusion matrix
    plot_confusion_matrix(eval_results['confusion_matrix'])

    # Save model and scaler
    save_model_and_scaler(model, scaler)

    print("\n" + "=" * 50)
    print("Model training pipeline completed successfully!")
    print("=" * 50)


if __name__ == '__main__':
    main()
