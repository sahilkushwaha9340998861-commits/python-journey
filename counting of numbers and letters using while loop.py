def count_letter_and_digits(sentence):
 letter = 0
 digit = 0
 for char in sentence:
        if char.isalpha():
            letter+=1
        elif char.isdigit():
                digit += 1
        return letter,digits
sentence = input("enter a santance:")
letter, digits =count_letters_and_digits(sentence)
print ("number of letters:",letters)
print("number of digits:", digits)
