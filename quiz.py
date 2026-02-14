print("Welcome to Quiz")
print("-----------------------")

score = 0

ans1 = input("1) Who developed the C programming language? ")
if ans1.lower() == "dennis ritchie":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is dennis ritchie")

ans2 = input("2) What does CPU stand for? ")
if ans2.lower() == "central processing unit":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is Central Processing Unit")

ans3 = input("3) Which data structure uses FIFO principle? ")
if ans3.lower() == "queue":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is Queue")

ans4 = input("4)  What is the full form of RAM? ")
if ans4.lower() == "random access memory":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is Random Access Memory")

ans5 = input("5) Which protocol is used to transfer web pages? ")
if ans5.lower() == "http":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is HTTP")

ans6 = input("6) What does SQL stand for? ")
if ans6.lower() == "structured query language":
    print("Correct!")
    score = score + 1
else:
    print("Wrong! Correct answer is Structured Query Language")

print("\nFinal Score:", score, "/ 6")
print("\nQuiz Completed Successfully.")
