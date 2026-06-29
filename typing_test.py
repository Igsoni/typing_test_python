import time  #time module is imported to calculate the time taken by the user to complete the typing test
import random  #random module is imported to select a random sentence from the list of sentences


sentences = [
    "The quick brown fox jumps over the lazy dog.",
    "A journey of a thousand miles begins with a single step.",
    "To be or not to be, that is the question.",
    "All that glitters is not gold.",
    "I think, therefore I am.",
    "The only thing we have to fear is fear itself.",
    "The best way to predict the future is to create it.",
    "Life is what happens when you're busy making other plans.",
    "The only limit to our realization of tomorrow will be our doubts of today."
]

def typing_test():
    test_sentence = random.choice(sentences)
    print("Type the following sentence as fast as you can:")
    print(test_sentence) 
    input("\n Press Enter when you're ready to start......Let's go!") # waits for the user to press enter to start the user test
    start_time = time.time()
    user_input = input("\n Start typing here: ")  # waits for the user to input their typing
    end_time = time.time()
    time_taken = end_time - start_time
    time_taken_in_minutes = time_taken / 60
    words_counted = len(user_input.split(" "))
    words_per_minute = words_counted / time_taken_in_minutes
    accuracy = sum(1 for a, b in zip(test_sentence.split(), user_input.split()) if a == b) / len(test_sentence.split()) * 100
# <--------------------------------------------------->
    print("User results :")
    print(f"\nTime taken: {time_taken_in_minutes:.2f} minutes")
    print(f"\nWords typed: {words_counted}")
    print(f"\nWords per minute: {words_per_minute:.2f}")
    print(f"\nAccuracy: {accuracy:.2f}%")

typing_test()
