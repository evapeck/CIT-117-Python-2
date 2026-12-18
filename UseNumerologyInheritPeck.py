# Author: Eva Peck
# Date: 12/13/2026
# Reflection: I liked that we used the previous assignment to better understand properties
# and inheriting classes.
# I struggled mostly because I used properties initially, but I kept the word 'get' in the name,
# which I realize now I didn't need to do. Basically, I had to backtrack and convert all my initial
# functions back to regular getters to understand this project.
# Decoration makes functions easier to reference when using them. It takes away from wordiness
# and makes using the class more user-friendly.
# 1. I actually learned more about what it looks like when you do not use decorators because I hadn't done it
# originally, and now I feel confident switching back and forth if I ever needed to.
# 2. I also learned the syntax of inheriting from the parent class.

from NumerologyLifePathDetailsPeck import NumerologyLifePathDetails

class useNumerologyInherit:
    while True:
        try: # make sure user inputs a name, print out error if not
            sNameELP = input("Client Name: ")
            if sNameELP == "":
                raise ValueError
            break
        except ValueError:
            print("You must enter a name.")

    while True:
        sDOBELP = input("Client DOB: ")
        try: # check that DOB is 10 digits
            if len(sDOBELP) != 10:
                raise ValueError
            # check that it contains - or / as separators, and that they are the same
            if sDOBELP[2] not in "-/" or sDOBELP[5] != sDOBELP[2]:
                raise ValueError
            # check that, without the separators, the DOB is all numbers
            sCheckDOB = sDOBELP[:2] + sDOBELP[3:5] + sDOBELP[6:]
            if not sCheckDOB.isdigit():
                raise ValueError
            break # get out of loop if good
        except ValueError:
                print("Invalid DOB. Enter as dd/mm/yyyy or dd-mm-yyyy")
    # call the class!!!!!!
    testNumELP = NumerologyLifePathDetails(sNameELP, sDOBELP)
    # print out all the information using our class :')
    # references are revised to call new properties
    print(f"Life Path Number:      {testNumELP.LifePath}")
    print(f"Birth Day Number:      {testNumELP.Birthday}")
    print(f"Attitude Number:       {testNumELP.Attitude}")
    print(f"Soul Number:           {testNumELP.Soul}")
    print(f"Personality Number:    {testNumELP.Personality}")
    print(f"Power Name Number:     {testNumELP.PowerName}")
    print(f"Life Path Description- \n{testNumELP.LifePathDescription}")