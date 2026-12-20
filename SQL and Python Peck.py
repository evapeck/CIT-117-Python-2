# Author: Eva Peck
# Assignment: SQL and Python
# Reflection: I liked that we went over SQL because I really struggled to understand it before.
# I struggled with the redundancy factor, I still think it is redundant because of the insertions
# for each file, but I'm not sure how to fix it right now. I struggled with the duplicate data as well.
# DDL statements create, update, and delete tables in a database. DML statements allow you to retrieve
# or manipulate information in the tables however you like without changing the structure of the tables.
# I used DDL statements to create the Employee, Pay, SocialSecurityMin tables and to insert data into them.
# I used DML statement to select information from the these tables to check if data was already inputted
# and retrieve data to print out.
# The SQL Select joins work by telling the system that two columns are equivalent when you retrieve the data in
# a select statement.
# 1. I learned how to connect python and SQL to create and retrieve information from databases.
# 2. I learned how to retrieve information using a select statement where you can join data together and order
# the data however you'd like.

import sqlite3

def createTables(dbCursorELP):
    # create tables in database
    dbCursorELP.execute("CREATE TABLE IF NOT EXISTS Employee(EmployeeID integer, Name text)")
    dbCursorELP.execute("CREATE TABLE IF NOT EXISTS Pay(EmployeeID integer, Year integer, Earnings real)")
    dbCursorELP.execute("CREATE TABLE IF NOT EXISTS SocialSecurityMin(Year integer, Minimum real)")

def getDataFromFile(file):
    with open(file, 'r') as infile: # read file, skipping headers
        next(infile)
        lstDataFromFile = infile.read().splitlines() #put data into list separated by line

    return lstDataFromFile

def main():
    try: # try to open database
        dbConnELP = sqlite3.connect("SQLandPython.db")
        dbCursorELP = dbConnELP.cursor()
    except sqlite3.OperationalError as e:
        print("Failed to open database: ", e)
        return

    # create all tables
    createTables(dbCursorELP)
    # put all employee records in list
    dbCursorELP.execute("SELECT * FROM Employee")
    lstCheck = dbCursorELP.fetchall()
    # if list length = 0 (table is empty) get data from files
    if len(lstCheck) == 0:
        lstEmployeeData = getDataFromFile("Employee.txt")
        lstPayData = getDataFromFile("Pay.txt")
        lstSocialSecurityMin = getDataFromFile("SocialSecurityMinimum.txt")

        # organize employee data from text file, insert into db
        for sRecord in lstEmployeeData:
            sRecordSplitELP = sRecord.split(",")
            iEmployeeIDELP = sRecordSplitELP[0]
            sNameELP = sRecordSplitELP[1]

            dbCursorELP.execute(f"INSERT INTO Employee(EmployeeID, Name) VALUES('{iEmployeeIDELP}', '{sNameELP}')")
        # organize pay data from text file, insert into db
        for sRecord in lstPayData:
            sRecordSplitELP = sRecord.split(",")
            iEmployeeIDELP = sRecordSplitELP[0]
            iYearELP = sRecordSplitELP[1]
            fEarningsELP = sRecordSplitELP[2]

            dbCursorELP.execute(f"INSERT INTO Pay(EmployeeID, Year, Earnings) VALUES('{iEmployeeIDELP}', '{iYearELP}', '{fEarningsELP}')")
        # organize soc sec min data, insert into db
        for sRecord in lstSocialSecurityMin:
            sRecordSplitELP = sRecord.split(",")
            iYearELP = sRecordSplitELP[0]
            fMinimumELP = sRecordSplitELP[1]

            dbCursorELP.execute(f"INSERT INTO SocialSecurityMin(Year, Minimum) VALUES('{iYearELP}', '{fMinimumELP}')")
    # commit changes
    dbConnELP.commit()

    # select statement to retrieve data in order of name, year, earning, and soc sec min. join employee ID
    # between employee and pay tables, join year between pay and soc sec min tables. order by name (alphabetical)
    # and year (oldest to newest) for name
    dbCursorELP.execute("SELECT E.Name, P.Year, P.Earnings, SSM.Minimum FROM Employee as E, Pay as P, \
                        SocialSecurityMin as SSM WHERE E.EmployeeID = P.EmployeeID AND P.Year = SSM.Year \
                        ORDER BY E.Name, P.Year")
    # get all results and put into list of tuples
    lstResults = dbCursorELP.fetchall()
    #print out header
    print(f"{'Employee Name':<20} {'Year':>10} {'Earnings':>20} {'Minimum':>20} {'Meets Minimum?':>20}")
    # for each record in list of results, check if earnings is >= to soc sec min
    for record in lstResults:
        if record[2] >= record[3]:
            sAnswer = "Yes"
        else:
            sAnswer = "No"
        # print out corresponding records and whether >= soc sec min
        print(f"{record[0]:<20} {record[1]:>10} {record[2]:>20,.2f} {record[3]:>20,.2f} {sAnswer:>20}")
    # close db
    dbConnELP.close()

main()