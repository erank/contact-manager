from PySide6.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                               QHBoxLayout, QLabel, QLineEdit, QPushButton, 
                               QListWidget, QMessageBox)
import sys
import json
import os

class ContactManager(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Contact Manager")
        self.setGeometry(100, 100, 600, 400)
        
        self.contacts = []
        self.data_file = "contacts.json"
        self.selected_index = -1
        
        self.load_contacts()
        self.setup_ui()
        self.refresh_contact_list()
    
    def setup_ui(self):
        # Input fields
        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Name")
        
        self.email_input = QLineEdit()
        self.email_input.setPlaceholderText("Email")
        
        self.phone_input = QLineEdit()
        self.phone_input.setPlaceholderText("Phone")
        
        # Buttons
        self.add_button = QPushButton("Add Contact")
        self.add_button.clicked.connect(self.add_contact)
        
        self.update_button = QPushButton("Update Contact")
        self.update_button.clicked.connect(self.update_contact)
        self.update_button.setEnabled(False)
        
        self.delete_button = QPushButton("Delete Contact")
        self.delete_button.clicked.connect(self.delete_contact)
        self.delete_button.setEnabled(False)
        
        self.clear_button = QPushButton("Clear Fields")
        self.clear_button.clicked.connect(self.clear_fields)
        
        # Contact list
        self.contact_list = QListWidget()
        self.contact_list.itemClicked.connect(self.on_contact_selected)
        
        # Layouts
        input_layout = QVBoxLayout()
        input_layout.addWidget(QLabel("Contact Information:"))
        input_layout.addWidget(self.name_input)
        input_layout.addWidget(self.email_input)
        input_layout.addWidget(self.phone_input)
        
        button_layout = QHBoxLayout()
        button_layout.addWidget(self.add_button)
        button_layout.addWidget(self.update_button)
        button_layout.addWidget(self.delete_button)
        button_layout.addWidget(self.clear_button)
        
        input_layout.addLayout(button_layout)
        
        list_layout = QVBoxLayout()
        list_layout.addWidget(QLabel("Contacts:"))
        list_layout.addWidget(self.contact_list)
        
        main_layout = QHBoxLayout()
        main_layout.addLayout(input_layout)
        main_layout.addLayout(list_layout)
        
        container = QWidget()
        container.setLayout(main_layout)
        self.setCentralWidget(container)
    
    def add_contact(self):
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "Error", "Name is required!")
            return
        
        contact = {
            "name": name,
            "email": email,
            "phone": phone
        }
        
        self.contacts.append(contact)
        self.save_contacts()
        self.refresh_contact_list()
        self.clear_fields()
        QMessageBox.information(self, "Success", "Contact added successfully!")
    
    def update_contact(self):
        if self.selected_index < 0:
            return
        
        name = self.name_input.text().strip()
        email = self.email_input.text().strip()
        phone = self.phone_input.text().strip()
        
        if not name:
            QMessageBox.warning(self, "Error", "Name is required!")
            return
        
        self.contacts[self.selected_index] = {
            "name": name,
            "email": email,
            "phone": phone
        }
        
        self.save_contacts()
        self.refresh_contact_list()
        self.clear_fields()
        QMessageBox.information(self, "Success", "Contact updated successfully!")
    
    def delete_contact(self):
        if self.selected_index < 0:
            return
        
        reply = QMessageBox.question(self, "Confirm Delete", 
                                     "Are you sure you want to delete this contact?",
                                     QMessageBox.Yes | QMessageBox.No)
        
        if reply == QMessageBox.Yes:
            del self.contacts[self.selected_index]
            self.save_contacts()
            self.refresh_contact_list()
            self.clear_fields()
            QMessageBox.information(self, "Success", "Contact deleted successfully!")
    
    def on_contact_selected(self, item):
        self.selected_index = self.contact_list.currentRow()
        contact = self.contacts[self.selected_index]
        
        self.name_input.setText(contact["name"])
        self.email_input.setText(contact["email"])
        self.phone_input.setText(contact["phone"])
        
        self.update_button.setEnabled(True)
        self.delete_button.setEnabled(True)
    
    def clear_fields(self):
        self.name_input.clear()
        self.email_input.clear()
        self.phone_input.clear()
        self.selected_index = -1
        self.update_button.setEnabled(False)
        self.delete_button.setEnabled(False)
    
    def refresh_contact_list(self):
        self.contact_list.clear()
        for contact in self.contacts:
            display_text = f"{contact['name']} - {contact['email']} - {contact['phone']}"
            self.contact_list.addItem(display_text)
    
    def save_contacts(self):
        with open(self.data_file, 'w') as f:
            json.dump(self.contacts, f, indent=2)
    
    def load_contacts(self):
        if os.path.exists(self.data_file):
            try:
                with open(self.data_file, 'r') as f:
                    self.contacts = json.load(f)
            except (json.JSONDecodeError, ValueError):
                self.contacts = []

app = QApplication(sys.argv)
window = ContactManager()
window.show()
sys.exit(app.exec())