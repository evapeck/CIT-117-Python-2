# Author: Eva Peck
# Assignment: Numerology Classes

from NumerologyPeck import Numerology

class useNumerology:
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
    testNumELP = Numerology(sNameELP, sDOBELP)
    # print out all the information using our class :')
    print(f"Life Path Number:      {testNumELP.getLifePath()}")
    print(f"Birth Day Number:      {testNumELP.getBirthday()}")
    print(f"Attitude Number:       {testNumELP.getAttitude()}")
    print(f"Soul Number:           {testNumELP.getSoul()}")
    print(f"Personality Number:    {testNumELP.getPersonality()}")
    print(f"Power Name Number:     {testNumELP.getPowerName()}")