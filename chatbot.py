import pandas as pd
import difflib
from translate import detect_language, translate_to_english, translate_to_user

# Load FAQ
faq_df = pd.read_csv("faq.csv")

questions = faq_df["question"].str.lower().tolist()
answers = faq_df["answer"].tolist()


def generate_support_answer(question):

    question = question.lower()

    if "package" in question or "order" in question:
        return "Please check your tracking link or contact support if the order is delayed."

    if "cancel" in question:
        return "You can cancel the order from your orders section."

    if "password" in question:
        return "You can reset your password from the account settings page."

    if "payment" in question:
        return "Please contact your bank or try another payment method."

    if "track" in question:
        return "You can track your order using the tracking link sent to your email."

    return "Please contact customer support for further assistance."


def get_response(user_text):

    # detect language
    lang = detect_language(user_text)

    # translate to English
    english_text = translate_to_english(user_text).lower()

    # try FAQ matching
    match = difflib.get_close_matches(english_text, questions, n=1, cutoff=0.6)

    if match:
        index = questions.index(match[0])
        response = answers[index]

    else:
        response = generate_support_answer(english_text)

    # translate back to user language
    final_response = translate_to_user(response, lang)

    return final_response