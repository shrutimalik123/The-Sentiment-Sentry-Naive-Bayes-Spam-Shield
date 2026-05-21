def naive_bayes_spam_game():
    # 1. Scenario: Cybersecurity Firewall
    print("--- 🛡️ THE SENTIMENT SENTRY: NAIVE BAYES SIM 🛡️ ---")
    print("Mission: Build a text-classification firewall to block phishing emails.")
    print("Goal: Use conditional word probabilities to calculate if a message is Spam or Safe.")

    # 2. Historical Training Data (Prior Knowledge)
    # We count how many times suspicious words appear in known Spam vs. known Safe emails
    print("\n--- 🖥️ HISTORICAL FIREWALL TELEMETRY (TRAINING DATA) ---")
    
    # Word frequency tables
    spam_word_counts = {"urgent": 4, "money": 5, "patient": 1, "update": 2}
    safe_word_counts = {"urgent": 1, "money": 0, "patient": 6, "update": 4}
    
    total_spam_words = sum(spam_word_counts.values())
    total_safe_words = sum(safe_word_counts.values())

    print(f"Spam Corpus Database: {dict(spam_word_counts)} (Total words: {total_spam_words})")
    print(f"Safe Corpus Database: {dict(safe_word_counts)} (Total words: {total_safe_words})")

    # 3. Game Inputs: The Intercept (Prior Probabilities)
    print("\n--- STEP 1: SET PRIOR PROBABILITIES ---")
    print("What is the general baseline probability that any incoming email is spam? (Before reading it)")
    try:
        prior_spam = float(input("Enter Prior Spam Probability (e.g., 0.5 for 50%): "))
        if not (0.0 < prior_spam < 1.0):
            raise ValueError
    except ValueError:
        prior_spam = 0.5
    
    prior_safe = 1.0 - prior_spam

    # 4. Incoming Intercepted Email
    incoming_message = "urgent patient update"
    print(f"\n--- 🚨 FIREWALL ALERT: INCOMING MESSAGE INTERCEPTED ---")
    print(f"Message Content: \\"{incoming_message}\\"")

    # 5. The Math: Calculating Class Likelihoods
    # Tokenizing the message into individual features (words)
    tokens = incoming_message.split()
    
    # Starting our probability scores with our initial baseline priors
    spam_score = prior_spam
    safe_score = prior_safe

    print(f"\n--- 📊 PROCESSING CONDITIONAL PROBABILITIES ---")
    
    for word in tokens:
        # Calculate P(Word | Spam) with Laplace Smoothing (+1) to avoid multiplying by zero
        word_spam_count = spam_word_counts.get(word, 0)
        p_word_given_spam = (word_spam_count + 1) / (total_spam_words + len(spam_word_counts))
        spam_score *= p_word_given_spam
        
        # Calculate P(Word | Safe) with Laplace Smoothing
        word_safe_count = safe_word_counts.get(word, 0)
        p_word_given_safe = (word_safe_count + 1) / (total_safe_words + len(safe_word_counts))
        safe_score *= p_word_given_safe
        
        print(f"Word: '{word}' -> P(Word|Spam) = {p_word_given_spam:.4f} | P(Word|Safe) = {p_word_given_safe:.4f}")

    # 6. Classification Output
    print(f"\n--- 🖥️ FINAL SCORE COMPARISON ---")
    print(f"Relative Spam Score: {spam_score:.6f}")
    print(f"Relative Safe Score: {safe_score:.6f}")

    if spam_score > safe_score:
        prediction = "⛔ SPAM (BLOCKED)"
    else:
        prediction = "✅ SAFE (DELIVERED)"

    print(f"Firewall Action: {prediction}")

    # 7. Ground Truth Evaluation
    # Because the word "patient" heavily outweighs "urgent" in our training data, it should be safe.
    actual_truth = "✅ SAFE (DELIVERED)"
    
    if prediction == actual_truth:
        print("\n🏆 SUCCESS: Your Naive Bayes filter accurately categorized the email!")
        print("The doctor received the critical patient update without clicking on phishing links.")
    else:
        print("\n💥 FAILURE: Misclassification error! The security filter configuration failed.")

if __name__ == "__main__":
    naive_bayes_spam_game()
