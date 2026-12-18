# Author: Eva Peck
# Assignment: Real Estate and Files
# Reflection: I liked having more practice with files. I feel like after completing the Inter
# planetary code project, this one was a breeze. I did it in one go.
# Honestly, I struggled most with typos. All of my variables were different names accidentally
# and I had to spend time fixing them before it could run. I think also finding the median was
# a little difficult at first. I spent a while working it out in my brain, especially if the
# count was even.
# I used the csv reader approach because it is a csv file and I skipped headings with next().
# I used 3 dictionaries.
# I learned that not everything needs to be a separate function. I initially wanted functions
# for city, property type, and zip dictionary creation, but I found it was easier to just do
# that in main, so I didn't have to retype the same lines of code. I did compromise with print
# functions. I also learned how to better decipher if I need a list or a dictionary.

import csv

def getDataInput(file):
    listDataELP = [] # create dictionary for data
    with open(file, 'r') as infile: # open file as reader
        reader = csv.reader(infile)
        next(reader) # skip headings

        for row in reader: # for each row
            listDataELP.append(row) # add row to list

    return listDataELP

def getMedian(listPricesELP):
    listPricesELP.sort() # first sort prices low to high
    count = len(listPricesELP) # count is length of price list

    # if even,
    if count % 2 == 0:
        # find lower and higher prices
        fLower = listPricesELP[(count // 2) - 1]
        fHigher = listPricesELP[count // 2]
        # then average them and return answer
        return (fLower + fHigher) / 2
    else: # if odd, return price in middle
        return listPricesELP[count // 2]

def printCitySummary(dictCityPricesELP):
    print("\nSummary by City:")
    # print out summary by each city, with price formatted
    for sCityELP in dictCityPricesELP:
        print(f"{sCityELP}: ${dictCityPricesELP[sCityELP]:,.2f}")

def printZipSummary(dictZipPricesELP):
    print("\nSummary by Zip:")

    for sZipELP in dictZipPricesELP:
        print(f"{sZipELP}: ${dictZipPricesELP[sZipELP]:,.2f}")

def printTypeSummary(dictTypePricesELP):
    print("\nSummary by Property Type:")

    for sTypeELP in dictTypePricesELP:
        print(f"{sTypeELP}: ${dictTypePricesELP[sTypeELP]:,.2f}")

def main():
    # create list of all data using getDataInput function
    listDataInputELP = getDataInput('RealEstateData.csv')
    # initialize list of prices and all dictionaries
    listPricesELP = []
    dictCityPricesELP = {}
    dictTypePricesELP = {}
    dictZipPricesELP = {}
    # for each row in the data list
    for row in listDataInputELP:
        # find price in row 8 and convert it to float and put in variable
        fPriceELP = float(row[8])
        # add price to list of prices
        listPricesELP.append(fPriceELP)
        # locate city, zip, and type columns
        sCityELP = row[1]
        sZipELP = row[2]
        sTypeELP = row[7]

        if sCityELP in dictCityPricesELP:  # if city is found in city dictionary
            dictCityPricesELP[sCityELP] += fPriceELP  # add the price to existing
        else:  # if it is not in city dict, add it with price
            dictCityPricesELP[sCityELP] = fPriceELP

        if sZipELP in dictZipPricesELP: # if zip found in zip dict
            dictZipPricesELP[sZipELP] += fPriceELP # add price to existing
        else: # else, add zip with price
            dictZipPricesELP[sZipELP] = fPriceELP

        if sTypeELP in dictTypePricesELP: # if type found in type dict
            dictTypePricesELP[sTypeELP] += fPriceELP # add price to existing
        else: # else, add type with price
            dictTypePricesELP[sTypeELP] = fPriceELP

    # use python functions to determine min max sum and average, use getMedian function
    # to find median and print all info to screen
    fMinELP = min(listPricesELP)
    print(f"Minimum: ${fMinELP:,.2f}")
    fMaxELP = max(listPricesELP)
    print(f"Maximum: ${fMaxELP:,.2f}")
    fTotalELP = sum(listPricesELP)
    print(f"Sum: ${fTotalELP:,.2f}")
    fAverageELP = fTotalELP / len(listPricesELP)
    print(f"Average: ${fAverageELP:,.2f}")
    fMedianELP = getMedian(listPricesELP)
    print(f"Median: ${fMedianELP:,.2f}")

    # call all print summary functions to print them to the screen
    printTypeSummary(dictTypePricesELP)
    printCitySummary(dictCityPricesELP)
    printZipSummary(dictZipPricesELP)

main()
