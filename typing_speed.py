#Typing Speed Test

import time

print("---TYPING SPEED TEST---")

sentence = "The quick brown fox jumps over the lazy dog while a curious little bird watches from a nearby tree, enjoying the peaceful morning breeze and the warm sunlight"

print("\n Type the sentence below...")
print(sentence)
input("\n Press ENTER to Start...")

start = time.time()

typed_sentence = input("\n START TYPING: ")

end = time.time()
time_taken = round(end-start,2)
speed = round(len(typed_sentence)/time_taken,2)
wpm = round((len(typed_sentence)/5)/time_taken*60,2)
    
correct = 0
for i in range(min(len(sentence),len(typed_sentence))):
    if sentence[i] == typed_sentence[i]:
        correct += 1
accuracy = round((correct/len(sentence))*100,2)

print("Time Taken:",time_taken,"seconds")
print("Typing Speed:",speed,"letters/sec")
print("Speed in WPM:",wpm,"WPM")   
print("Accuracy:",accuracy,"%")
