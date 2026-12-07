"""
Jack Kjar, Shreyas Sao, Ajay Shah
CSE 163
This file contains a script that runs all of our code for answering our
research questions.
"""
import question_1
import question_2
import question_3


def main() -> None:
    """
    Calls all of our research question functions.
    """
    question_1.main()
    question_2.main()
    question_3.main()
    print("Questions answered!")


if __name__ == "__main__":
    main()
