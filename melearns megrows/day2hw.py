patients = [
    {
        "id": "P01",
        "gene": " tp53 ",
        "tumor": {"size": 8, "stage": 1},
        "survived": True
    },
    {
        "id": "P02",
        "gene": "EGFR ",
        "tumor": {"size": 17, "stage": 3},
        "survived": False
    },
    {
        "id": "P03",
        "gene": " brca-1",
        "tumor": {"size": 14, "stage": 2},
        "survived": True
    },
    {
        "id": "P04",
        "gene": "pten",
        "tumor": {"size": 21, "stage": 4},
        "survived": False
    },
    {
        "id": "P05",
        "gene": " TP-53 ",
        "tumor": {"size": 11, "stage": 2},
        "survived": True
    }
] #tasakli dataset...

high_risk_patients = []
survived_patients = []
advanced_deceased = []
total_size = 0

def clean_gene(gene):
    return gene.strip().upper().replace("-","")

def classify_tumor(size):
    if size > 15:
        return "High"
    elif size >= 10:
        return "Medium"
    else:
        return "Low"

for patient in patients:
    gene = clean_gene(patient["gene"])
    risk = classify_tumor(patient["tumor"]["size"])
    patient["risk"] = risk
    total_size += patient["tumor"]["size"]
    print(patient["id"], gene, risk)
    if patient["tumor"]["stage"] >= 3 and not patient["survived"]:
        advanced_deceased.append(patient["id"])
    if patient["survived"]:
        survived_patients.append(patient["id"])
    if risk == "High":
        high_risk_patients.append(patient["id"])
    
print("High Risk Patients:", high_risk_patients)
print("Deceased patients with advanced tumor:", advanced_deceased)
print("Survived Patients", survived_patients)
print("Average Tumor Size:", (total_size / len(patients)))
print("Survival Rate", len(survived_patients)/len(patients)*100, "%")

