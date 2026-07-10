import csv

#with open('random_user_data_1000.csv', mode='r') as file:
    
    #csv_reader = csv.reader(file)
    #csv_reader = csv.DictReader(file)
    
    #next(csv_reader)  # Skip the header row
    #for row in csv_reader:
       # print(row)
       # print(row[0])  # Print the first column of each row
       #print(row['Name'])  # Print the 'Name' column of each row
       
####################### use of pandas library to read csv file

import pandas as pd

data = pd.read_csv('random_user_data_1000.csv')
print (data)

for column in data.columns:
    print(column)  # Print the column names