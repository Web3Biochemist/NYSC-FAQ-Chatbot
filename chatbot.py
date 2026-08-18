
import re
import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


class NYSCChatbot:
    """
    Retrieval-based NYSC FAQ chatbot.

    Uses TF-IDF vectorization and cosine similarity
    to identify the FAQ most relevant to a user's question.
    """

    def __init__(self, faq_path="data/nysc_faq_master.csv"):

        # Load the NYSC FAQ knowledge base
        self.faq_df = pd.read_csv(faq_path)

        # Prepare the FAQ questions
        self.faq_df["clean_question"] = (
            self.faq_df["question"]
            .apply(self.preprocess_text)
        )

        # Create TF-IDF vectorizer
        self.vectorizer = TfidfVectorizer(
            ngram_range=(1, 2),
            stop_words="english",
            sublinear_tf=True
        )

        # Convert FAQ questions into numerical vectors
        self.tfidf_matrix = self.vectorizer.fit_transform(
            self.faq_df["clean_question"]
        )

    @staticmethod
    def preprocess_text(text):
        """Clean and normalize text."""

        text = str(text).lower()

        # Remove punctuation
        text = re.sub(r"[^\w\s]", " ", text)

        # Remove extra spaces
        text = re.sub(r"\s+", " ", text).strip()

        return text

    def get_response(self, user_question, threshold=0.25):

        # Clean user's question
        clean_question = self.preprocess_text(user_question)

        # Convert user question into TF-IDF vector
        question_vector = self.vectorizer.transform(
            [clean_question]
        )

        # Calculate cosine similarity
        similarity_scores = cosine_similarity(
            question_vector,
            self.tfidf_matrix
        ).flatten()

        # Identify best match
        best_index = similarity_scores.argmax()
        best_score = float(similarity_scores[best_index])

        # Retrieve FAQ
        faq = self.faq_df.iloc[best_index]

        # Confidence/fallback mechanism
        if best_score < threshold:

            return {
                "success": False,
                "answer": (
                    "I'm sorry, I couldn't find a reliable answer "
                    "to that question in my NYSC knowledge base. "
                    "Please try rephrasing your question or ask "
                    "about NYSC registration, mobilization, "
                    "orientation, PPA, CDS, relocation, "
                    "certification, or other NYSC services."
                ),
                "category": None,
                "faq_id": None,
                "similarity": best_score,
                "action_label": None,
                "action_url": None
            }

        # Return successful response
        return {
            "success": True,
            "answer": faq["answer"],
            "category": faq["category"],
            "faq_id": faq["faq_id"],
            "similarity": best_score,
            "action_label": faq["action_label"],
            "action_url": faq["action_url"]
        }


# Simple test when running this file directly
if __name__ == "__main__":

    chatbot = NYSCChatbot()

    result = chatbot.get_response(
        "What is CDS?"
    )

    print("FAQ ID:", result["faq_id"])
    print("Category:", result["category"])
    print("Similarity:", round(result["similarity"], 3))
    print("\nAnswer:")
    print(result["answer"])