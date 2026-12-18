# Author: Eva Peck
# Inter Planetary Weights Dictionaries and Pickling
# Reflection: I liked trying to incorporate file use. I think it's a really cool concept and very useful. And the use of pickling because
# it saves data from previous runs.
# I struggled with the seeHistory method getting the name and the weights. I also really struggled with the spacing of the output. I
# couldn't get the colon to be directly after the planet name.
# I enjoyed working with them. It hurt my brain, but now that it's finished it makes sense.
# 1. I learned how to end program by pressing enter. It didn't work at first. Now sometimes you have to press it twice though?
# 2. I learned how to save and load data into/from a file.

import pickle

def userInput(dictPlanetHistoryELP):
    while True:
        # take name input and put in variable, convert it to a title if not
        sNameELP = input("What is your name (enter key to quit): ").title()
        if sNameELP == "": # if blank, get out of loop
            return None, None
        # check if name is in planet history dictionary, print out error
        if sNameELP in dictPlanetHistoryELP:
            print(f"{sNameELP} is already in the history file. Enter a unique name.")
            continue # continue loop to get name
        else: # else, break out of loop
            break

    while True:
        try: # try to convert inputted weight to float
            fEarthWeightELP = float(input("What is your weight: "))
            # if it is less than or equal to 0, error and continue loop
            if fEarthWeightELP <= 0:
                print("Please enter weight greater than 0")
                continue
            # if not, break out of loop
            break

        except ValueError: # give error if number cannot be float
            print("Enter valid number")
    # return name and weight for use
    return sNameELP, fEarthWeightELP

def loadHistory(file):
    try: # try to open pickle file, as reader
        with open(file, 'rb') as infile:
            # load data from file into history dictionary
            dictPlanetHistoryELP = pickle.load(infile)
    except (FileNotFoundError, EOFError): #file doesnt exist
        dictPlanetHistoryELP = {} # create

    return dictPlanetHistoryELP

def saveHistory(file, dictPlanetHistoryELP):
    # open planet weights history file as writer
    with open(file, "wb") as outfile:
        # put all data from planet hist dictionary into it
        pickle.dump(dictPlanetHistoryELP, outfile)

def seeHistory(dictPlanetHistoryELP):
    while True:
        # ask user if they want to see the history, convert to lower
        sSeeHistoryELP = input("Would you like to see the history y/n: ").lower()
        #if yes,
        if sSeeHistoryELP == "y":
            # for each person name, print out header
            for name in dictPlanetHistoryELP:
                print(f"{name}, here are your weights on our Solar System's planets.")
                # for each planet, print out weight of that person
                for planet in dictPlanetHistoryELP[name]:
                    print(f"Weight on {planet +":":10} {dictPlanetHistoryELP[name][planet]:10.2f}")
            break

        elif sSeeHistoryELP == "n": # break out of loop if n
            break

        else: # continue loop if user does not enter y or n
            print("Please enter y or n")

def calculateWeights(name, weight, dictConversionsELP):
    # create person weights on planets dictionary
    dictPersonWeightsELP = {}
    # print out header for information:
    print(f"{name}, here are your weights on our Solar System's planets.")
    # for each planet in planet conversions dictionary,
    for planet in dictConversionsELP:
        # convert earth weight to each planets weights and put into variable
        fPlanetWeightsELP = weight * dictConversionsELP[planet]
        # put each of these weights into the person weights dictionary
        dictPersonWeightsELP[planet] = fPlanetWeightsELP
        # print out weight for each planet, this dang colon gave me so many issues
        print(f"Weight on {planet + ":":10} {fPlanetWeightsELP:10.2f}")

    return dictPersonWeightsELP



def main():
    #all planet conversion factors as constants
    MERCURY_MARS_CONVERSION = 0.38
    VENUS_CONVERSION = 0.91
    MOON_CONVERSION = 0.165
    JUPITER_CONVERSION = 2.34
    SATURN_CONVERSION = 0.93
    URANUS_CONVERSION = 0.92
    NEPTUNE_CONVERSION = 1.12
    PLUTO_CONVERSION = 0.066

    sFileNameELP = "epPlanetaryWeights.db"
    # create dictionary of all conversion factors for each planet
    dictConversionsELP = {"Mercury": MERCURY_MARS_CONVERSION, "Venus": VENUS_CONVERSION,
                       "our Moon": MOON_CONVERSION, "Mars": MERCURY_MARS_CONVERSION, "Jupiter":
                       JUPITER_CONVERSION, "Saturn": SATURN_CONVERSION, "Uranus": URANUS_CONVERSION,
                       "Neptune": NEPTUNE_CONVERSION, "Pluto": PLUTO_CONVERSION}
    # load planet history dictionary or create file if not created already
    dictPlanetHistoryELP = loadHistory(sFileNameELP)

    while True: #add person loop
        #get name and weight data from input method
        sNameELP, fEarthWeightELP = userInput(dictPlanetHistoryELP)

        #if nothing entered, end program
        if sNameELP is None:
            break
        # add weight info for name into weights dictionary
        dictPersonWeightsELP = calculateWeights(sNameELP, fEarthWeightELP, dictConversionsELP)
        #add weights for name into planet history
        dictPlanetHistoryELP[sNameELP] = dictPersonWeightsELP
        # ask user if they want to see history
        seeHistory(dictPlanetHistoryELP)
    #save history into file before ending program
    saveHistory(sFileNameELP, dictPlanetHistoryELP)

main()










