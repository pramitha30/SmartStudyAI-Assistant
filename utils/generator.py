def generate_answer(context, question):

    question_lower = question.lower()

    greetings = [

        "hi",
        "hello",
        "hey",
        "good morning",
        "good evening",
        "how are you"

    ]

    if question_lower in greetings:

        return "Hey 👋 I'm SmartStudy AI. Upload notes or ask me anything."

    if "who are you" in question_lower:

        return "I'm SmartStudy AI 🤖. I help with notes, summaries, quizzes, and answering questions."

    if context.strip() == "":

        return "I couldn't find relevant information in uploaded notes."

    response = f"""

Here's what I found:

{context[:700]}

Hope this helps 😊

"""

    return response