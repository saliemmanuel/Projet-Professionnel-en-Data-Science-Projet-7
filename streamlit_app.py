import streamlit as st
import cv2
from deepface import DeepFace

# Dictionnaire de traduction des émotions
emotion_translation = {
    'angry': 'en colere',
    'disgust': 'dégoût',
    'fear': 'peur',
    'happy': 'heureux',
    'sad': 'triste',
    'surprise': 'surpris',
    'neutral': 'neutre'
}

# Titre de la page
st.title("🎭 Détecteur d'Émotions")

# Placeholder pour afficher la vidéo
frame_placeholder = st.empty()

# Bouton pour arrêter
stop_button = st.button("Arrêter la détection")

# Initialize webcam capture
cap = cv2.VideoCapture(0)

while not stop_button:
    # Capture frame-by-frame from the webcam
    ret, frame = cap.read()
    
    if not ret:
        st.error("Impossible de lire la webcam")
        break

    # Analyze the current frame for emotion
    try:
        result = DeepFace.analyze(frame, actions=['emotion'], enforce_detection=False)

        # Check if the result is a list and has elements
        if isinstance(result, list) and len(result) > 0:
            # Extract the first result (if multiple faces are detected)
            first_result = result[0]

            # Get the predicted emotion and its confidence score
            dominant_emotion = first_result['dominant_emotion']
            emotion_scores = first_result['emotion']

            # Traduire l'émotion dominante
            dominant_emotion_fr = emotion_translation.get(dominant_emotion, dominant_emotion)

            # Filter emotions to include only happy, neutral, and surprise
            filtered_emotions = {key: emotion_scores[key] for key in ['happy', 'neutral', 'surprise'] if key in emotion_scores}

            # Display the dominant emotion on the frame (en français)
            cv2.putText(frame, f"Emotion: {dominant_emotion_fr}", (50, 50), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)

            # Optionally, display the filtered emotions with their confidence scores (en français)
            for i, (emotion, score) in enumerate(filtered_emotions.items()):
                emotion_fr = emotion_translation.get(emotion, emotion)
                text = f"{emotion_fr}: {score:.2f}%"
                cv2.putText(frame, text, (50, 100 + i * 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 255), 2, cv2.LINE_AA)

        else:
            print("No faces detected.")

    except Exception as e:
        print(f"Error in DeepFace analysis: {e}")

    # Convertir BGR (OpenCV) vers RGB (Streamlit)
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    
    # Afficher le frame dans Streamlit (remplace cv2.imshow)
    frame_placeholder.image(frame_rgb, channels="RGB", use_container_width=True)

# Release the webcam
cap.release()
st.success("Détection arrêtée")