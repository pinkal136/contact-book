Contact Book
Project Description

Contact Book is a menu-driven Python application that allows users to manage their contacts using a JSON file.

Contacts remain saved between program runs.

Features
Add new contacts.
List all contacts.
Search contacts using part of a name.
Edit existing contacts.
Delete contacts.
Save contacts in a JSON file.
Automatically load saved contacts when the program starts.
Start with an empty contact list if the JSON file is missing or invalid.
Technologies Used
Python 3
JSON module
OS module
Project Structure
text
contact-book/
├── contact_book.py
├── contacts.json
└── README.md

How to Run
Install Python 3.
Download or clone this repository.
Open the project folder in VS Code.
Open the terminal.
Run:
bash
python contact_book.py

Menu Options
Add Contact
List Contacts
Search Contact
Edit Contact
Delete Contact
Exit
Data Storage

All contacts are stored in contacts.json.

Each contact contains:

Name
Phone number
Email address

The application automatically creates the JSON file when the first contact is added.

Error Handling
Missing JSON files start with an empty contact list.
Invalid JSON files start with an empty contact list.
Empty names are rejected.
Invalid menu selections are handled.
Decisions Made
JSON was selected for permanent data storage.
Contact names are searched without case sensitivity.
Partial-name matching is supported.
Phone numbers are stored as strings.
Existing contact details can be kept unchanged while editing by leaving the field blank.
Author

Pinkal sutariya