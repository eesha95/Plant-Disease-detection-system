import streamlit as st # type: ignore
import tensorflow as tf
import numpy as np
import os
import pathlib


#window relative path
# train_dir = pathlib.Path('C:\Users\eesha\OneDrive\Desktop\SIH plant_project\SIH plant_project\train')
# valid_dir = pathlib.Path('C:\Users\eesha\OneDrive\Desktop\SIH plant_project\SIH plant_project\valid')

# all_images = list(train_dir.glob('*/*.jpg'))+ list(valid_dir.glob('*/*.jpg'))
# TensorFlow Model Prediction
def model_prediction(test_image):
    model = tf.keras.models.load_model("trained_plant_disease_model.keras")
    image = tf.keras.preprocessing.image.load_img(test_image, target_size=(256,256))
    input_arr = tf.keras.preprocessing.image.img_to_array(image)
    input_arr = np.array([input_arr])
    predictions = model.predict(input_arr)
    return np.argmax(predictions)

# Sidebar
st.sidebar.title("Dashboard")
app_mode = st.sidebar.selectbox("Select Page", ["Home", "About", "Disease Detection"])

# Main Page
if app_mode == "Home":
    st.header("PLANT DISEASE DETECTIOIN SYSTEM")
    st.markdown("""
    Welcome to the Plant Disease Detection System! 🌿🔍
    
    Our mission is to help in identifying plant diseases efficiently. Upload an image of a plant, and our system will analyze it to detect any signs of diseases. Together, let's protect our crops and ensure a healthier harvest!

    ### How It Works
    1. *Upload Image:* Go to the *Disease Detection* page and upload an image of a plant with suspected diseases.
    2. *Analysis:* Our system will process the image using advanced algorithms to identify potential diseases.
    3. *Results:* View the results and recommendations for further action.

    ### Why Choose Us?
    - *Accuracy:* Our system utilizes state-of-the-art machine learning techniques for accurate disease detection.
    - *User-Friendly:* Simple and intuitive interface for seamless user experience.
    - *Fast and Efficient:* Receive results in seconds, allowing for quick decision-making.

    ### Get Started
    Click on the *Disease Detection* page in the sidebar to upload an image and experience the power of our Plant Disease Detection System!

    ### About Us
    Learn more about the project, our team, and our goals on the *About* page.
    """)

# About Project
elif app_mode == "About":
    st.header("About")
    st.markdown("""
                #### About Dataset
                This dataset is recreated using offline augmentation from the original dataset. The original dataset can be found on this GitHub repo.
                This dataset consists of about 35K RGB images of healthy and diseased crop leaves, categorized into 15 different classes. The total dataset is divided into an 80/20 ratio of training and validation set, preserving the directory structure.
                A new directory containing 33 test images is created later for prediction purposes.
                #### Content
                1. train (28,000 images)
                2. test (33 images)
                3. validation (7,000 images)
                """)

# Prediction Page
elif app_mode == "Disease Detection":
    st.header("Disease Detection")
    test_image = st.file_uploader("Choose an Image:")
    # image = pathlib.Path(test_image)
    
    if test_image is not None:
        if st.button("Show Image"):
            st.image(test_image, width=400, use_column_width=True)
        
        # Predict button
        if st.button("Predict"):
            st.write("Our Prediction")
            result_index = model_prediction(test_image)
            
            # Reading Labels
            class_name = [
                'Apple___Apple_scab', 'Apple___Black_rot', 'Apple___healthy',
                'Grape___Black_rot', 'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)', 'Grape___healthy',
                'Pepper,_bell___Bacterial_spot', 'Pepper,_bell___healthy',
                'Potato___Early_blight', 'Potato___Late_blight', 'Potato___healthy',
                'Tomato___Early_blight', 'Tomato___Late_blight', 'Tomato___Tomato_mosaic_virus', 'Tomato___healthy'
            ]
            
            prediction = class_name[result_index]
            st.success(f"Model predicts it's a {prediction}")
            
            # Cure and Treatment Information
            treatment_info = {
                'Apple___Apple_scab': '''Apple scab is a fungal disease caused by Venturia inaequalis that affects apple leaves 
                and fruit, especially in cool, moist conditions. To treat it, remove infected parts, improve air circulation, 
                use drip irrigation, apply targeted fungicides, clean tools, and clear debris. Prevent it by choosing resistant apple 
                varieties, planting in well-ventilated areas, avoiding overhead watering, maintaining soil health, and regular pruning. 
                To stop the spread, clean tools and equipment, wash hands and clothes, isolate infected plants, and monitor and treat 
                regularly.''',

                'Apple___Black_rot': '''Apple black rot, caused by the fungus Botryosphaeria obtusa, affects apple trees by causing dark lesions on fruit, leaves, and branches.
                  The disease thrives in warm, wet conditions and can spread through infected plant debris and unpruned trees. To manage and prevent the spread of black rot, 
                  practice effective pruning by removing and destroying affected parts of the tree, maintain sanitation by cleaning up fallen fruit and debris, and apply
                    fungicides as a preventive measure during wet periods. Additionally, consider planting resistant apple varieties and avoid overhead watering to 
                    reduce humidity and minimize fungal growth.''',

                'Apple___healthy': "No treatment needed.",

                'Grape___Black_rot':'''Grape black rot, caused by the fungus Guignardia bidwellii, results in dark, sunken lesions on grapes, leaves, and stems.
                  To manage and prevent the disease, remove and destroy infected plant parts and fallen fruit, apply fungicides regularly, especially during wet weather,
                    and improve air circulation through proper pruning. Growing resistant grape varieties and avoiding overhead irrigation to keep foliage dry also 
                    help control the spread of the disease. ''',

                'Grape___Leaf_blight_(Isariopsis_Leaf_Spot)': '''Grape Leaf Blight, caused by the fungus Elsinoë ampelina, spreads in warm, 
                wet conditions through infected plant material, water splash, or wind. To treat it, apply fungicides containing copper or mancozeb and prune infected
                  leaves and branches. Prevent its spread by ensuring good air circulation, avoiding overhead irrigation, applying preventive fungicides during wet 
                  seasons, and promptly removing and destroying infected plant material.''',
                'Grape___healthy': "No treatment needed.",

                'Pepper,_bell___Bacterial_spot': ''' Pepper bacterial spot, caused by the bacterium Xanthomonas campestris, spreads through infected seeds,
                  water splash, and contaminated tools. To cure it, apply copper-based bactericides and remove infected plants. Prevent its spread by using disease-free 
                  seeds, practicing crop rotation, avoiding overhead watering, and sanitizing tools and equipment regularly.''',

                'Pepper,_bell___healthy': "No treatment needed.",

                'Potato___Early_blight': '''Potato early blight, caused by the fungus Alternaria solani, spreads through infected plant debris, wind, and rain. 
                To cure it, apply fungicides like chlorothalonil or mancozeb and remove infected plant parts. Prevent its spread by practicing crop rotation, 
                using resistant varieties, ensuring proper spacing for air circulation, and avoiding overhead irrigation.''',

                'Potato___Late_blight': '''Potato late blight, caused by the fungus Phytophthora infestans, spreads through infected plants, soil, and water, 
                especially in cool, wet conditions. To cure it, apply fungicides like chlorothalonil or copper-based sprays and remove infected plants. 
                Prevent its spread by using disease-free seeds, practicing crop rotation, ensuring proper spacing, and avoiding overhead watering.''',

                'Potato___healthy': "No treatment needed.",

                'Tomato___Early_blight': '''Tomato early blight is caused by the fungus Alternaria solani, which thrives in warm, 
                humid conditions. It spreads through infected plant debris, water splashes, wind, and contaminated tools. To cure and 
                manage early blight, fungicides can be applied at the first sign of infection. To prevent the spread, remove and destroy 
                infected plant material, practice crop rotation, and ensure proper plant spacing for good air circulation. Additionally, 
                avoid overhead watering to reduce moisture on the leaves, and disinfect gardening tools regularly to prevent contamination 
                between plants.''',

                'Tomato___Late_blight': '''Tomato late blight, caused by the fungus Phytophthora infestans, spreads rapidly in cool,
                  wet conditions through infected plants, soil, and water. To manage it, apply fungicides like chlorothalonil or 
                  copper-based sprays and remove infected plants. Prevent its spread by using disease-free seeds, practicing crop rotation, 
                  ensuring good air circulation, and avoiding overhead watering''',

                'Tomato___Tomato_mosaic_virus': '''Tomato mosaic virus spreads through infected seeds, plant material, contaminated tools, 
                and human handling. There is no cure for the virus, so management focuses on prevention. To stop its spread, use virus-free 
                seeds, practice crop rotation, disinfect tools regularly, and avoid handling plants when they are wet.
                Removing and destroying infected plants can also help prevent the virus from spreading further.''',

                'Tomato___healthy': "No treatment needed."
            }
            
            st.subheader("Treatment Information")
            st.write(treatment_info.get(prediction, "No treatment information available."))
