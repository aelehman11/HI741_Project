import csv

# Performs patient data retrieval, updates data, and performs statistics calculations
class PatientManager:

	# Stores locations of healthcare data files
	def __init__(self):
		self.patients_file = "data/patients.csv"
		self.encounters_file = "data/encounters.csv"
		self.notes_file = "data/notes.csv"
		self.procedures_file = "data/procedures.csv"

	# Retrieves patient records with patient ID
	def retrieve_patient(self, patient_id):
		with open(self.patients_file, "r", newline="") as file:
			reader = csv.DictReader(file)

			for row in reader:
				if row["patient_id"] == patient_id:
					return row

		return None

	# Adds a new patient to the patients.csv file
	def add_patient(
		self,
		patient_id,
		age,
		gender,
		bmi,
		a1c,
		bp_sys,
		bp_dia,
		smoking,
	):
		with open(self.patients_file, "a", newline="") as file:
			writer = csv.writer(file)

			writer.writerow([
				patient_id,
				age,
				gender,
				bmi,
				a1c,
				bp_sys,
				bp_dia,
				smoking
			])

	# Removes a patient from the patients.csv file
	def remove_patient(self, patient_id):
		rows_to_keep = []
		patient_found = False

		with open(self.patients_file, "r", newline="") as file:
			reader = csv.DictReader(file)
			fieldnames = reader.fieldnames

			for row in reader:
				if row["patient_id"] == patient_id:
					patient_found = True
				else:
					rows_to_keep.append(row)

		if patient_found:
			with open(self.patients_file, "w", newline="") as file:
				writer = csv.DictWriter(file, fieldnames=fieldnames)
				writer.writeheader()
				writer.writerows(rows_to_keep)

		return patient_found

	# Counts the total number of patient visits on a certain date
	def count_visits(self, encounter_date):

		visit_count = 0

		with open(self.encounters_file, "r", newline="") as file:

			reader = csv.DictReader(file)

			for row in reader:

				if row["encounter_date"] == encounter_date:

					visit_count += 1

		return visit_count

	# Finds a patient note by using patient ID and encounter date
	def view_note(self, patient_id, note_date):

		with open(self.notes_file, "r", newline="") as file:

			reader = csv.DictReader(file)

			for row in reader:

				if (
					row["patient_id"] == patient_id
					and row["note_date"] == note_date
				):

					return row

		return None

	# Counts the total number of patient encounters
	def count_encounters(self):

		encounter_count = 0

		with open(self.encounters_file, "r", newline="") as file:

			reader = csv.DictReader(file)

			for row in reader:
				encounter_count += 1

		return encounter_count

	# Tracks the total number of encounters per provider
	def monitor_workload(self):

		provider_counts = {}

		with open(self.encounters_file, "r", newline="") as file:

			reader = csv.DictReader(file)

			for row in reader:

				provider_id = row["provider_id"]

				if provider_id not in provider_counts:
					provider_counts[provider_id] = 0

				provider_counts[provider_id] += 1

		return provider_counts

	# Counts the total number of encounters per department
	def department_statistics(self):

		department_counts = {}

		with open(self.encounters_file, "r", newline="") as file:

			reader = csv.DictReader(file)

			for row in reader:

				department = row["department_id"]

				if department not in department_counts:
					department_counts [department] = 0

				department_counts[department] += 1

		return department_counts

	# Calculates the total revenue generated per department
	def monitor_revenue(self):

		encounter_departments = {}

		with open(self.encounters_file, "r", newline="") as file:
			reader = csv.DictReader(file)

			for row in reader:
				encounter_departments[row["encounter_id"]] = row["department_id"]

		department_revenue = {}

		with open(self.procedures_file, "r", newline="") as file:
			reader = csv.DictReader(file)

			for row in reader:
				encounter_id = row["encounter_id"]
				cost = float(row["cost"])

				department_id = encounter_departments.get(encounter_id, "Unknown")

				if department_id not in department_revenue:
					department_revenue[department_id] = 0

				department_revenue[department_id] += cost

		return department_revenue

	# Generates statistical values from healthcare data of patients
	def generate_statistics(self):

		total_age = 0
		total_bmi = 0
		patient_count = 0
		smoking_count = 0

		with open(self.patients_file, "r", newline="") as file:

			reader = csv.DictReader(file)

			for row in reader:

				patient_count += 1
				total_age += int(row["age"])
				total_bmi += float(row["bmi"])

				if row["smoking"] == "True":
					smoking_count += 1

		average_age = total_age / patient_count
		average_bmi = total_bmi / patient_count

		statistics = {
			"Average Age": round(average_age, 3),
			"Average BMI": round(average_bmi, 3),
			"Smoking Patients": smoking_count
		}

		return statistics