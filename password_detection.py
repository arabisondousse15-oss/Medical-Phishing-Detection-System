import re

# List of suspicious phrases related to password requests
SUSPICIOUS_PASSWORD_PHRASES = [

    # Direct requests for passwords
    "enter your password",
    "provide your password",
    "confirm your password",
    "verify your password",
    "submit your password",
    "re-enter your password",
    "send us your password",
    "share your password",
    "type your password",
    "input your password",

    # Password requests to access an account or service
    "password to continue",
    "password to proceed",
    "password to access your account",
    "enter password to login",
    "enter your password to login",
    "password required to continue",

    # Requests to update or reset passwords
    "update your password",
    "change your password",
    "reset your password",
    "renew your password",
    "create a new password",
    "set a new password",
    "your password has expired",

    # Requests to verify account credentials
    "verify your login credentials",
    "confirm your login credentials",
    "validate your credentials",
    "provide your login credentials",
    "submit your credentials",
    "enter your login credentials",

    # Requests to confirm account security
    "verify your account password",
    "confirm your account password",
    "authenticate your account",
    "complete password verification",
    "password verification required"
]


# Function to detect password requests in the email
def check_password(email_text):

    # Convert the email text to lowercase and remove punctuation
    # This makes the search easier and more accurate
    text = re.sub(r"[^a-z0-9]+", " ", email_text.lower())

    # Initialize an empty list to store detected phrases
    detected_phrases = []

    # Check each suspicious phrase in the list
    for phrase in SUSPICIOUS_PASSWORD_PHRASES:

        # Normalize the phrase using the same method as the email text
        normalized_phrase = re.sub(
            r"[^a-z0-9]+", " ", phrase.lower()
        )

        # Create a pattern to search for the complete phrase
        pattern = r"\b" + normalized_phrase + r"\b"

        # Check if the suspicious phrase exists in the email
        if re.search(pattern, text):

            # Store the detected phrase
            detected_phrases.append(phrase)

    # Check whether at least one suspicious phrase was detected
    is_detected = len(detected_phrases) > 0

    # Assign 3 points if a password request is detected
    # Otherwise, assign 0 points
    score = 3 if is_detected else 0

    # Create a justification explaining the detection result
    if is_detected:

        justification = (
            "Password request detected: "
            + ", ".join(detected_phrases)
            + ". The email receives 3 points for password detection."
        )

    else:

        justification = (
            "No password request was detected. "
            "The email receives 0 points for password detection."
        )

    # Return all detection results
    return {
        "detected": is_detected,
        "indicators": detected_phrases,
        "score": score,
        "justification": justification
    }