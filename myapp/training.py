import tensorflow as tf
import json
import os

path = os.path.join(os.path.dirname(__file__), '..', 'resnet50 animal classification compatible.keras')

model = tf.keras.models.load_model(
    path,
    custom_objects={
        'preprocess_input': tf.keras.applications.resnet50.preprocess_input
    },
    safe_mode=False
)

with open(os.path.join(os.path.dirname(__file__), '..', 'class_names (1).json'), 'r') as file:
    classes = json.load(file)

print("Model Loaded Successfully")
print("Classes:", classes)