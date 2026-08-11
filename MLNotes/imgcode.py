# ============================================
# FACE RECOGNITION USING PCA + SVM
# ============================================

import matplotlib.pyplot as plt

from sklearn.datasets import fetch_lfw_people
from sklearn.model_selection import train_test_split
from sklearn.decomposition import PCA
from sklearn.svm import SVC
from sklearn.metrics import accuracy_score
from sklearn.metrics import classification_report
from sklearn.metrics import confusion_matrix

# ============================================
# STEP 1 : Load Face Dataset
# ============================================

faces = fetch_lfw_people(
    min_faces_per_person=60,
    resize=0.4
)

print("Images Shape :", faces.images.shape)
print("Data Shape   :", faces.data.shape)
print("Classes      :", faces.target_names)

# ============================================
# STEP 2 : Display Sample Images
# ============================================

fig, ax = plt.subplots(2,5, figsize=(10,5))

for i, axi in enumerate(ax.flat):

    axi.imshow(
        faces.images[i],
        cmap="gray"
    )

    axi.set_title(
        faces.target_names[
            faces.target[i]
        ]
    )

    axi.axis("off")

plt.show()

# ============================================
# STEP 3 : Split Dataset
# ============================================

X_train, X_test, y_train, y_test = train_test_split(
    faces.data,
    faces.target,
    test_size=0.25,
    random_state=42
)

# ============================================
# STEP 4 : Apply PCA
# ============================================

pca = PCA(
    n_components=150,
    whiten=True,
    random_state=42
)

X_train_pca = pca.fit_transform(X_train)

X_test_pca = pca.transform(X_test)

print("\nOriginal Features :", X_train.shape[1])
print("Reduced Features  :", X_train_pca.shape[1])

# ============================================
# STEP 5 : Show Eigenfaces
# ============================================

fig, ax = plt.subplots(
    3,
    5,
    figsize=(8,6)
)

for i, axi in enumerate(ax.flat):

    axi.imshow(
        pca.components_[i].reshape(
            faces.images[0].shape
        ),
        cmap="gray"
    )

    axi.set_title("Eigenface")

    axi.axis("off")

plt.show()

# ============================================
# STEP 6 : Train SVM
# ============================================

model = SVC(
    kernel="rbf",
    class_weight="balanced"
)

model.fit(
    X_train_pca,
    y_train
)

# ============================================
# STEP 7 : Predict
# ============================================

prediction = model.predict(
    X_test_pca
)

# ============================================
# STEP 8 : Accuracy
# ============================================

accuracy = accuracy_score(
    y_test,
    prediction
)

print("\nAccuracy :", accuracy)

# ============================================
# STEP 9 : Classification Report
# ============================================

print("\nClassification Report\n")

print(
    classification_report(
        y_test,
        prediction,
        target_names=faces.target_names
    )
)

# ============================================
# STEP 10 : Confusion Matrix
# ============================================

print("\nConfusion Matrix\n")

print(
    confusion_matrix(
        y_test,
        prediction
    )
)

# ============================================
# STEP 11 : Show Predictions
# ============================================

fig, ax = plt.subplots(
    3,
    4,
    figsize=(10,8)
)

for i, axi in enumerate(ax.flat):

    axi.imshow(
        X_test[i].reshape(
            faces.images[0].shape
        ),
        cmap="gray"
    )

    predicted_name = faces.target_names[
        prediction[i]
    ]

    actual_name = faces.target_names[
        y_test[i]
    ]

    axi.set_title(
        f"P:{predicted_name}\nA:{actual_name}",
        fontsize=8
    )

    axi.axis("off")

plt.tight_layout()

plt.show()