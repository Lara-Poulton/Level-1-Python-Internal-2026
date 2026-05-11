'''Level 1 computer program internal - quiz on how Mount Maunganui/Mauao came to be. Lara Poulton'''

score = 100

# Quiz answers and questions
answers = {1:"a", 2:"d", 3:"a", 4:"b", 5:"c", 6:"d", 7:"a", 8:"b", 9:"b", 10:"c"}
quiz = {1:"1. What name does Mauao (Mount Maunganui) have in the beginning?\n"
        "a) He had no name (refered to as 'nameless one'/similar)\n"
        "b) Mananui\n"
        "c) Kawera\n"
        "d) Taranaki\n",
        2:"2. Who was the nameless one a slave to?\n"
        "a) Puwhenua\n"
        "b) Taranaki\n"
        "c) Mananui\n"
        "d) Otanewainuku\n",
        3: "3. What event caused to the nameless mountain to leave?\n"
        "a) He found out about Puwhenua's and Otanewainuku's love\n"
        "b) Otanewainuku wanted to kill him\n"
        "c) Puwhenua rejected him\n"
        "d) He wanted to be an explorer\n",
        4: "4. Who told the nameless mountain about Puwhenua and Otanewainuku?\n"
        "a) The patupaiarehe (forest fairies)\n"
        "b) The forest birds\n"
        "c) Te Marama (the moon)\n"
        "d) Puwhenua\n",
        5: "5. How did the patupaiarehe move the nameless mountain?\n"
        "a) They didn't (he walked beside them)\n"
        "b) With the power of friendship\n"
        "c) With magical ropes made of harakeke\n"
        "d) Pushing him with brute strength\n",
        6: "6. How was the Waimapu River created according to the story?\n"
        "a) Te Marama (the moon) crying into a valley for his friend\n"
        "b) The patupaiarehe's sweat from exertion filled up a valley\n"
        "c) Puwhenua's tears filled up a valley\n"
        "d) The nameless one being dragged made a valley and his tears filled it\n",
        7: "7. Why did the patupaiarehe leave?\n"
        "a) Because the sun's rays burned them\n"
        "b) Because they were too tired\n"
        "c) Because they tired of the nameless one's constant crying\n"
        "d) Because they were summoned by Otanewainuku\n",
        8: "8. Why was the nameless one frozen in place forever?\n"
        "a) Because the patupaiarehe didn't want to help him again.\n"
        "b) Because mountains can only move once\n"
        "c) Because he was cursed\n"
        "d) Because he liked it there\n",
        9: "9. What does the nameless one's new name (Mauao) mean?\n"
        "a) Friend of the patupaiarehe\n"
        "b) Caught by the dawn\n"
        "c) Guardian of Tauranga\n"
        "d) The strong mountain\n",
        10: "10. What is one of the things Mauao is known for now?\n"
        "a) It keeps evil spirits away from Tauranga\n"
        "b) It brings luck to the people of Tauranga\n"
        "c) It is known as the guardian of Tauranga\n"
        "d) It brings bad luck to the people of Tauranga\n"}

accepted = ["a", "b", "c", "d"]

print("Please answer all questions with the letter to the left of your answer (e.g 'a')\n")

# Prints each question and asks for input (answer)
for question_number, question in quiz.items():
        print(question)
        answer = input("Answer: ").lower().strip()

        # Checks if input is valid (takes input once if not valid)
        if answer not in accepted:
                print("Sorry, that is not a valid answer. Please try again")
                answer = input("Answer: ").lower().strip()
                
        # Checks if input is correct and prints corrresponding message
        ans = answers.get(question_number)
        if answer != ans:
                print("Sorry, you are incorrect\n")
                score -= 100/len(quiz)
        else:
                print("Good job, you got it correct!\n")

# Checks score and prints corresponding message
if score <= 50:
        print(f"Good job for giving it a go. You got {round(score)}%")
elif score <= 80:
        print(f"You did well! You got {round(score)}%")
else:
        print(f"You're an expert! You got {round(score)}%!")