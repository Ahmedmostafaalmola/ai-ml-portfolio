# oop-quiz-game
 This Python project explores OOP concepts in a fun quiz format. Expect some newbie code bumps; I'm learning. Your feedback is appreciated as we dive into OOP together! 🐍🌟
<!DOCTYPE html>
<html>
<head>
    <title>Quiz Class Explanation</title>
</head>
<body>
    <h1>Quiz Class Explanation</h1>
    <p>This class represents a simple quiz game. It has the following methods:</p>
    <ul>
        <li><code>__init__(self)</code>: Initializes the quiz object with a starting score of 0.</li>
        <li><code>ask_answer(self, question, answers)</code>: Takes a question and a list of answers as input, presents the question and answers to the user, and returns the user's selected answer as a string.</li>
        <li><code>check_answer(self, given_answer, correct_answer)</code>: Compares the given answer to the correct answer. If they match, it increments the score by 20 and prints a congratulatory message. If they don't match, it prints a message indicating the answer was incorrect.</li>
        <li><code>show_result(self)</code>: Displays the final score and a corresponding grade based on the score. The grade ranges are as follows:
            <ul>
                <li>0-20: Fail</li>
                <li>20-60: Pass (S)</li>
            </ul>
        </li>
    </ul>
    <p>You can use this class to create and conduct a quiz with multiple-choice questions.</p>
</body>
</html>
