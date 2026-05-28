import random

def generate_quiz(text):

    lines = [

        line.strip()

        for line in text.split(".")

        if len(line.strip()) > 40

    ]

    selected = random.sample(

        lines,

        min(5,len(lines))

    )

    quiz = ""

    for i,line in enumerate(selected):

        quiz += f"""

📝 Question {i+1}

{line} ?

A) Option A
B) Option B
C) Option C
D) Option D

---------------------

"""

    return quiz