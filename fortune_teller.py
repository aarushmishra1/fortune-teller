import random


def get_answer(answer_number):
    if answer_number == 1:
        return ("yes")
    elif answer_number == 2:
        return ("no")
    elif answer_number == 3:
        return ("maybe")
    elif answer_number == 4:
        return ("obv not")
    elif answer_number == 5:
        return ("idk")


print("ask a question:")
input("--->")

r = random.randint(1, 5)
fortune = get_answer(r)
print(fortune)
