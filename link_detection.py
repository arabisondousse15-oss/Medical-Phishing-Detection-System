def check_links(message):

    # List of suspicious words
    words = [
        "login", "verify", "account", "signin", "confirm",
        "password", "reset", "update", "secure", "auth",
        "validate", "unlock", "recover", "credential",
        "otp", "2fa", "mfa", "pin", "token",
        "urgent", "alert", "warning", "suspended",
        "blocked", "expired", "action-required",
        "prescription", "appointment", "insurance", "billing",
        "payment", "invoice", "document", "download"
    ]

    # Initialize the score and the list of reasons
    score = 0
    justification = []
    suspicious_found = False

    # Split the email message into separate words
    links = message.split()

    # Check each word in the message
    for link in links:

        # Check if the word looks like a link
        if "http" in link.lower() or "www" in link.lower():

            # Check if the link uses HTTP instead of HTTPS
            if link.lower().startswith("http://"):
                score += 2
                justification.append("The link does not use HTTPS: " + link)

            # Search for suspicious words inside the link
            for word in words:

                if word in link.lower():

                    # Mark that a suspicious link was found
                    suspicious_found = True

                    # Store the suspicious link as a reason
                    justification.append("Suspicious link detected: " + link)

                    # Explain which word made the link suspicious
                    justification.append("The link contains: " + word)

                    break

    # Add only 1 points if one or more suspicious links were found
    if suspicious_found:
        score += 1

    # Return the score and the reasons
    return score, justification