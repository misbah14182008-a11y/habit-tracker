def is_palindrome(s):
    cleaned = ""
    for char in s :
        if char.isalnum():
            cleaned+=char.lower()
    return cleaned == cleaned[::-1]

s = input("enter a string : ")
if is_palindrome(s):
    print(" is palindrome.")
else:
    print(" is not palindrome")        