
import pandas as pd

from chatbot import NYSCChatbot


# Load chatbot
chatbot = NYSCChatbot()

# Load test dataset
test_df = pd.read_csv("data/nysc_test.csv")

# Store predictions
predictions = []
scores = []

for question in test_df["test_question"]:

    result = chatbot.get_response(
        question,
        threshold=0.0
    )

    predictions.append(result["faq_id"])
    scores.append(result["similarity"])


# Add predictions to test dataframe
test_df["predicted_faq_id"] = predictions
test_df["similarity"] = scores

# Determine correctness
test_df["correct"] = (
    test_df["expected_faq_id"]
    == test_df["predicted_faq_id"]
)


# Calculate accuracy
accuracy = test_df["correct"].mean()


print("=" * 60)
print("NYSC FAQ CHATBOT MODEL EVALUATION")
print("=" * 60)

print(f"Total test questions: {len(test_df)}")
print(f"Correct predictions: {test_df['correct'].sum()}")
print(
    f"Incorrect predictions: "
    f"{(~test_df['correct']).sum()}"
)
print(f"Accuracy: {accuracy:.2%}")

print("=" * 60)


# Display incorrect predictions
errors = test_df[
    test_df["correct"] == False
]

if len(errors) > 0:

    print("\nExamples of incorrect predictions:")
    print("-" * 60)

    for _, row in errors.head(10).iterrows():

        print(f"\nQuestion: {row['test_question']}")
        print(f"Expected: {row['expected_faq_id']}")
        print(f"Predicted: {row['predicted_faq_id']}")
        print(f"Similarity: {row['similarity']:.3f}")


# Save evaluation results
test_df.to_csv(
    "evaluation_results.csv",
    index=False
)

print("\nEvaluation results saved to:")
print("evaluation_results.csv")