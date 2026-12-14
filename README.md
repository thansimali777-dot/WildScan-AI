# WildScan AI – Wildlife Detection and Management System

WildScan AI is an AI-powered wildlife application developed using Django. It combines deep learning and Retrieval-Augmented Generation (RAG) to provide wildlife animal identification and wildlife-related information through an interactive platform.

## Features

### User Module

- User registration and login.
- Upload wildlife images for animal identification.
- AI-powered chatbot for wildlife-related questions.
- Browse wildlife places and packages.
- Book wildlife packages.
- View assigned tour guides.
- Submit ratings and reviews.
- Submit complaints.

### Admin Module

- Manage agents.
- Approve or reject agent registrations.
- Manage wildlife places.
- View user reviews.
- Manage complaints and replies.

### Agent Module

- Manage wildlife packages.
- Manage tour guides.
- View package bookings.
- Assign guides to bookings.
- View tour reports.
- View customer ratings.

### Guide Module

- View assigned bookings.
- Accept or reject assignments.
- Submit tour reports.

## AI Implementation

### Animal Image Classification

- Uses a ResNet50 deep learning model.
- Processes uploaded wildlife images.
- Predicts the animal species from the image.

### AI Wildlife Chatbot

- Uses Retrieval-Augmented Generation (RAG).
- Retrieves relevant information from a ChromaDB vector database.
- Uses Sentence Transformers for text embeddings.
- Uses Ollama with Gemma 3 1B to generate responses.
- Provides wildlife-related answers based on retrieved information.

## Technologies Used

- **Backend:** Python, Django
- **Deep Learning:** TensorFlow, Keras, ResNet50
- **Generative AI:** Ollama, Gemma 3 1B
- **RAG Framework:** LangChain
- **Vector Database:** ChromaDB
- **Embeddings:** Sentence Transformers
- **Database:** MySQL
- **Frontend:** HTML, CSS, JavaScript

## Project Objective

The objective of WildScan AI is to combine artificial intelligence with wildlife management to make animal identification, wildlife information access, and wildlife tour management easier through a single web application.
