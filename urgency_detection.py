import re

# List of words and phrases indicating urgency
URGENCY_KEYWORDS = [

    # Urgency-related words
    "urgent",
    "urgency",
    "immediately",
    "immediate",

    # Requests for quick action
    "act now",
    "respond now",
    "take action now",
    "without delay",
    "as soon as possible",

    # Immediate action requirements
    "action required",
    "immediate action",
    "respond immediately",

    # Time pressure and deadlines
    "within 24 hours",
    "within 48 hours",
    "within 7 days",
    "before midnight",
    "deadline",
    "time sensitive",

    # Warnings and final notices
    "final notice",
    "last warning",
    "failure to respond",
    "unless you respond",

    # Account-related threats
    "account suspended",
    "account will be suspended",
    "account blocked",
    "account locked",
    "avoid suspension",

    # Service and access threats
    "access will be restricted",
    "service will be interrupted",

    # Expiration-related phrases
    "expires today",
    "will expire",

    # Medical-related urgency phrases
    "critical medical alert",
    "immediate medical attention",
    "urgent test results",
    "emergency notification",
    "your medical record is on hold",
    "prescription expires today",
    "immediate treatment required",
    "urgent lab results",
    "medical account suspended",
    "verify your health information immediately"
]


# Function to detect urgency indicators and calculate the score
def detect_urgency(email_text):

    # Convert the text to lowercase and remove punctuation
    # This makes searching for words and phrases easier
    text = re.sub(r"[^a-z0-9]+", " ", email_text.lower())

    # Initialize an empty list to store detected urgency indicators
    detected_words = []

    # Check each word or phrase in the list
    for keyword in URGENCY_KEYWORDS:

        # Normalize the keyword using the same method as the email text
        normalized_keyword = re.sub(
            r"[^a-z0-9]+", " ", keyword.lower()
        )

        # Create a pattern to search for the complete phrase
        pattern = r"\b" + normalized_keyword + r"\b"

        # Check if the keyword exists in the email text
        if re.search(pattern, text):

            # Store the detected keyword
            detected_words.append(keyword)

    # Check whether at least one urgency indicator was detected
    is_urgent = len(detected_words) > 0

    # Assign 2 points if urgency is detected, otherwise 0 points
    score = 2 if is_urgent else 0

    # Create a justification explaining the detection result
    if is_urgent:

        justification = (
            "Urgency indicators were detected: "
            + ", ".join(detected_words)
            + ". The email receives 2 points for urgency."
        )

    else:

        justification = (
            "No urgency indicators were detected. "
            "The email receives 0 points for urgency."
        )

    # Return all detection results
    return {
        "detected": is_urgent,
        "indicators": detected_words,
        "score": score,
        "justification": justification
    }
