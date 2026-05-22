import csv

# Stores info about user
class User:

	# Initializes a user object with username and role
	def __init__(self, username, role):
		self.username = username
		self.role = role

# Handles the user login authentication
class UserAuthenticator:

	# Stores the location of the credentials.csv file
	def __init__(self):
		self.credentials_file = "data/credentials.csv"

	# Verifies the username and password provided against credentials.csv file
	def authenticate(self, username, password):
		# Opens the credentials file for reading
		with open(self.credentials_file, "r", newline="") as file:
			reader = csv.DictReader(file)

			# Checks in each row for any matching credentials
			for row in reader:
				if row["username"] == username and row["password"] == password:
					# Returns a User object if login successful
					return User(row["username"], row["role"])

		# Returns None if login fails
		return None