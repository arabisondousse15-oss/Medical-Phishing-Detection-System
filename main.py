from password_detection import check_password
from urgency_detection import detect_urgency
from sender_detection import sender_detection
from link_detection import check_links
from risk_assessment import assess_risk


def main():

    print("\n===== MEDICAL PHISHING DETECTION SYSTEM =====")

    sender_email = input("\nEnter sender email: ")

    # Read the complete email message
    print("\nEnter email message:")
    print("(Press Enter twice on empty lines to finish)")

    lines = []
    empty_lines = 0

    while True:
        line = input()

        if line == "":
            empty_lines += 1

            if empty_lines == 2:
                break

            lines.append("")

        else:
            empty_lines = 0
            lines.append(line)

    email_text = "\n".join(lines)

    # 1. Password Detection
    password_result = check_password(email_text)
    password_score = password_result["score"]

    print("\n========== PASSWORD DETECTION ==========")
    print("Score:", password_score, "/ 3")
    print("Justification:", password_result["justification"])

    # 2. Urgency Detection
    urgency_result = detect_urgency(email_text)
    urgency_score = urgency_result["score"]

    print("\n========== URGENCY DETECTION ==========")
    print("Score:", urgency_score, "/ 2")
    print("Justification:", urgency_result["justification"])

    # 3. Sender Detection
    sender_result = sender_detection(sender_email)

    if isinstance(sender_result, str):
        print("\nSender Error:", sender_result)
        return

    sender_score, sender_justification = sender_result

    print("\n========== SENDER DETECTION ==========")
    print("Score:", sender_score, "/ 2")
    print("Justification:", sender_justification)

    # 4. Link Detection
    link_score, link_justification = check_links(email_text)

    print("\n========== LINK DETECTION ==========")
    print("Score:", link_score, "/ 3")
    print("Justification:", link_justification)

    # 5. Final Risk Assessment
    total_score, classification = assess_risk(
        password_score,
        urgency_score,
        sender_score,
        link_score
    )

    print("\n========== FINAL REPORT ==========")

    print("Password Score:", password_score, "/ 3")
    print("Urgency Score:", urgency_score, "/ 2")
    print("Sender Score:", sender_score, "/ 2")
    print("Link Score:", link_score, "/ 3")

    print("----------------------------------")
    print("Total Score:", total_score, "/ 10")
    print("Final Classification:", classification)

    print("==================================")


if __name__ == "__main__":
    main()



