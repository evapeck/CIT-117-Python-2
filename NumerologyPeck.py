# Author: Eva Peck
# Assignment: Numerology Classes
# Reflection: I liked that it was numerology, because I've never really heard of it before
# and I think it's fun. I liked practicing classes, I feel like I really connected concepts
# I've learned in C# and Java through this assignment.
# I struggled in the beginning just finding out where to do calculations without being redundant.
# I actually had the reduceNum code inside all of the methods before realizing I should just have a
# separate method for it. I hope it's allowed that I used a dictionary for name calculations.
# Many previous assignments could contain classes. Real estate could use a class to calculate the
# median and data input. Interplanetary Weights could have a class to calculate your weight.
# I reinforced my knowledge on underscores and dunders and the different between them.
# I understood further the significance of the @property decorator.

class Numerology:

    def __init__(self, sNameELP, sDOBELP):
        self.__sNameELP = sNameELP
        self.__sDOBELP = sDOBELP

    def getName(self):
        return self.__sNameELP

    def getBirthdate(self):
        return self.__sDOBELP

    def getAttitude(self):
        # get birthday and birth month from input
        sBirthdayELP = self.__sDOBELP[3:5]
        sBirthMonthELP = self.__sDOBELP[0:2]
        # add together to get attitude num
        iAttitudeNumELP = int(sBirthdayELP) + int(sBirthMonthELP)
        # reduce and return
        return self._reduceNum(iAttitudeNumELP)

    def getBirthday(self):
        # store birthday from DOB into variable
        sBirthdayELP = self.__sDOBELP[3:5]
        # set birthday num to 0, for each number in birthday add to birthday num sum
        iBirthdayNumELP = 0
        for num in sBirthdayELP:
            iBirthdayNumELP += int(num)
        # reduce num and return
        return self._reduceNum(iBirthdayNumELP)

    def getLifePath(self):
        # set life path num to 0, for each number in DOB, if not - or /, add to life path num sum
        iLifePathNumELP = 0
        for num in self.__sDOBELP:
            if num != "-" and num != "/":
                iLifePathNumELP += int(num)
        # reduce num and return
        return self._reduceNum(iLifePathNumELP)

    def getPersonality(self):
        # create dictionary for consonants and corresponding values
        dictConsonantsELP = {
            "J":1,"S":1,"B":2,"K":2,"T":2,"C":3,"L":3,"D":4,"M":4,
            "V":4,"N":5,"W":5,"F":6,"X":6,"G":7,"P":7,"Y":7,"H":8,
            "Q":8,"Z":8,"R":9}
        # set personality num to 0, for each letter in name, if in consonants dictionary
        # then add corresponding number to personality num sum
        iPersonalityNumELP = 0
        for letter in self.__sNameELP.upper():
            if letter in dictConsonantsELP:
                iPersonalityNumELP += dictConsonantsELP[letter]
        # reduce num and return
        return self._reduceNum(iPersonalityNumELP)

    def getPowerName(self):
        # add together soul num and personality num
        iPowerNameELP = self.getSoul() + self.getPersonality()
        # reduce num and return
        return self._reduceNum(iPowerNameELP)

    def getSoul(self):
        # make a dictionary for vowels and their corresponding numbers
        dictVowelsELP = {"A": 1, "E": 5, "I": 9, "O": 6, "U": 3}
        iSoulNumELP = 0
        # for letters in name, if letter is in vowel dictionary, add corresponding value to soul num sum
        for letter in self.__sNameELP.upper():
            if letter in dictVowelsELP:
                iSoulNumELP += dictVowelsELP[letter]
        # reduce num and return
        return self._reduceNum(iSoulNumELP)

    def _reduceNum(self, iNumELP):
        # if num double digits, add sum of digits until single digit
        while iNumELP > 9:
            sNumELP = str(iNumELP)
            iNumELP = 0
            for num in sNumELP:
                 iNumELP += int(num)
        # return reduced number
        return iNumELP