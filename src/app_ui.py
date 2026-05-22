import tkinter as tk
from tkinter import messagebox

from src.user import UserAuthenticator
from src.patient_manager import PatientManager
from src.usage_logger import UsageLogger

class ClinicalDataApp:

	# Initializes the app program
	def __init__(self):

		# Manages user login authentication
		self.authenticator = UserAuthenticator()

		# Manages patient data
		self.patient_manager = PatientManager()

		# Tracks user login and activity
		self.logger = UsageLogger()

		# Creates main window for the application
		self.window = tk.Tk()
		self.window.title("Anisa's Clinical Data Warehouse App")
		self.window.geometry("500x700")

		# Opens login screen when starting the program
		self.create_login_screen()

		# Maintains the application running
		self.window.mainloop()

	# Creates the login screen
	def create_login_screen(self):

		# Creates the title for login screen
		title_label = tk.Label(
			self.window,
			text="User Login",
			font=("Arial", 20)
		)
		title_label.pack(pady=20)

		# Displays space for username input
		username_label = tk.Label(self.window, text="Username")
		username_label.pack()

		self.username_entry = tk.Entry(self.window)
		self.username_entry.pack()

		# Displays space for password input
		password_label = tk.Label(self.window, text="Password")
		password_label.pack()

		self.password_entry = tk.Entry(
			self.window,
			show="*"
		)

		self.password_entry.pack()

		# Creates the login button
		login_button = tk.Button(
			self.window,
			text="Login",
			command=self.login
		)

		login_button.pack(pady=20)

	# Verifies the login credentials used
	def login(self):

		username = self.username_entry.get()
		password = self.password_entry.get()

		# Authenticates username and password
		user = self.authenticator.authenticate(username, password)

		if user:
		
			self.current_user = user

			# Logs successful login
			self.logger.log_action(
				user.username,
				user.role,
				"Login Successful!"
			)

			# Displays main menu
			self.show_main_menu()

		else:

			# Logs failed login
			self.logger.log_action(
				username,
				"Unknown",
				"Failed Login"
			)

			# Displays pop up error message
			messagebox.showerror(
				"Login Failed!",
				"Incorrect username and/or password."
			)

	# Shows main menu based on role of user
	def show_main_menu(self):

		# Clears widgets from previous screen
		for widget in self.window.winfo_children():
			widget.destroy()

		# Displays welcome message for user
		welcome_label = tk.Label(
			self.window,
			text=f"Welcome {self.current_user.username}!",
			font=("Arial", 18)
		)

		welcome_label.pack(pady=20)

		# Displays role of current user
		role_label = tk.Label(
			self.window,
			text=f"Role: {self.current_user.role}"
		)

		role_label.pack(pady=10)

		# Displays menu options for clinician and nurse roles
		if self.current_user.role in ["clinician", "nurse"]:

			buttons = [
				"Retrieve Patient",
				"Add Patient",
				"Remove Patient",
				"Count Visits",
				"View Note",
				"Exit"
			]

		# Displays menu options for admin roles
		elif self.current_user.role == "admin":

			buttons = [
				"Count Encounters",
				"Department Statistics",
				"Monitor Workload",
				"Exit"
			]

		# Displays menu options for management roles
		elif self.current_user.role == "management":

			buttons = [
				"Monitor Revenue",
				"Generate Statistics",
				"Exit"
			]

		# Creates buttons for menu options
		for button_text in buttons:

			if button_text == "Retrieve Patient":
				command = self.retrieve_patient_screen

			elif button_text == "Add Patient":
				command = self.add_patient_screen

			elif button_text == "Remove Patient":
				command = self.remove_patient_screen

			elif button_text == "Count Visits":
				command = self.count_visits_screen

			elif button_text == "View Note":
				command = self.view_note_screen

			elif button_text == "Count Encounters":
				command = self.count_encounters

			elif button_text == "Monitor Workload":
				command = self.monitor_workload

			elif button_text == "Department Statistics":
				command = self.department_statistics

			elif button_text == "Monitor Revenue":
				command = self.monitor_revenue

			elif button_text == "Generate Statistics":
				command = self.generate_statistics

			elif button_text == "Exit":
				command = self.window.destroy

			else:
				command = None

			# Creates menu button
			button = tk.Button(
				self.window,
				text=button_text,
				width=25,
				command=command
			)

			button.pack(pady=5)

	# Creates the retrieve patient screen
	def retrieve_patient_screen(self):

		# Clears widget from previous screen
		for widget in self.window.winfo_children():
			widget.destroy()

		# Displays screen title
		title_label = tk.Label(
			self.window,
			text="Retrieve Patient",
			font=("Arial", 18)
		)

		title_label.pack(pady=20)

		# Displays entry field for patient ID
		patient_id_label = tk.Label(
			self.window,
			text="Enter Patient ID"
		)

		patient_id_label.pack()

		self.patient_id_entry = tk.Entry(self.window)

		self.patient_id_entry.pack()

		# Creates search button on screen
		search_button = tk.Button(
			self.window,
			text="Search",
			command=self.retrieve_patient
		)

		search_button.pack(pady=10)

		# Creates back button to return to main menu
		back_button = tk.Button(
			self.window,
			text="Back to Main Menu",
			command=self.show_main_menu
		)

		back_button.pack(pady=10)

	# Retrieves patient information from the patients.csv file
	def retrieve_patient(self):

		patient_id = self.patient_id_entry.get()

		patient = self.patient_manager.retrieve_patient(patient_id)

		if patient:

			# Logs the retrieval action for user
			self.logger.log_action(
				self.current_user.username,
				self.current_user.role,
				f"Retrieve Patient {patient_id}"
			)

			patient_info = ""

			# Formats the patient information to be displayed
			for key, value in patient.items():

				patient_info+= f"{key}: {value}\n"

			# Displays the patient information requested for retrieval
			messagebox.showinfo(
				"Patient Found",
				patient_info
			)

		else:

			# Displays error message
			messagebox.showerror(
				"Patient Not Found",
				"No patient identified with the Patient ID."
			)

	# Creates screen for add patient function
	def add_patient_screen(self):

		# Clears widget from previous screen
		for widget in self.window.winfo_children():
			widget.destroy()

		# Displays screen title
		title_label = tk.Label(
			self.window,
			text="Add Patient",
			font=("Arial", 18)
		)
		title_label.pack(pady=10)

		# Creates dictionary to store entries
		self.add_entries = {}

		# Identifies patient data fields
		fields = [
			"patient_id",
			"age",
			"gender",
			"bmi",
			"a1c",
			"bp_sys",
			"bp_dia",
			"smoking"
		]

		# Creates entry boxes for each patient data field
		for field in fields:
			label = tk.Label(self.window, text=field)
			label.pack()

			entry = tk.Entry(self.window)
			entry.pack()

			self.add_entries[field] = entry

		# Creates submit button
		submit_button = tk.Button(
			self.window,
			text="Submit",
			command=self.add_patient
		)
		submit_button.pack(pady=10)

		# Creates back button
		back_button = tk.Button(
			self.window,
			text="Back to Main Menu",
			command=self.show_main_menu
		)
		back_button.pack()

	# Adds a new patient to the patients.csv file
	def add_patient(self):

		patient_id = self.add_entries["patient_id"].get()

		self.patient_manager.add_patient(
			patient_id,
			self.add_entries["age"].get(),
			self.add_entries["gender"].get(),
			self.add_entries["bmi"].get(),
			self.add_entries["a1c"].get(),
			self.add_entries["bp_sys"].get(),
			self.add_entries["bp_dia"].get(),
			self.add_entries["smoking"].get()
		)

		# Logs the action of the user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			f"Add Patient {patient_id}"
		)

		# Displays success message
		messagebox.showinfo(
			"Success!",
			"Patient info added successfully."
		)

		self.show_main_menu()

	# Creates screen for remove patient function
	def remove_patient_screen(self):

		# Clears widget from previous screen
		for widget in self.window.winfo_children():
			widget.destroy()

		# Displays screen title
		title_label = tk.Label(
			self.window,
			text="Remove Patient",
			font=("Arial", 18)
		)
		title_label.pack(pady=20)

		# Displays entry field for patient ID
		patient_id_label = tk.Label(
			self.window,
			text="Enter Patient ID to Remove Patient"
		)
		patient_id_label.pack()

		self.remove_patient_id_entry = tk.Entry(self.window)
		self.remove_patient_id_entry.pack()

		# Creates the remove button
		remove_button = tk.Button(
			self.window,
			text="Remove",
			command=self.remove_patient
		)
		remove_button.pack(pady=10)

		# Creates the back to main menu button
		back_button = tk.Button(
			self.window,
			text="Back to Main Menu",
			command=self.show_main_menu
		)
		back_button.pack(pady=10)

	# Removes the patient from the patients.csv file
	def remove_patient(self):

		patient_id = self.remove_patient_id_entry.get()

		patient_removed = self.patient_manager.remove_patient(patient_id)

		if patient_removed:

			# Logs the removal action by user
			self.logger.log_action(
				self.current_user.username,
				self.current_user.role,
				f"Remove Patient {patient_id}"
			)

			# Displays success message
			messagebox.showinfo(
				"Success!",
				"Patient info removed successfully."
			)

		else:

			# Displays error message
			messagebox.showerror(
				"Patient Not Found.",
				"No patient identified with the patient ID."
			)

		self.show_main_menu()

	# Creates the count visits screen
	def count_visits_screen(self):

		# Clears widget from previous screen
		for widget in self.window.winfo_children():
			widget.destroy()

		# Displays screen title
		title_label = tk.Label(
			self.window,
			text="Count Visits",
			font=("Arial", 18)
		)
		title_label.pack(pady=20)

		# Creates entry field for date
		date_label = tk.Label(
			self.window,
			text="Enter Date (YYYY-MM-DD)"
		)
		date_label.pack()

		self.visit_date_entry = tk.Entry(self.window)
		self.visit_date_entry.pack()

		# Creates the count visits button
		count_button = tk.Button(
			self.window,
			text="Count Visits",
			command=self.count_visits
		)
		count_button.pack(pady=10)

		# Creates the back to main menu button
		back_button = tk.Button(
			self.window,
			text="Back to Main Menu",
			command=self.show_main_menu
		)
		back_button.pack(pady=10)

	# Counts visits on specific encounter date entered
	def count_visits(self):

		encounter_date = self.visit_date_entry.get()

		visit_count = self.patient_manager.count_visits(encounter_date)

		# Logs the count visits action of user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			f"Count Visits {encounter_date}"
		)

		# Displays visit count pop up screen
		messagebox.showinfo(
			"Visit Count",
			f"Number of visits on {encounter_date}: {visit_count}"
		)

		self.show_main_menu()

	# Creates screen for view note action
	def view_note_screen(self):

		# Clears widget from previous screen
		for widget in self.window.winfo_children():
			widget.destroy()

		# Displays screen title
		title_label = tk.Label(
			self.window,
			text="View Note",
			font=("Arial", 18)
		)
		title_label.pack(pady=20)

		# Creates entry field for patient ID
		patient_id_label = tk.Label(self.window, text="Enter Patient ID")
		patient_id_label.pack()

		self.note_patient_id_entry = tk.Entry(self.window)
		self.note_patient_id_entry.pack()

		# Creates entry field for encounter date
		date_label = tk.Label(self.window, text="Enter Date (YYYY-MM-DD)")
		date_label.pack()

		self.note_date_entry = tk.Entry(self.window)
		self.note_date_entry.pack()

		# Creates button to view note
		view_button = tk.Button(
			self.window,
			text="View Note",
			command=self.view_note
		)
		view_button.pack(pady=10)

		# Creates back to main menu button
		back_button = tk.Button(
			self.window,
			text="Back to Main Menu",
			command=self.show_main_menu
		)
		back_button.pack(pady=10)

	# Displays information from clinical note of patient
	def view_note(self):

		patient_id = self.note_patient_id_entry.get()
		note_date = self.note_date_entry.get()

		note = self.patient_manager.view_note(patient_id, note_date)

		if note:

			# Logs view note action of user
			self.logger.log_action(
				self.current_user.username,
				self.current_user.role,
				f"View Note {patient_id}"
			)

			note_info = ""

			# Formats display of note information
			for key, value in note.items():
				note_info += f"{key}: {value}\n"

			# Displays clinical note message
			messagebox.showinfo(
				"Clinical Note",
				note_info
			)

		else:

		    messagebox.showerror(
		        "Patient Not Found.",
		        "No note found on that date for that patient."
		    )
	# Counts total patient encounters in encounters.csv file
	def count_encounters(self):

		encounter_count = self.patient_manager.count_encounters()

		# Logs count encounter action of user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			"Count Encounters"
		)

		# Displays encounter count message
		messagebox.showinfo(
			"Encounter Count",
			f"Total Encounters: {encounter_count}"
		)

	# Displays workload data per provider
	def monitor_workload(self):

		provider_counts = self.patient_manager.monitor_workload()

		# Logs monitor workload action by user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			"Monitor Workload"
		)

		workload_text = ""

		# Formats workload data
		for provider, count in provider_counts.items():

			workload_text += f"{provider}: {count} encounters\n"

		# Displays provider workload data
		messagebox.showinfo(
			"Provider Workload",
			workload_text
		)

	# Displays statistics for department encounters
	def department_statistics(self):

		department_counts = self.patient_manager.department_statistics()

		# Logs department statistics action by user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			"Department Statistics"
		)

		statistics_text = ""

		# Formats department statistics
		for department, count in department_counts.items():

			statistics_text += f"{department}: {count} encounters\n"

		# Displays department statistics information
		messagebox.showinfo(
			"Department Statistics",
			statistics_text
		)

	# Displays revenue information by department
	def monitor_revenue(self):

		department_revenue = self.patient_manager.monitor_revenue()

		# Logs monitor revenue action by user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			"Monitor Revenue"
		)

		revenue_text = ""

		# Formats department revenue
		for department, revenue in department_revenue.items():
			revenue_text += f"{department}: ${revenue: .2f}\n"

		# Displays department revenue information
		messagebox.showinfo(
			"Department Revenue",
			revenue_text
		)

	# Generates statistics on all patient information
	def generate_statistics(self):

		statistics = self.patient_manager.generate_statistics()

		# Logs generate statistics action by user
		self.logger.log_action(
			self.current_user.username,
			self.current_user.role,
			"Generate Statistics"
		)

		statistics_text = ""

		# Formats patient information statistics
		for stat, value in statistics.items():
			statistics_text += f"{stat}: {value}\n"

		# Displays patient statistics information
		messagebox.showinfo(
			"Patient Statistics",
			statistics_text
		)
