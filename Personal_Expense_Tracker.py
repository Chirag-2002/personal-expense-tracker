"""
    Name : Chirag Nitin Jain
    Date : 7th December 2026
    Project Name : Personal Expense Tracker
"""
"""
-------Database Structure for tracking Expense---------
    
Exp_id Name Savings Expense_type Expense_amt Date   

Exp_id : int 
Name : str (Varchar)
Savings : Int
Expense_type : str (Varchar)
Expense_amt : Int
Date : Datetime

----------Feature----------------

1) Add Expense
2) View Expense
3) Download csv file 

"""

import pandas as pd 

class PersonalExpenseTracker():
    
    def __init__(self):
        self.expense_data = {}
        self.general_data = {}
    
    def add_general_details(self , gen_id , name , savings):
        """
        This method add the general details like id , name and savings 
        Variable : Gen id , name and savings
        Datatypes : Gen_id : int , name : str an savings : int
        """
        self.general_data[gen_id] = {"Name" : name , "Savings" : savings}
        return "Your General Details is added successfully"

    def add_expense(self, Exp_id , Exp_type , Exp_amt , date):
        """
        This method add the expense details like Exp_id , Exp_type , 
        Exp_amt and date  
        Variable : Exp id , Exp_type ,  Exp_amt and date
        Datatypes : Exp_id : int , Exp_type : str  , Exp_amt: int and date : datetime
        """
        self.expense_data[Exp_id] = {"Exp_type" : Exp_type , "Exp_amt" : Exp_amt , "Date" : date}
        return "Your Expense is added successfully"
    
    def display_expense(self):
        """
        This method display the expense 
        """
        for value in self.expense_data.values():
            return f"""
                  Exp type : {value['Exp_type']}
                  Exp amt  : {value['Exp_amt']}
                  Date     : {value['Date']}
                  """
    def display_general_details(self,gen_id):
        """
        This method calculate savings after deducting from expense amt 
        and display the general details
        """
        new_savings = self.general_data[gen_id]["Savings"]
        for j in self.expense_data.values():
            new_savings -= j['Exp_amt']
        
        self.general_data[gen_id]["New_Savings"] = new_savings                   
        return f"""
             Name            : {self.general_data[gen_id]["Name"]}
             Initial Savings : {self.general_data[gen_id]["Savings"]}
             New Savings     : {self.general_data[gen_id]["New_Savings"]}
                    """
    
    def download_to_csv(self):
        """
        This method export the data into csv
        """
        Expense_dataframe = pd.DataFrame.from_dict(self.expense_data , orient="index")
        Expense_dataframe.to_csv("Expense_data" , index=False)
        return Expense_dataframe
  
# ------------For executing in cmd line---------------------------
  
# print("""
#       ****************WELCOME TO PERSONAL EXPENSE TRACKER*****************
#       1) Add General Details 
#       2) Add Expense 
#       3) View Expense
#       4) View General Details
#       5) Download 
#       """)

# pet = PersonalExpenseTracker()
# while True :
#     option = int(input("Enter your choice from the above list : "))
#     print(" ")
#     match option:
#             case 1 :
#                     id = int(input("Enter the serial number to track your details (E.g. 1 ,2 ,or 101 , etc) :"))
#                     name = input("Enter your name : ")
#                     savings = int(input("Enter your savings ; "))
#                     pet.add_general_details(id , name , savings)
#                     print(" ")
#             case 2 :
#                 while True :
#                         Exp_id = int(input("Enter the serial number to track your expense (E.g. 1 ,2 ,or 101 , etc) : "))
#                         Exp_type = input("Enter the type of Expenses (E.g. Food , Travel ,etc) : ")
#                         Exp_amt = int(input("Enter the Expense amount : "))
#                         date = input("Enter the date when the expense happen :")
#                         pet.add_expense(Exp_id , Exp_type , Exp_amt , date)
#                         print(" ")
#                         choice = input("You have enter more expense (Yes/No) :")
#                         print(" ")
#                         if choice == "No":
#                             break
#             case 3:
#                pet.display_expense()  
            
#             case 4 :
#                 pet.display_general_details(id)   
#             case 5 : 
#                 pet.download_to_csv() 