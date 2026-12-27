patients = [
    {"id": "P01", "tumor_size": 9,  "survived": True,  "gene": "TP53"},
    {"id": "P02", "tumor_size": 16, "survived": False, "gene": "EGFR"},
    {"id": "P03", "tumor_size": 13, "survived": True,  "gene": "PTEN"},
    {"id": "P04", "tumor_size": 22, "survived": False, "gene": "TP53"},
    {"id": "P05", "tumor_size": 7,  "survived": True,  "gene": "BRCA1"},
    {"id": "P06", "tumor_size": 11, "survived": True,  "gene": "EGFR"}
]
survived_patients = []
total_tumor_size = 0
survived_count = 0
tumor_size_plus12_deceased = []

def classify_tumor(size):
    if size > 15:
        return "High"
    elif size >= 10:
        return "Medium"
    else:
        return "Low"

for patient in patients:
    total_tumor_size += patient["tumor_size"]
    result = classify_tumor(patient["tumor_size"])
    print(patient["id"], patient["gene"], result, "Risk")
    if patient["survived"]:
        survived_patients.append(patient["id"])
        survived_count += 1
    if patient["tumor_size"] > 12 and not patient["survived"]:
        tumor_size_plus12_deceased.append(patient["id"])

average_tumor_size = total_tumor_size / len(patients)
survival_rate = (survived_count / len(patients)) * 100

print("Average tumor size:", average_tumor_size)
print("Survival rate:", round(survival_rate,2),  "%")
print("Total patients:", len(patients))
print(survived_count, "patients survived out of", len(patients))

print("Survived patients:", survived_patients)
print("Deceased patients with tumor size > 12:", tumor_size_plus12_deceased)
