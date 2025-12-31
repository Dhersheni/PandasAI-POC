from askdf import AskDF

asker = AskDF("Employers_data.csv")

questions = [
    "Who has the highest salary?",
    "What is the average age of employees?",
    "List all employees in the IT department",
    "Who has the least experience?"
]

for q in questions:
    try:
        answer = asker.ask(q)
        print(f"Q: {q}")
        print(f"A: {answer}\n")
    except Exception as e:
        print(f"Error with question '{q}': {e}\n")
