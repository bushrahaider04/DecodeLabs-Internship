# -*- coding: utf-8 -*-
"""
Created on Sun Jun  7 17:15:29 2026

@author: Waseem Haider
"""

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import confusion_matrix, classification_report, accuracy_score, precision_score, recall_score, f1_score

# ==========================================
# 1. INPUT: LOAD THE IRIS DATA
# ==========================================
iris = load_iris()
X = iris.data  # Features: Sepal Length, Sepal Width, Petal Length, Petal Width
y = iris.target # Targets: 0=Setosa, 1=Versicolor, 2=Virginica

print("--- Project 2: Data Classification Pipeline ---")
print(f"Data Loaded: {X.shape[0]} samples, {X.shape[1]} features")
print(f"Classes: {iris.target_names}")

# ==========================================
# 2. THE GATEKEEPER RULE: SCALING
# ==========================================
# Slide 1: Scaling transforms biased raw data into a balanced circle (Mean=0, Var=1)
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# Visualization: Side-by-side comparison of RAW vs SCALED (using first 2 features for 2D plot)
plt.figure(figsize=(12, 5))

# Plot 1: Raw Data
plt.subplot(1, 2, 1)
plt.scatter(X[:, 0], X[:, 1], c=y, cmap='viridis', edgecolor='k', s=50)
plt.title("RAW DATA (BIASED)")
plt.xlabel("Feature 1 (Sepal Length)")
plt.ylabel("Feature 2 (Sepal Width)")

# Plot 2: Standard Scaled
plt.subplot(1, 2, 2)
plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=y, cmap='viridis', edgecolor='k', s=50)
plt.title("STANDARD SCALED (BALANCED)")
plt.xlabel("Feature 1 (Scaled)")
plt.ylabel("Feature 2 (Scaled)")

plt.suptitle("THE GATEKEEPER RULE: SCALING")
plt.show()

# ==========================================
# 3. STRUCTURAL INTEGRITY: THE SPLIT
# ==========================================
# Slide 2: Shuffle must happen before split to remove order bias.
# The slide shows Training (80%) and Test (20%). 
# We use random_state to ensure the shuffle is reproducible.
X_train, X_test, y_train, y_test = train_test_split(
    X_scaled, y, test_size=0.20, random_state=42, shuffle=True
)

print(f"\n--- STRUCTURAL INTEGRITY ---")
print(f"Training Set: {X_train.shape[0]} samples (80%)")
print(f"Test Set: {X_test.shape[0]} samples (20%) - LOCKED for validation")

# ==========================================
# 4. TUNING THE ENGINE: CHOOSING "K"
# ==========================================
# Slide 4: The Elbow Method. 
# We loop through K=1 to K=40 and plot Error Rate to find the optimal K.
error_rates = []

for k in range(1, 40):
    knn_temp = KNeighborsClassifier(n_neighbors=k)
    knn_temp.fit(X_train, y_train)
    pred_temp = knn_temp.predict(X_test)
    error_rates.append(1 - accuracy_score(y_test, pred_temp))

# Plot the Elbow Curve
plt.figure(figsize=(10, 6))
plt.plot(range(1, 40), error_rates, marker='o', linestyle='--', color='b')
plt.title("TUNING THE ENGINE: CHOOSING 'K' (The Elbow Method)")
plt.xlabel("K Value")
plt.ylabel("Error Rate")
plt.xticks(range(0, 41, 5))

# Annotate the "Elbow" (approximate) - usually around K=5 or K=6 for Iris
optimal_k_guess = 5
plt.annotate(f'Optimal K ≈ {optimal_k_guess}', xy=(optimal_k_guess, error_rates[optimal_k_guess-1]), 
             xytext=(optimal_k_guess+10, error_rates[optimal_k_guess-1]+0.05),
             arrowprops=dict(facecolor='red', shrink=0.05))
plt.grid(True, alpha=0.3)
plt.show()

# ==========================================
# 5. THE ALGORITHM: K-NEAREST NEIGHBORS
# ==========================================
# Slide 3 & 5: Instatiate model with K=5 (majority vote), Fit, Predict
print(f"\n--- APPLYING ALGORITHM: KNN (K={optimal_k_guess}) ---")

model = KNeighborsClassifier(n_neighbors=optimal_k_guess) # INSTANTIATE
model.fit(X_train, y_train)                               # FIT (Memorize the map)
predictions = model.predict(X_test)                       # PREDICT (Apply logic)

# ==========================================
# 6. OUTPUT VALIDATION & DIAGNOSTICS
# ==========================================
# Slides 6, 7, 8: Accuracy is a Mirage. We need Confusion Matrix & F1 Score.

print("\n--- OUTPUT VALIDATION ---")

# A. Confusion Matrix (The Diagnostic Tool - Slide 7)
cm = confusion_matrix(y_test, predictions)

plt.figure(figsize=(8, 6))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', 
            xticklabels=iris.target_names, 
            yticklabels=iris.target_names)
plt.title("THE DIAGNOSTIC TOOL: CONFUSION MATRIX")
plt.ylabel('True Class')
plt.xlabel('Predicted Class')
plt.show()

# B. The Metrics (Strategic Trade-offs - Slide 8)
# Because this is Multi-class, we use 'weighted' average to handle all classes.
acc = accuracy_score(y_test, predictions)
prec = precision_score(y_test, predictions, average='weighted')
rec = recall_score(y_test, predictions, average='weighted')
f1 = f1_score(y_test, predictions, average='weighted')

print("\n--- STRATEGIC TRADE-OFFS (Metrics) ---")
print(f"Accuracy Score: {acc:.4f} (Mirage warning? Data is balanced here)")
print(f"Precision: {prec:.4f} (Trustworthiness / Spam Filter analog)")
print(f"Recall:    {rec:.4f} (Sensitivity / Medical Diagnosis analog)")
print(f"F1 Score:  {f1:.4f} (Harmonic Mean - Balances Precision & Recall)")

# C. Detailed Classification Report
print("\n--- DETAILED CLASS REPORT ---")
print(classification_report(y_test, predictions, target_names=iris.target_names, zero_division=0))

# Plot test points
plt.scatter(X_test[:, 0], X_test[:, 1], c=predictions, cmap='viridis', marker='o', s=100, alpha=0.5, label='Test Data')

# Plot a "New" point (The "?" from Slide 3) - Taking the first test point
query_point = X_test[0].reshape(1, -1)
query_label = predictions[0]

# CORRECTED LINE BELOW (using LaTeX '$?$' to fix the error)
plt.scatter(query_point[:, 0], query_point[:, 1], c='red', marker=r'$?$', s=200, edgecolors='black', linewidth=2, label=f'Query Point (Predicted: {iris.target_names[query_label]})')

plt.title("THE FULL ARCHITECTURE: From Input to Decision")
plt.xlabel("Feature 1 (Scaled)")
plt.ylabel("Feature 2 (Scaled)")
plt.legend()
plt.grid(True, linestyle='--', alpha=0.6)
plt.show()













# ==========================================
# PLOT THE FLOWERS VISUALLY
# ==========================================
print("\n--- PLOTTING SAMPLE FLOWERS ---")

def plot_flower_diagram(ax, features, title, color='green'):
    """
    Draws a simplified flower diagram based on measurements.
    Features: [SepalLength, SepalWidth, PetalLength, PetalWidth]
    """
    sepal_len, sepal_wid, petal_len, petal_wid = features
    
    # Scale values for visualization (normalize to 0-1 range roughly)
    max_val = max(features) + 1
    
    # Draw Sepal (Outer leaves)
    # We draw an ellipse/oval shape based on sepal measurements
    from matplotlib.patches import Ellipse
    sepal = Ellipse((0, 0.2), width=sepal_wid/2, height=sepal_len/2, 
                     edgecolor='green', facecolor='lightgreen', alpha=0.7, linewidth=2)
    ax.add_patch(sepal)
    
    # Draw Petal (Inner flower) - The "Iris" part
    petal = Ellipse((0, 0.2), width=petal_wid/1.5, height=petal_len/1.5, 
                     edgecolor='purple', facecolor='violet', alpha=0.6, linewidth=2)
    ax.add_patch(petal)
    
    # Draw the stem
    ax.plot([0, 0], [-0.5, -1.5], color='green', linewidth=3)
    
    # Draw leaves on stem
    ax.plot([0, 0.5], [-1.0, -1.3], color='green', linewidth=2)
    ax.plot([0, -0.5], [-1.0, -1.3], color='green', linewidth=2)
    
    # Set limits and title
    ax.set_xlim(-2, 2)
    ax.set_ylim(-2, 2)
    ax.set_title(title)
    ax.axis('off')  # Hide axes for this artistic plot
    
    # Add measurement annotations
    ax.annotate(f"Sepal: {features[0]:.1f}cm x {features[1]:.1f}cm", 
                xy=(-0.5, 0.5), xytext=(-1.8, 1.2),
                arrowprops=dict(arrowstyle='->', color='green'))
    ax.annotate(f"Petal: {features[2]:.1f}cm x {features[3]:.1f}cm", 
                xy=(0.5, 0.3), xytext=(1.0, 1.2),
                arrowprops=dict(arrowstyle='->', color='purple'))

# Create a figure with 4 subplots for 4 different flowers
fig, axes = plt.subplots(2, 2, figsize=(12, 10))
fig.suptitle("IRIS FLOWER BLUEPRINTS (Based on Actual Measurements)", fontsize=16, weight='bold')

# Pick 4 sample flowers from the dataset (indices 0, 50, 100, 149 for variety)
sample_indices = [0, 50, 100, 149]  # One of each class roughly

for i, ax in enumerate(axes.flat):
    idx = sample_indices[i]
    features = X[idx]  # Get raw measurements in cm
    species = iris.target_names[y[idx]]
    
    # Create a blueprint-styled title
    title = f"Class: {species}\nID: {idx}"
    
    # Plot the flower diagram
    plot_flower_diagram(ax, features, title)
    
    # Add grid lines for the "blueprint" look
    ax.grid(True, linestyle='--', alpha=0.3)

plt.tight_layout()
plt.show()