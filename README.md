1. description
   FinTrack is a personal budget and expense tracker ran on python. It allows a user
   to manage financial transactions, manage budget limits, search different
   transactions, monitor spending by different categories, and export financial reports.
   The program allows users to select different features and manage financial information
   via a menu system.

2. setup instructions
   - Download the FinTrack GitHub repository
   - make sure python 3 is installed
   - open the project folder in VS code or Github's codespace
   - Make sure final-project-cmp-sci-131 and transaction.txt are in the same folder
   - open a terminal in the project folder
3. How to run
   - Run this command in the terminal: "python3 final_starter_code.py"
   - the Menu will then appear, input a number from 1-12
4. Command list
   - 1- load transactions
   - 2- view transactions
   - 3- add transactions
   - 4- category summary
   - 5- monthly matrix
   - 6- set budget
   - 7- refund matches
   - 8- search for transaction by date
   - 9- exports a category summary and monthly matrix
   - 10- saves transactions and budget limits
   - 11- restores a previously saved session
   - 12- exits program
5. issues/limits
   - The program uses a simple comma-seperated text file instead of a database
   - transaction descriptions and categories should not contain commas because commas
     operate the file fields
   - dates must follow the MM/DD/YYYY format
   - loading the transaction file more than once during the same session can create
     duplicate transactions because new records are appended
   - The program does not connect to real bank accounts or automatically update
     financial information
   - Refund matching is based on transaction amounts and does not verify that the
     transactions are from the same merchant  
     

