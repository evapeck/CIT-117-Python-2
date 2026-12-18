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

from NumerologyPeck import Numerology

class NumerologyLifePathDetails(Numerology):
    # inherit constructor from parent
    def __init__(self, sNameELP, sDOBELP):
        super().__init__(sNameELP, sDOBELP)

    # use property decorators for all functions and inherit calc from parent class
    @property
    def Name(self):
        return super().getName()

    @property
    def Birthdate(self):
        return super().getBirthdate()

    @property
    def Attitude(self):
        return super().getAttitude()

    @property
    def Birthday(self):
        return super().getBirthday()

    @property
    def LifePath(self):
        return super().getLifePath()

    @property
    def Personality(self):
        return super().getPersonality()

    @property
    def PowerName(self):
        return super().getPowerName()

    @property
    def Soul(self):
        return super().getSoul()

    @property
    def LifePathDescription(self):
        # dictionary with description and corresponding life path num
        dictLifePathELP = {1: "The Independent: Wants to work/think for themselves",
                           2: "The Mediator: Avoids conflict and wants love and harmony",
                           3: "The Performer: Likes music, art and to perform or get attention",
                           4: "The Teacher/Truth Seeker: Is meant to be a teacher or mentor and is truthful",
                           5: "The Adventurer: Likes to travel and meet others, often an extrovert",
                           6: "The Inner Child: Is meant to be a parent and/or one that is young at heart",
                           7: "The Naturalist: Enjoys nature and water and alternative life paths, open to spirituality",
                           8: "The Executive: Gravitates to money and power",
                           9: "The Humanitarian: Helps others and/or experiences pain and learns the hard way"}
        # return description based on clients life path
        return dictLifePathELP[self.LifePath]