# 🇳🇬 NYSC FAQ Chatbot

An AI/ML-powered FAQ chatbot developed as a 3MTT AI/ML project to help users quickly find reliable information about the **National Youth Service Corps (NYSC)**.

The chatbot uses Natural Language Processing (NLP) and information retrieval to match a user's question with the most relevant FAQ in an NYSC knowledge base and return the corresponding answer.

---

## 📌 Project Overview

Finding accurate information about NYSC can require users to search through different webpages, portals, FAQs, and service resources.

The **NYSC FAQ Chatbot** provides a simple conversational interface where users can ask questions in natural language and receive relevant answers from a structured NYSC FAQ knowledge base.

Where applicable, the chatbot also provides direct links to relevant official NYSC websites and portals.

---

## 🎯 Project Objectives

The objectives of the project are to:

1. Develop an NLP-based chatbot for NYSC frequently asked questions.
2. Create a structured knowledge base containing NYSC FAQs and verified answers.
3. Use machine-learning-based text representation to identify the most relevant FAQ.
4. Provide users with quick and understandable answers.
5. Provide direct access to relevant official NYSC portals and online services.
6. Evaluate the performance of the chatbot using previously unseen test questions.

---

## ✨ Key Features

- 🇳🇬 NYSC-specific FAQ knowledge base
- 💬 Natural-language question answering
- 🔎 TF-IDF-based text representation
- 📐 Cosine similarity for FAQ retrieval
- 📚 106 NYSC FAQs in the master knowledge base
- 🧪 212 held-out test questions for model evaluation
- 🔗 Direct links to relevant official NYSC resources
- ⚠️ Fallback response for questions outside the knowledge base
- 🖥️ Interactive Streamlit web interface
- 📂 FAQ category information
- 📱 Simple and user-friendly interface

---

## 🧠 How the Chatbot Works

The chatbot uses a **retrieval-based NLP approach** rather than generating answers from scratch.

The workflow is:

```text
User Question
      │
      ▼
Text Preprocessing
      │
      ▼
TF-IDF Vectorization
      │
      ▼
Cosine Similarity
      │
      ▼
Most Relevant FAQ
      │
      ▼
Retrieve Verified Answer
      │
      ├──────────────► Official NYSC Link
      │
      ▼
Display Response