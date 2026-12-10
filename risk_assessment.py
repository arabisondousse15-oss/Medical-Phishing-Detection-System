def assess_risk(password_score, urgency_score, sender_score, link_score):

    # Calculate the total risk score
    total_score = password_score + urgency_score + sender_score + link_score

    # Classify the email according to its total score
    if total_score <= 3:
        classification = "Low Risk"

    elif total_score <= 6:
        classification = "Medium Risk"

    else:
        classification = "High Risk"



    # Return the total score and classification
    return total_score, classification