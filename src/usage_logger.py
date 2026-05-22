import csv
from datetime import datetime

# Records login activity and actions by user
class UsageLogger:

	# Stores the location of the usage log file
	def __init__(self):
		self.filename = "data/usage_log.csv"

	# Writes actions and timestamps by user to usage_log file
	def log_action(self, username, role, action):

		# Generates the current date and time for the action
		current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

		# Opens the usage_log file in append mode
		with open(self.filename, "a", newline="") as file:

			writer = csv.writer(file)

			# Writes a new log entry to the usage_log file
			writer.writerow([
				username,
				role,
				action,
				current_time
			])