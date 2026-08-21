import re
def preprocess_text(text):
    """
    Clean and normalize conversational input while
    preserving programming-language names.
    """
    text = text.lower()
    # Normalize common variations
    text = text.replace("node js", "node.js")
    text = text.replace("nodejs", "node.js")
    text = text.replace("scikit learn", "scikit-learn")
    text = text.replace("machine-learning", "machine learning")
    text = text.replace("deep-learning", "deep learning")

    # Keep letters, numbers and symbols useful for technologies
    text = re.sub(r"[^\w\s+#.\-]", " ", text)
    # re.sub() is used for replacing.^ is negation.\w means word characters like letters,numbers and underscore
    # .\s means whitespaces.we use r" for raw string so that \ doesnt get treated as escape sequence
    # and is and doesnt cause problem with regex/regular expression.
    # Remove repeated spaces
    text = re.sub(r"\s+", " ", text)
    # + means one or more white space
    return text.strip()