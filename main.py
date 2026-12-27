##################### Extra Hard Starting Project ######################
import pandas as pd
import datetime
import random
import smtplib


birthday=pd.read_csv("birthdays.csv")
date=datetime.datetime.now()
month=int(date.strftime("%m"))
day=int(date.strftime("%d"))


def random_file():
    file_1 = open("letter_templates/letter_1.txt", "r")
    file_2 = open("letter_templates/letter_2.txt", "r")
    file_3 = open("letter_templates/letter_3.txt", "r")

    all_files = [file_1, file_2, file_3]
    return random.choice(all_files)

my_email="myemail"
my_password="mypasswords"

for index,row in birthday.iterrows():
    if row.month==month and row.day==day:

        name=row["name"]
        email=row["email"]
        file = random_file()
        updated_letter = file.read().replace("[NAME]", name)
        file.close()
        with smtplib.SMTP("smtp.gmail.com") as connection:
            connection.starttls()
            connection.login(my_email,my_password)
            connection.sendmail(from_addr=my_email,to_addrs=row["email"],msg=updated_letter)

        print(f"{updated_letter}\n")








