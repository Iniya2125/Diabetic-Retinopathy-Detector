import tensorflow as tf
import pandas as pd
import numpy as np
import os
import cv2
from sklearn.model_selection import train_test_split

# Parameters
IMG_SIZE = 300
BATCH_SIZE = 32
NUM_CLASSES = 5  # 0–4 DR severity classes

# Load CSV
df = pd.read_csv("expanded_labels.csv")
df['label'] = df['label'] - 1  
NUM_CLASSES = df['label'].nunique()

# Train/val split
train_df, val_df = train_test_split(df, test_size=0.2, random_state=42)

# Generator class
class FundusExpandedGenerator(tf.keras.utils.Sequence):
    def __init__(self, df, base_dir, batch_size=BATCH_SIZE, shuffle=True):
        self.df = df.reset_index(drop=True)
        self.base_dir = base_dir
        self.batch_size = batch_size
        self.shuffle = shuffle
        self.on_epoch_end()

    def __len__(self):
        return len(self.df) // self.batch_size

    def on_epoch_end(self):
        if self.shuffle:
            self.df = self.df.sample(frac=1).reset_index(drop=True)

    def __getitem__(self, index):
        batch_df = self.df.iloc[index*self.batch_size:(index+1)*self.batch_size]
        X, y = [], []
        for _, row in batch_df.iterrows():
            path = os.path.join(self.base_dir, row['image_path'])
            img = cv2.imread(path)
            if img is None:
                raise FileNotFoundError(f"Image not found: {path}")
            img = cv2.resize(img, (IMG_SIZE, IMG_SIZE))
            img = img / 255.0
            X.append(img)
            y.append(row['label'])
        return np.array(X), tf.keras.utils.to_categorical(y, num_classes=NUM_CLASSES)

# Directory where 'eye_001', 'eye_002', etc. are located
base_image_dir = r"C:\Users\iniya\OneDrive\Desktop\fundusimg"

# Load generators
train_gen = FundusExpandedGenerator(train_df, base_image_dir)
val_gen = FundusExpandedGenerator(val_df, base_image_dir, shuffle=False)

# Model using MobileNetV2
base_model = tf.keras.applications.MobileNetV2(
    input_shape=(IMG_SIZE, IMG_SIZE, 3),
    include_top=False,
    weights='imagenet'
)
base_model.trainable = False

model = tf.keras.Sequential([
    base_model,
    tf.keras.layers.GlobalAveragePooling2D(),
    tf.keras.layers.Dense(64, activation='relu'),
    tf.keras.layers.Dense(NUM_CLASSES, activation='softmax')
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

# Train the model
model.fit(train_gen, validation_data=val_gen, epochs=5)

# Save model
model.save("model-mobile-net-v2.h5")  # Save it after training

model = tf.keras.models.load_model("model-mobile-net-v2.h5")


