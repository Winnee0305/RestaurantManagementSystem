#Module name     : Charming Thyme Trattoria Management System
#Date created    : 24/06/2023
#Modified by     : Chew Win Nee, Jayne Kwang ZinXuen, Lai Jia Hao, Lee Jing Ying
#Purpose         : To process all the reservation data with CRUD and generate random dish recommendations
#Imported modules: datetime, os, random
#Text Files      : reservation_23027964.txt, menuItems_23027964.txt

import os
import random
from datetime import datetime

dashLn = ("\t%s"%("-"*110)) #Dash line (to be used in border design)
eqlLn = ("\t%s"%("="*110))  #Equal line (to be used in border design)
invalidOpt = ("\tInvalid option, press ENTER to continue") #Invalid input of numbering option string for the whole program

###TEXT FILE HANDLING###

def openFile(fileName):  #to open file, read the file, and retrieve the record in text file to a list
    found=True #a Boolean variable to determine whether the file is found
    lst=[]
    try:
        f=open(fileName + ".txt", "r") #'r' mode only allows to read 
    except FileNotFoundError: #error handling if the text file is not in the same folder 
        input("\tThe text file is not found, please make sure the file is in the same folder of this program, press ENTER to try again")
        found=False
    else:
        lines=f.readlines() #extract each line in the text file into a list called 'lines'
        f.close()
        for line in lines: #processing each element in the lines (list)
            tLst=line.strip("\n").split("|") #format each element into a list, strip by '\n' and split by'|'
            lst.append(tLst) #append each list into a nested list
    return lst,found #lst is a nested list

def writeFile(fileName, lst): #lst is a nected list #to open file, write a whole new record to the file #for UPDATE and DELETE
    f=open(fileName + ".txt","w") #"w" mode allows to clear the original record of the file first and eneble to write another record into it
    for rec in lst: #process each list in nested list
        aStr="|".join(rec) + "\n" #format each list by joining each element in list with a '|' and adding a '\n' 
        f.write(aStr)
    f.close()
        
def syncFile(fileName, lst): #lst is a list #to open file, add rows of record to the file #for ADD reservation 
    f=open(fileName + ".txt", "a") #"a" mode allows to add new record at the current end of file
    lst="|".join(lst) + "\n" #format each list by joining each element in list with a '|' and adding a '\n' 
    f.write(lst)
    f.close()
    
###UTILITY FUNCTIONS###

def stopProg(): #can be called in every input if the user wants to exit program
    loop=True #a Boolean variable to determine the while loop execution
    stopProg=input("\tAre you sure to exit ? [ Y/N ] >> ") #a variable to confirm exit the program
    while loop: 
        if stopProg.upper()=="Y": #Confirm to exit
            print(dashLn)
            input("\tThanks for using Charming Thyme Trattoria Management System, press ENTER to exit")
            quit() #a built-in function to exit the program
        elif stopProg.upper()=="N": #Reject to exit
            loop=False #Exit the loop
        else:
            stopProg=input("\tEither Y or N only, please enter again >>") #When input not Y or N

def cover(): #Header design for each interface
    os.system("cls") #clear the screen
    print()
    print(eqlLn)
    print("\t|Charming Thyme Trattoria Management System                                                  %s %02d:%02d|"%(datetime.now().date(),datetime.now().time().hour,datetime.now().time().minute)) #used datetime instead of a predefine variable to ensure that the time is updated currently
    print(eqlLn)

def infoInterface(pageName,date,reservation_time,name,email,phone_number,number_of_people): #Information display inerface (for add, cancellation and update)
    cover()
    print("\t                                              %s"%pageName) #To print the specified page name
    print(eqlLn)
    print("\tInformation Entered")
    print()
    print("\tDate            :",date) #print each information passed by the program
    print("\tReservation time:",reservation_time)
    print("\tName            :",name)
    print("\tEmail           :",email)
    print("\tPhone number    :",phone_number)
    print("\tNumber of people:",number_of_people)
    print(dashLn)
    print("\tEnter [B] to back to the previous page") #Always display B and Q so that user knows that they can back and exit anytime
    print("\tEnter [Q] to exit")
    print(dashLn)

def trackInformation(pageName): #To allow user enter their information and track their existing reservation record (for update and cancellation) #for the system to calculate the index number of the previous reservation in the text file (recordLst)
    step=1 #a variable used in while loop to control the progression of user 
    while step!=99:
        if step==1: #reset the temporary infomation lst
            infoLst=['','','','','',''] #define a list to store the temporary memory of information to be displayed
            step+=1
        infoInterface(pageName,infoLst[0],infoLst[1],infoLst[2],infoLst[3],infoLst[4],infoLst[5]) #display the interface with information entered at the begining of every loop
        if step==2: #prompt user to enter date
            date,valid,back=getDate() #call the function to execute input function and validate the input, it will return the date, valid (a Boolean variable), back (a Boolean variable)
            if valid: #if valid=True
                infoLst[0]=date #save the input into the temporary list 
                step+=1 #proceed to the next step
            else: #if valid=False
                if back: #if back=True (means that user wants to go back to the previous page and entered 'B' in input)
                    step=99 #exit this loop
        elif step==3: #prompt user to enter reservation time
            reservation_time,valid,back=getTime()
            if valid:
                infoLst[1]=reservation_time
                step+=1
            else:
                if back:
                    step=99
        elif step==4: #prompt user to enter name
            name,valid,back=getName()
            if valid:
                infoLst[2]=name.upper()
                #phone_number='' 
                step+=1
            else:
                if back:
                    step=99
        elif step==5: #start to check the record by using date, reservation_time and name
            recordLst,found=openFile('reservation_23027964')
            if found: #if the found is found 
                matchedRec=[] #define a list to store the record that match to the 3 information
                for i in range(len(recordLst)): #check for each lst (reservation)in recordLst(nested list)
                    matchMrk=0 #define a variable to investigate the similarity of information entered with the record 
                    for j in range(6): #check for each information 
                        if infoLst[j]==recordLst[i][j]: #if infoLst(entered by user) match in the information in recordLst(in system record)
                            matchMrk+=1 #match mark +1 if 1 information is matched
                    if matchMrk>=3: #when more than 3 information is matched
                        matchedRec.append(recordLst[i])
                if len(matchedRec)>1: #if more than 1 record is found (meaning that same date, same reservation time and same name record exist),
                    print("\tMore than 1 record is found, please provide your phone number to track the reservation")
                    phone_number,valid,back=getPhone()#ask to provide another unique information (phone number) to track the infomration percisely
                    if valid: #if valid=True
                        matchedRec2=[] #define second list to store the record that match the information in the first matched list
                        for x in matchedRec:
                            if phone_number==x[4]: #check each information in the first matched list match the phone number entered
                                matchedRec2.append(x)
                        matchedRec=matchedRec2 #ignore other information, only keep the information that matched the phone number in the first matched list so that the variable name is consistent with other cases to return
                        if len(matchedRec)!=1: #if failed to track reservation by the phone number
                            input("\tPhone number entered is not in record, press ENTER to enter information again")
                            step=1 #back to step 1 to enter every information again
                        else: #successfully track one reservation record
                            infoLst[3]=matchedRec[0][3] #update the tracked information into the temporary list to display the tracked information
                            infoLst[4]=matchedRec[0][4]
                            infoLst[5]=matchedRec[0][5]
                            idxMatchedRec=recordLst.index(matchedRec[0]) #calculate the index number of the infomration in record, to modify the information at the correct position later
                            return idxMatchedRec 
                    else: #if valid=False
                        if back: #if back=True
                            step=99 #exit this loop
                elif len(matchedRec)==0: #no record is found
                    print("\tNo record is found")
                    input("\tPlease check again the information entered, press ENTER to enter information again") #go back to the begining to enter all information again
                    step=1 #back to step 1 to enter all information again
                elif len(matchedRec)==1: #aim to track exatly one record
                    print("\tRecord found !")
                    input("\tpress ENTER to update the information")
                    infoLst[3]=matchedRec[0][3] #update the tracked information into the temporary list to display the tracked information
                    infoLst[4]=matchedRec[0][4]
                    infoLst[5]=matchedRec[0][5]
                    idxMatchedRec=recordLst.index(matchedRec[0]) #calculate the index number of the infomration in record
                    return idxMatchedRec #return the index number so that it can modify the information at the correct position later
            else: #if found=False (which means that the error occurs in open file - file is not found) 
                step=1 #discard the information entered and refresh the page
        
def mainMenu(): #This is the menu menu (home page) of the system #infinite loop is used because this is the fundamental of the program
    loop=True
    while loop:
        print()
        os.system("cls")
        print()
        print(eqlLn)
        print("\t|                             Welcome to the Charming Thyme Trattoria Management System                      |")
        print(eqlLn)
        print("\t                                             ::%s %02d:%02d::"%(datetime.now().date(),datetime.now().time().hour,datetime.now().time().minute)) #using datetime module in every time instead of a predefined variable so that the time will always be updated currently
        print()
        print("\tEnter [1] to Revervations Page") 
        print("\tEnter [2] to Menu Page") 
        print("\tEnter [Q] to Exit")
        print(dashLn)
        opt=input("\tSelect option >> ")
        if opt=="1": #direct user to the reservation subpage 
            reservationMenu() #call the reservation subpage
        elif opt=="2": #direct user to the menu subpage
            dishMenu() 
        elif opt.upper()=="Q":
            stopProg() #call the stop program function
        else:
            input(invalidOpt) #display error message 

#RESERVATION SUBPAGE

def reservationMenu(): #This is the reservation subpage, user can decide whether to add, cancel, update, and cancel reservation
    print()
    loop=True
    while loop:
        os.system("cls")
        cover()
        print("\t                                             Reservation Page")
        print(eqlLn)
        print("\tEnter [1] to Add Reservation")
        print("\tEnter [2] to Cancel Reservation")
        print("\tEnter [3] to Update Reservation")
        print("\tEnter [4] to Display Reservation")
        print("\tEnter [B] to Back to the Home Page")
        print("\tEnter [Q] to Exit")
        print(dashLn)
        opt=input("\tSelect option   >> ")
        if opt=="1": #direct user to the add reservation page
            addReservation()
        elif opt=="2": #direct user to the cancel reservation page
            cancelReservation()
        elif opt=="3": #direct user to the update reservation page
            updateReservation()
        elif opt=="4": #direct user to the display reservation page
            displayReservation()
        elif opt.upper()=="B": #exit the loop
            loop=False
        elif opt.upper()=="Q": #exit the program
            stopProg()
        else:
            input(invalidOpt)

###GET INFORMATION AND DATA VALIDATION###

def getDate():
    date=input("\tEnter date [YYYY-MM-DD] >> ")
    valid=False
    back=False #a Boolean variable to determine user wants to go back
    valid1=False #a Boolean variable to be used when month is February
    if date.upper()=="B": 
        back=True
    elif date.upper()=="Q":
        stopProg()
    else: #data validation
        mthLst=['01','02','03','04','05','06','07','08','09','10','11','12'] #months (str)
        mthLst_30day=['04','06','09','11'] #months that only have 30 days (str)
        dayLst=['01','02','03','04','05','06','07','08','09','10','11','12','13','14','15','16','17','18','19','20','21','22','23','24','25','26','27','28','29','30','31'] #days (str)
        year=date[:4] #extract the year from the date
        month=date[5:7] #extract the month from the date
        day=date[-2:] #extract the day from the date
        if len(date)!=10 : #check the length of date
            print("\tThe format of date must be in YYYY-MM-DD")
            input("\tFor example: 24 June 2023 should enter as 2023-06-24, press ENTER to try again")
        elif date[4]!="-" and date[7]!="-": #check the format of date
            print("\tThe format of date must be in YYYY-MM-DD")
            input("\tFor example: 24 June 2023 should enter as 2023-06-24, press ENTER to try again")
        elif not year.isdigit() and not month.isdigit() and not day.isdigit(): #check years. months and days are in numbers
            print("\tThe format of date must be in YYYY-MM-DD, Y M D must be numbers")
            input("\tFor example: 24 June 2023 should enter as 2023-06-24, press ENTER to try again")
        elif month not in mthLst: #check the month is only within 1-12
            input("\tMonth must be within 01-12, press ENTER to try again")
        elif day not in dayLst: #check the day is only within 1-31
            input("\tDay must be within 01-31, press ENTER to try again")
        elif month in mthLst_30day and day=='31': #check the day should not be 31 if the month have only 30days
            input("\tThe date entered is not exist in the month entered, press ENTER to try again")
        elif month=="02": #check the numbers of day if month is February
            if int(year)%4!=0: #check whether the year entered is leap year
                if day not in dayLst[:28]: #the year entered is not leap year, February will only have 28 days
                    print("\tThe date entered is not exist in the month entered")
                    input("\tFebruary in this year have 28 days, press ENTER to try again")
                else:
                    valid1=True
            else:
                if day not in dayLst[:29]: #the year entered is leap year, February will have 29 days
                    print("\tThe date entered is not exist in the month entered")
                    input("\tFebruary in this year have 29 days, press ENTER to try again")
                else:
                    valid1=True
        else:
            valid1=True
        if valid1==True:#check if the date entered is in future
            date_now_str=''.join(str(datetime.now().date()).split("-")) #extract the current date into string
            date_str=''.join(str(date).split("-")) #extract date entered into string
            if int(date_now_str)>int(date_str): #check the date is in future     
                input("\tOnly date in future is accepted, press ENTER to try again")
            elif int(date_now_str)+10000<int(date_str): #check the date is within one year
                input("\tOnly date within 1 year is accepted, press ENTER to try again")
            else:
                valid=True
    if not valid: #if the validation is not pass, the date will be reset
        date=''
    return date,valid,back

def getTime():
    print("\tReservation time slot") #display the details of each reservation time slots
    print("\tSlot 1 : 12:00pm ~ 02:00pm")
    print("\tSlot 2 : 02:00pm ~ 04:00pm")
    print("\tSlot 3 : 06:00pm ~ 08:00pm")
    print("\tSlot 4 : 08:00pm ~ 10:00pm")
    print(dashLn)
    reservation_time =input("\tEnter reservation time [1/2/3/4] >> ") #only in 1-4 is accepted
    back=False 
    valid=False
    if reservation_time.upper()=="B":
        back=True
    elif reservation_time.upper()=="Q":
        stopProg()
    else:
        valid=True
        if reservation_time=="1":
            reservation_time="Slot 1" #redefine the exact reservation time string 
        elif reservation_time=="2":
            reservation_time="Slot 2"
        elif reservation_time=="3":
            reservation_time="Slot 3"
        elif reservation_time=="4":
            reservation_time="Slot 4"
        else:
            valid=False
            input("\tInvalid time slot, press ENTER to try again")
    if not valid: #if the validation is not pass, the reservation_time will be reset
        reservation_time=''
    return reservation_time,valid,back
        
def getName():
    name =input("\tEnter name >> ")
    back=False
    valid=False
    if name.upper()=="B":
        back=True
    elif name.upper()=="Q":
        stopProg()
    else:
        if len(name)==0 or len(name)>20: #limit the charcters of name to ensure that the format will be consistent when display the reservation (will not over the length of  border or affect other column)
            input("\tThe length of name should only within 1-20 charcters, press ENTER to try again")
        elif name.isdigit(): #name must all in alphabet
            input("\tOnly name in alphabet is accepted, press ENTER to try again")
        else:
            valid=True
    if not valid: #if the validation is not pass, the name will be reset
        name=''
    return name,valid,back

def getEmail():
    email=input("\tEnter email >> ")
    back=False
    valid=False
    if email.upper()=="B":
        back=True
    elif email.upper()=="Q":
        stopProg()
    else:
        if email.count('@')!=1:  #check there is a '@'
            input("\tThe email must contains one '@', press ENTER to try again")
        elif email[-4:]!='.com': #check it is end with '.com'
            input("\tThe email must end with '.com, press ENTER to try again")
        else:
            idx=email.index('@')
            username=email[:idx]
            if not 6<=len(username)<=30: #limit the length of the username to ensure that the format will be consistent when display the reservation (will not over the length of  border or affect other column)
                input("\tThe length of email's username must be within 6-30 characters, press ENTER to try again")
            else:
                valid=True
    if not valid: #if the validation is not pass, the email will be reset
        email=''
    return email,valid,back

def getPhone():
    phone_number=input("\tEnter phone number >> ")
    back=False
    valid=False
    if phone_number.upper()=="B":
        loop=False
    elif phone_number.upper()=="Q":
        stopProg()
    else:
        if not phone_number.isdigit(): #check all the characters are digits
            input("\tThe phone number is invalid, press ENTER to try again")
        elif phone_number[0]!='0': #check it is start with a '0'
            input("\tThe format of phone number is not accepted, it should be 0XXXXXXXXX(X), press ENTER to try again")
        else:
            if phone_number[:3] in ['011','015'] and len(phone_number)!=11: #check number start with 011 and 015 are 11 digits long 
                input("\tThe digits of phone number start with '011' and '015' must be 11, press ENTER to try again")
            elif phone_number[:3] not in ['011','015'] and len(phone_number)!=10: #check for other number to ensure it have 10 digits 
                input("\tThe digits of phone number must be 10, press ENTER to try again")
            else:
                valid=True
    if not valid: #if the validation is not pass, the phone number will be reset
        phone_number=''
    return phone_number,valid,back

def getPax():
    number_of_people=input("\tEnter number of people >> ")
    back=False
    valid=False
    if number_of_people.upper()=="B":
        back=True
    elif number_of_people.upper()=="Q":
        stopProg()
    else:
        if len(number_of_people)!=1: #check it is only one character
            input("\tOnly one number is accepted, press ENTER to try again")
        elif not number_of_people.isdigit(): #check it is digit
            input("\tOnly number is accepted, press ENTER to try again")
        elif int(number_of_people)>4 or int(number_of_people)<1: #check to ensure the range within 1-4
            input("\tNumber of people must between 1 to 4, press ENTER to try again")
        else:
            valid=True
    if not valid: #if the validation is not pass, the number of people will be reset
        number_of_people=''
    return number_of_people,valid,back

def checkCapacity(recordLst,date,reservation_time): #to check the record in text file and calculate number of reservation in a time slot of a date
    capacity=0
    for i in range(len(recordLst)): #check each record (list in nested list)
        if date==recordLst[i][0]: #check the index 0 (date), in each record (list in nested list)
            if reservation_time==recordLst[i][1]: #if match (means record with the same date exist)
                capacity+=1 
    return capacity

def checkDateDiff(date): #used to check number of days from the date of reservation made to the reservation date
    date=datetime.strptime(date,"%Y-%m-%d").date() #extract current date
    diff=(date-(datetime.now().date())).days #to calculate the numbers of days between two dates
    return diff

###ADD RESERVATION###

def addReservation(): 
    step=1 #used variable 'step' to guide the user enter information step by step
    while step!=99:
        if step==1: 
            infoLst=['','','','','',''] #define a list to store temporary information entered by user
            step+=1
        infoInterface("Add Reservation",infoLst[0],infoLst[1],infoLst[2],infoLst[3],infoLst[4],infoLst[5]) #display the interface is placed outside the decision statement so that it will refresh to display every new information entered by user
        if step==2: #prompt user to enter date
            date,valid,back=getDate() #call the get information function
            if valid:
                infoLst[0]=date #if the information is valid, it will be temporary stored in list to be display to user so that they can clear about waht they have entered
                step+=1
            else:
                if back:
                    step=99
        elif step==3: #prompt user to enter time
            reservation_time,valid,back=getTime()
            if valid:
                infoLst[1]=reservation_time
                step+=1
            else:
                if back:
                    step=99
        elif step==4: #prompt user to enter name
            name,valid,back=getName()
            if valid:
                infoLst[2]=name.upper()
                step+=1
            else:
                if back:
                    step=99
        elif step==5: #prompt user to enter email
            email,valid,back=getEmail()
            if valid:
                infoLst[3]=email
                step+=1
            else:
                if back:
                    step=99
        elif step==6: #prompt user to enter phone number
            phone_number,valid,back=getPhone()
            if valid:
                infoLst[4]=phone_number
                step+=1
            else:
                if back:
                    step=99
        elif step==7: #prompt user to enter number of people
            number_of_people,valid,back=getPax()
            if valid:
                infoLst[5]=number_of_people
                step+=1
            else:
                if back:
                    step=99
        elif step==8: #sync the new reservation into text file
            print("\tEnter [1] to confirm add reservation")
            print("\tEnter [2] to discard and enter information again")
            print(dashLn)
            opt=input("\tSelect option >> ")
            if opt=="1": #only check capacity and differences of date once the user confirm to add
                diff=checkDateDiff(date)
                if diff < 5: #to check the reservation is made at least 5 days in advance
                    input("\tReservations must make at least 5 days in advance, press ENTER to try again")
                recordLst,found=openFile('reservation_23027964') 
                if found:
                    capacity=checkCapacity(recordLst,date, reservation_time) #to check the capacity to ensure that there still have available slots (less than 8)
                    if capacity >= 8:
                        input("\tThe chosen time slot is fully booked. Please select another time slot, press ENTER to try again")
                    else: #only add reservation after passed two checking
                        syncFile('reservation_23027964',infoLst)
                        input("\tReservation created successfully, press ENTER to add another reservation")
                step=1 #back to step 1 to allow user to make another reservation 
            elif opt=="2":
                step=1
            elif opt.upper()=="B":
                step=99
            elif opt.upper()=="Q":
                stopProg()
            else:
                input(invalidOpt)

###UPDATE RESERVATION###

def updateReservation():
    loop=True
    while loop: #outer loop to track the existing reservation record
        idxMatchedRec=trackInformation("Update Page") #calling the function to allow user to enter their existing reservation to track which record to update, it will return the index of the tracked record in text file
        if idxMatchedRec!=None: #record tracked successfully, the index number is tracked
            step=1
            while step!=99: #inner loop to update selected type of information
                recordLst,found=openFile("reservation_23027964")
                if found: #may not necessary because the text file had opened in the trackInformation function
                    if step==1: #step 1 is to ask which infomration need to be updated
                        infoInterface('Update Page',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                        print("\tEnter [1] to update date")
                        print("\tEnter [2] to update reservation time")
                        print("\tEnter [3] to update name")
                        print("\tEnter [4] to update email")
                        print("\tEnter [5] to update phone")
                        print("\tEnter [6] to update number of people")
                        print(dashLn)
                        opt=input("\tSelect option >> ")
                        if opt.upper()=="B":
                            step=99
                        elif opt.upper()=="Q":
                            stopProg()
                        elif opt not in ["1","2","3","4","5","6"]:
                            input(invalidOpt)
                        else:
                            step+=1
                    elif step==2: #Step 2 is to allow user to enter information to update based on selected information type
                        idx=int(opt)-1
                        valid=False
                        match opt:
                            case "1": #update date
                                infoInterface('Update Page - Update Date',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                                change_info,valid,back=getDate() #call the function to get date and validate
                                if valid:
                                    diff=checkDateDiff(change_info)
                                    if diff<5: #check the differences of date
                                        input("\tReservations must make at least 5 days in advance, press ENTER to try again")
                                        valid=False
                                    capacity=checkCapacity(recordLst,change_info,recordLst[idxMatchedRec][1]) #check the capacity of the updated date's time slot
                                    if capacity>=8:
                                        input("\tThe chosen date with time slot is fully booked. Please select another time slot, press ENTER to try again")
                                        valid=False
                            case "2": #update reservation time
                                infoInterface('Update Page - Update Reservation Time',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                                change_info,valid,back=getTime()
                                if valid:
                                    capacity=checkCapacity(recordLst,recordLst[idxMatchedRec][0],change_info) #check the capacity of a time slot
                                    if capacity>=8:
                                        input("\tThe chosen time slot is fully booked. Please select another time slot, press ENTER to try again")
                                        valid=False
                            case "3": #update name
                                infoInterface('Update Page - Update Name',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                                change_info,valid,back=getName()
                                if valid:
                                    change_info=change_info.upper()
                            case "4": #update email
                                infoInterface('Update Page - Update Email',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                                change_info,valid,back=getEmail()
                            case "5": #update phone
                                infoInterface('Update Page - Update Phone Number',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                                change_info,valid,back=getPhone()
                            case "6": #update number of people
                                infoInterface('Update Page - Update Number of People',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                                change_info,valid,back=getPax()
                        if valid: #only be updated when pass the validation
                            updatedRecLst=recordLst.copy() #copy a list to be updated
                            updatedRecLst[idxMatchedRec][idx]=change_info #chage the information
                            writeFile("reservation_23027964",updatedRecLst) #write the whole updated record to the file
                            input("\tThe information is synced to file, press ENTER to update the information list")
                            step=1 #only go back to step 1 (choose type of infomration) when successfully updated, meaning that user is allowed to input multiple times if their validation is not pass unless they choose to back or exit
                        else: #if valid=False
                            if back:
                                step=1
                else: #if the file is not found
                    step=99
        else: #if idxMatchedRec is none
            loop=False

###CANCEL RESERVATION###

def cancelReservation(): #cancel reservation page (outer loop is similar to the update reservation)
    loop=True 
    while loop:
        idxMatchedRec=trackInformation("Cancellation Page")
        if idxMatchedRec!=None:
            loop2=True
            while loop2: #inner loop to confirm cancel reservation
                os.system("cls")
                recordLst,found=openFile("reservation_23027964")
                if found: #if the file is found
                    infoInterface('Cancellation Page',recordLst[idxMatchedRec][0],recordLst[idxMatchedRec][1],recordLst[idxMatchedRec][2],recordLst[idxMatchedRec][3],recordLst[idxMatchedRec][4],recordLst[idxMatchedRec][5])
                    print("\tEnter [1] to confirm to cancel this reservation")
                    print("\tEnter [2] to cancel another reservation")
                    print(dashLn)
                    opt=input("\tSelect option option >> ")
                    if opt.upper()=="B":
                        step=99
                    elif opt.upper()=="Q":
                        stopProg()
                    elif opt not in ["1","2"]:
                        input(invalidOpt)
                    else:
                        if opt==1:
                            recordLst.pop(idxMatchedRec)
                            writeFile('reservation', recordLst)
                            input("\tThe reservation is cancelled successfully, press ENTER to continue")
                        loop2=False
                else: #if the file is not found
                    loop2=False #exit inner loop
        else: #if idxMatchedRec is none
            loop=False #exit the outer loop

###DISPLAY RESERVATION###

def displayInterface(record,pageName): #interface of display reservation
    cover()
    print("\t                                      %s"%pageName)
    print(eqlLn)
    header = ['Date', 'Slot', 'Name', 'Email', 'Phone Number', 'Number of People'] #the header of the table
    print("\t%8s %8s %14s %28s       %25s  %8s"%(header[0],header[1],header[2],header[3],header[4],header[5]))
    print(dashLn)
    for x in record: #display each record in table form (each column represents each type of information)
        print("\t%10s %7s  %-25s %-35s %-15s     %-15s"%(x[0],x[1],x[2],x[3],x[4],x[5]))
    print(dashLn)
    print("\tEnter [B] to back to the Reservation Page")
    print("\tEnter [Q] to exit")
    print(dashLn)
    print("\tEnter [1] to display all record and sort from earliest date")
    print("\tEnter [2] to display all record and sort from latest date")
    print("\tEnter [3] to search by date")
    print(dashLn)
    
def displayReservation(): #display reservation page
    step=1
    while step!=99:
        if step==1: #extract the reservation from text file
            record,found=openFile("reservation_23027964")
            if found:
                displayInterface(record,"Display Reservation") #call the function to display the reservation
                step+=1
            else:
                step=99
        elif step==2: 
            opt=input("\tSelect option >> ")
            if opt.upper()=="B":
                step=99
            elif opt.upper()=="Q":
                stopProg()
                step=1
            elif opt in ['1','2','3']:
                match opt:
                    case '1':
                        sorted_items = sorted(record,key=lambda x: x[0]) #sort the record from earliest date (lambda function is used to sort the list by index 0 (date))
                        displayInterface(sorted_items,'Display Reservation - Sort From Earliest')
                    case '2':
                        sorted_items = sorted(record, key=lambda x: x[0], reverse=True) #sort the record from latest date (lambda function is used to sort the list by index 0 (date))
                        displayInterface(sorted_items,'Display Reservation - Sort From Latest')
                    case '3':
                        search_date,valid,back=getDate() #call the function to prompt the user enter date and validate it
                        if valid:
                            search_results = [record for record in record if record[0] == search_date] #extract the record match the date entered
                            if search_results:
                                displayInterface(search_results,'Display Reservation - Search By Date') #display the record using the extracted list
                            else:
                                input("\tNo reservation record found for the specified date, press ENTER to display all record") #if no record is extracted (no record found with the date entered)
                                step=1
                        else:
                            if back:
                                step=99
                            else:
                                step=1
            else:
                step=1
                input(invalidOpt)

###DISH RECOMENDATION###

def menuInterface(menu,status1,status2,product,productName): #interface of menu page
    cover()
    print("\t                                                  Menu")
    print(eqlLn) 
    if status1: #a Boolean variable is used to identify whether the block need to be displayed
        print("\tNo.%5s %25s %32s"%("Type","Name","Price"))
        print(dashLn)
        for i in range(len(menu)):
            print("\t%02d. %-10s %-45s %-10s"%(i+1,menu[i][0],menu[i][1],menu[i][2]))
        print(dashLn)
    if status2: #a Boolean variable is used to identify whether the block need to be displayed
        print("\tThe %s recommended:"%productName)
        print(dashLn)
        print("\tName :",product[1])
        print("\tPrice:",product[-1])
        print(dashLn)
    print("\tEnter [B] to back to the Reservation Page")
    print("\tEnter [Q] to exit")
    print(dashLn)
    print("\tEnter [1] to display all menu")
    print("\tEnter [2] to display dessert menu only")
    print("\tEnter [3] to display dish menu only")
    print("\tEnter [4] to show drinks menu only")
    print("\tEnter [5] to get recommendation for dessert")
    print("\tEnter [6] to get recommendation for dish")
    print("\tEnter [7] to get recommendation for drinks")
    print(dashLn)

def dishMenu():
    step=1
    while step!=99:
        menu=[] #predefined every variable although it is empty so that the same variable name can be passed to the function (error will not occur)
        product=[]
        if step==1: #display the interface
           menuInterface(menu,False,False,product,'') #status1 and status2 is set to False, blocks inside will not be displayed
           step+=1
        elif step==2:
            opt=input("\tSelect option >> ")
            if opt.upper()=="B":
                step=99
            elif opt.upper()=="Q":
                stopProg()
                step=1
            elif opt not in ['1','2','3','4','5','6','7']:
                input(invalidOpt)
                step=1
            else:
                menuRec,found=openFile("menuItems_23027964")
                if found: #if the text file is found
                    dessertMenu=[] #predefined list of each category of menu
                    dishMenu=[]
                    drinksMenu=[]
                    for x in menuRec:
                        if x[0]=="DESSERT":
                            dessertMenu.append(x) #extarct the dessert menu
                        if x[0]=="DISH":
                            dishMenu.append(x) #extract the dish menu
                        if x[0]=="DRINKS":
                            drinksMenu.append(x) #extract the drinks menu
                    match opt:
                        case "1": #display all the menu
                            menuRec.sort()
                            menuInterface(menuRec,True,False,product,'') #block in status1 will be display as it sets to True
                        case "2": #display dessert menu only
                            menuInterface(dessertMenu,True,False,product,'') #block in status1 will be display as it sets to True
                        case "3": #display dish menu only
                            menuInterface(dishMenu,True,False,product,'')  #block in status1 will be display as it sets to True
                        case "4": #display drinks menu only
                            menuInterface(drinksMenu,True,False,product,'')  #block in status1 will be display as it sets to True
                        case "5": #generate a random dessert and display as recommended dessert
                            dessert=random.choice(dessertMenu)
                            menuInterface(menuRec,False,True,dessert,"dessert")  #block in status2 will be display as it sets to True
                        case "6": #generate a random dish and display as recommended dish
                            dish=random.choice(dishMenu)
                            menuInterface(menuRec,False,True,dish,"dish")  #block in status2 will be display as it sets to True
                        case "7": #generate a random drinks and display as recommended drinks
                            drinks=random.choice(drinksMenu)
                            menuInterface(menuRec,False,True,drinks,"drinks")  #block in status2 will be display as it sets to True
                else: #if the text file is not found
                    step=1
                        
if __name__=="__main__":   
    mainMenu()
