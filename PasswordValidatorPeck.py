"""
Creator: Eva Peck
Password Validator!!!11
10/17/26
Reflection:
 I liked that there were so many conditions before accepting the password, it challenged me.
 I also liked that I had be mindful of redundancy. I was having trouble with the loop for the
 password, I wasn't sure how to incorporate all my functions into the main at first. I also
 struggled with the balance between clarity/organization and redundancy. I know that I don't
 need the 'return False' as the alternate return value if not true, since it will return None,
 but it makes it more clear? Or is this redundant? I also struggled A LOT with the unique
 characters. That took me a while. And to print the dictionary how it was shown in the example.
 Next project I am going to name my parameters something different from the variable being passed
 into it to save time.
 To avoid redundancy I tried my best to not have code do the same things, or be unnecessary.
 Two things I learned:
    1. I successfully used a dictionary for the first time, and learned to format it line by line.
    2. I got really good at the for ___ in ___:
            do this
"""
def checkInitials (sNameELP, sPasswordELP):
    names = sNameELP.split() # Names will be an instantiated list of strings:
    # using my resources not AI
    sInitialsELP = ""
    # take the first letter from each string and put them in a new variable
    for sNamePart in names:
        sInitialsELP += sNamePart[0]

    if sInitialsELP.lower() not in sPasswordELP.lower(): # check if initials are in pass
        return True # initials not in password, valid
    return False # if initials in password, invalid

def checkLower (sPasswordELP):
    for sChar in sPasswordELP: # check each char in pass string
        if sChar.islower():
            return True # if lowercase found, valid
    return False # if lowercase not found, invalid

def checkUpper (sPasswordELP):
    for sChar in sPasswordELP: #check each char in string
        if sChar.isupper():
            return True # if uppercase found, valid
    return False # if uppercase not found, invalid

def checkForPass(sPasswordELP):
    if not sPasswordELP.lower().startswith("pass"): # check if pass starts with 'pass'
        return True # password does not start with pass, true
    return False # password starts with pass, invalid

def checkNumChar(sPasswordELP):
    if 8 <= len(sPasswordELP) <= 12: # if password between 8-12 char
        return True # valid, true
    return False # not between 8-12, invalid

def checkForNum (sPasswordELP):
    for sChar in sPasswordELP: # check each char in string
        if sChar.isdigit():
            return True # if num is found, valid
    return False # if num not found, invalid

def checkSpecChar(sPasswordELP):
    for sChar in sPasswordELP: # for each char in password
        if sChar in "!@#$%^": #if char can be found in this string
            return True # then it is valid
    return False # if not, it is invalid

def checkUniqueChar(sPasswordELP):
    dictDuplicatesELP = {}
    sPasswordELP = sPasswordELP.lower()
    for sChar in sPasswordELP: # check each char in string
        if sPasswordELP.count(sChar) > 1: #if char appears more than once
            if sChar in dictDuplicatesELP: # if char is in duplicates
                dictDuplicatesELP[sChar] += 1 # count for letter is increased
            else:
                dictDuplicatesELP[sChar] = 1 # if not in duplicates, add it

    return dictDuplicatesELP # return the dictionary whether it is empty or not

def main():
    # User Name Input
    sNameELP = input("Enter full name such as John Smith: ")
    while True: # until pass is valid, keep looping
        # input pass
        sPasswordELP = input("Enter new password: ")
        bValidELP = True  # set pass as meeting requirements to start
        dictDuplicatesELP = checkUniqueChar(sPasswordELP)

        # if initials are not valid, print error, set valid to false
        if not checkInitials(sNameELP, sPasswordELP):
            print("Password must not contain user initials")
            bValidELP = False
        # if no uppercase, print error, set valid to false
        if not checkUpper(sPasswordELP):
            print("Password must contain at least 1 uppercase letter")
            bValidELP = False
        # if no lowercase, print error, set valid to false
        if not checkLower(sPasswordELP):
            print("Password must contain at least 1 lowercase letter")
            bValidELP = False
        # if starts with pass, print error, set valid to false
        if not checkForPass(sPasswordELP):
            print("Password cannot start with pass")
            bValidELP = False
        # if not between 8-12 char, print error, set valid to false
        if not checkNumChar(sPasswordELP):
            print("Password must be between 8-12 characters")
            bValidELP = False
        # if no numbers, print error, set valid to false
        if not checkForNum(sPasswordELP):
            print("Password must contain at least 1 number")
            bValidELP = False
        # if no special char, print error, set valid to false
        if not checkSpecChar(sPasswordELP):
            print("Password must contain at least 1 of these special characters: ! @ # $ % ^")
            bValidELP = False
        #if dictionary full of dupes is not empty, print error, set valid to false
        if dictDuplicatesELP:
            print("These characters appear more than once: ")
            for key, value in dictDuplicatesELP.items(): # for key and value in dictionary
                print(f"{key}: {value} times") # print key and value line by line
            bValidELP = False
        # passes all checks, pass remains valid
        if bValidELP:
            print("Password is valid and OK to use.")
            break # get out of the loop! you've done it!!!!!!

        print("\n") # space for visual pleasure

main()