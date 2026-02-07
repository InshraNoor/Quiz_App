# Easy Quiz App in Python

questions = [
    ["Pakistan ka capital kya hai?", "A) Lahore", "B) Islamabad", "C) Karachi", "D) Quetta", "B"],
    ["Python kis type ki language hai?", "A) Low level", "B) High level", "C) Machine", "D) Assembly", "B"],
    ["CPU ka full form kya hai?", "A) Central Process Unit", "B) Central Processing Unit", "C) Control Program Unit", "D) Computer Power Unit", "B"],
    ["Python me comment kis sign se hota hai?", "A) //", "B) <!-- -->", "C) #", "D) /* */", "C"]
]

score = 0

print("===================================")
print("      🎯 Welcome to Quiz App 🎯     ")
print("===================================\n")

for q in questions:
    print(q[0])
    print(q[1])
    print(q[2])
    print(q[3])
    print(q[4])

    ans = input("Apna answer likho (A/B/C/D): ").upper()

    if ans == q[5]:
        print("Correct! ✅\n")
        score += 1
    else:
        print("Wrong! ❌\n")

print("===================================")
print("           🏁 Quiz Finished         ")
print("===================================")
print("Your Score:", score, "/", len(questions))

if score == len(questions):
    print("Excellent! 🎉")
elif score >= 2:
    print("Good! 👍")
else:
    print("Practice more 💪")

