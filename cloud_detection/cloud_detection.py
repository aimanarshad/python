import streamlit as st
import numpy as np
import tensorflow as tf
from PIL import Image

# Load the trained cloud detection model
model = tf.keras.models.load_model('cloud_detection_model.h5', compile=False)

# Streamlit app title
st.title("☁️ Satellite Image Cloud Detection")

# File uploader widget to upload Sentinel-2 satellite images
uploaded_file = st.file_uploader("Upload a Sentinel-2 satellite image (.png, .jpg, .jpeg)", type=["png", "jpg", "jpeg"])

if uploaded_file is not None:
    # Open and resize the image to match the model input
    image = Image.open(uploaded_file).convert('RGB')
    image_resized = image.resize((256, 256))  # Resize to match model's input size

    # Display the uploaded image
    st.image(image_resized, caption='Uploaded Image (Resized)', use_column_width=True)

    # Preprocess the image before feeding it to the model
    img_array = np.array(image_resized) / 255.0  # Normalize the image
    img_input = np.expand_dims(img_array, axis=0)  # Add batch dimension

    # Predict the cloud mask using the model
    prediction = model.predict(img_input)[0, :, :, 0]  # Get the first channel
    predicted_mask = (prediction > 0.5).astype(np.uint8) * 255  # Binarize the mask

    # Show the predicted cloud mask
    st.subheader("Predicted Cloud Mask")
    st.image(predicted_mask, caption='Cloud Mask', use_column_width=True)

