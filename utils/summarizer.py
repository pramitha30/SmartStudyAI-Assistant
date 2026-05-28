def summarize_text(text):

    if text.strip() == "":

        return "No text available."

    sentences = text.split(".")

    summary = []

    for sentence in sentences[:8]:

        if sentence.strip():

            summary.append(
                sentence.strip()
            )

    return ". ".join(summary)