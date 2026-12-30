Credentials for Admin
UserName= User
Password= 1234


Restaurant Billing System

1. Project Introduction

Restaurant Billing System is a Python-based desktop application designed to manage restaurant billing operations. It allows users to select food items, enter quantities, calculate bills, and apply GST.

The application also provides item management functionality, allowing the administrator to add new menu items and update their prices.

2. Technologies Used

- Python: Core programming language.
- Tkinter: Used to develop the desktop GUI.
- SQLite: Used to store restaurant menu items and prices.
- Pillow (PIL): Used for loading and displaying images.
- ttk Combobox: Used for selecting menu items and quantities.

3. Key Features

- Restaurant billing interface.
- Dynamic menu item selection.
- Quantity selection.
- Automatic item amount calculation.
- Add and delete items from the current bill.
- Automatic total bill calculation.
- 5% GST calculation.
- Admin functionality to add menu items.
- Update existing item prices.
- Send bill details through email.

4. How the Project Works

1. The application opens with a graphical interface.
2. Menu items are retrieved from the SQLite database.
3. The user selects food items and their quantities.
4. The application calculates the amount for each selected item.
5. The total bill is calculated automatically.
6. GST is added at 5%.
7. Bill details can be sent to the customer's email address.
8. The administrator can add menu items and update their prices.

5. Project Structure

- "main.py" – Main application file.
- "item_list.py" – Database and menu-related operations.
- "mail.py" – Email functionality.
- "Item_list.sqlite" – SQLite database.
- "logo1.png" and "logo2.png" – Application images.
- "requirements.txt" – Project dependencies.

6. How to Run the Project

Prerequisites:

- Python installed on your computer.
- Git installed (optional).

Steps:

1. Download or clone this repository.
2. Open the project folder in VS Code or CMD.
3. Install the required dependencies:

pip install -r requirements.txt

4. Run the application:

python main.py

7. Learning Outcomes

- Python GUI development using Tkinter.
- SQLite database connectivity.
- Database CRUD operations.
- Dynamic data fetching.
- Calculations and input validation.
- Email integration with Python.

8. Project Purpose

This project was developed as a practical exercise to understand how Python, GUI development, and database management can be combined to build a desktop billing application.
