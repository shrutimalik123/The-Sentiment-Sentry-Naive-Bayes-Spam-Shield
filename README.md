# 🛡️ The Sentiment Sentry: Naive Bayes Spam Shield

An interactive Machine Learning simulation designed to teach **Natural Language Processing (NLP)** and **Conditional Probabilities** from scratch. You play as a Cybersecurity Engineer building a text-classification firewall for a hospital network, utilizing Bayes' Theorem to separate safe operational messages from malicious phishing attempts[span_0](start_span)[span_0](end_span)[span_1](start_span)[span_1](end_span).

## 🎓 Learning Objectives

This project focuses on teaching:
* **Naive Bayes Classification:** A probabilistic classification algorithm that assumes all input features (words) are independent of one another[span_2](start_span)[span_2](end_span)[span_3](start_span)[span_3](end_span).
* **Bag of Words Representation:** A text processing technique that counts word frequencies while disregarding grammatical structure and word order.
* **Laplace Smoothing (+1):** A critical normalization technique that prevents the model's math from crashing or outputting zero when encountering novel words during live deployment.
* **Prior vs. Posterior Probability:** Adjusting initial baseline probabilities (Priors) by multiplying incoming structural evidence to calculate final outcomes (Posteriors).

---

## ✨ Features

* **Cybersecurity Domain Narrative:** Converts abstract text classification equations into a tangible, high-stakes phishing defense game.
* **Mathematical Breakdowns:** Prints the calculated `P(Word | Class)` strings step-by-step to show how the final spam scores compound.
* **Interactive Threshold Configuration:** Lets users input unique base priors to simulate high-risk environments where spam attacks are highly prevalent.
* **Pure Python Architecture:** Runs instantly in any standard terminal without requiring complex installation configurations or bulky statistical frameworks.

---

## 🚀 How to Run the Game

### 1. Prerequisites
You only need **Python 3** installed.

### 2. Setup and Execution
1.  **Clone the Repo:**
    
```bash
    git clone [https://github.com/YOUR_USERNAME/sentiment-sentry-naive-bayes.git](https://github.com/YOUR_USERNAME/sentiment-sentry-naive-bayes.git)
    cd sentiment-sentry-naive-bayes
    ```
2.  **Save the Code:** Save the provided script as `spam_shield.py`.
3.  **Run the Script:**
    
```bash
    python spam_shield.py
    ```

### 3. Gameplay Instructions
1.  **Examine the Database:** Look at the historical word counts across known Spam and Safe databases.
2.  **Input Prior Baseline:** Set the probability threshold reflecting your general environmental threat level.
3.  **Intercept Email Data:** Review the message intercepted by the firewall filter.
4.  **Evaluate the Action:** Observe the comparative mathematical scores to verify if the firewall correctly allowed or blocked the email transmission.

---

## 🧠 Code Structure Highlights

### Laplace Smoothing Equation
This calculation adds `1` to the numerator and the total vocabulary length to the denominator, protecting the network from catastrophic zero-multiplication glitches.

```python
p_word_given_spam = (word_spam_count + 1) / (total_spam_words + len(spam_word_counts))
