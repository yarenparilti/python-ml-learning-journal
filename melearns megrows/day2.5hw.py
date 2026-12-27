patients = [
    {
        "id": "P01",
        "gene": " tp53 ",
        "tumor": {"size": 8, "stage": 1},
        "treatment": "Drug-A",
        "survived": True
    },
    {
        "id": "P02",
        "gene": "egfr",
        "tumor": {"size": 18, "stage": 3},
        "treatment": "Drug-B",
        "survived": False
    },
    {
        "id": "P03",
        "gene": " BRCA-1 ",
        "tumor": {"size": 13, "stage": 2},
        "treatment": "Drug-A",
        "survived": True
    },
    {
        "id": "P04",
        "gene": "pten ",
        "tumor": {"size": 22, "stage": 4},
        "treatment": "Drug-C",
        "survived": False
    },
    {
        "id": "P05",
        "gene": " TP-53",
        "tumor": {"size": 15, "stage": 2},
        "treatment": "Drug-B",
        "survived": True
    },
    {
        "id": "P06",
        "gene": "kras ",
        "tumor": {"size": 6, "stage": 1},
        "treatment": "Drug-A",
        "survived": True
    },
    {
        "id": "P07",
        "gene": " egfr ",
        "tumor": {"size": 20, "stage": 3},
        "treatment": "Drug-C",
        "survived": False
    },
    {
        "id": "P08",
        "gene": "BRCA-2 ",
        "tumor": {"size": 11, "stage": 2},
        "treatment": "Drug-B",
        "survived": True
    },
    {
        "id": "P09",
        "gene": " pten",
        "tumor": {"size": 17, "stage": 3},
        "treatment": "Drug-A",
        "survived": False
    },
    {
        "id": "P10",
        "gene": "KRAS",
        "tumor": {"size": 9, "stage": 1},
        "treatment": "Drug-C",
        "survived": True
    }
]

def clean_gene(gene):
    return gene.strip().upper().replace("-", "")

def classify_tumor(size):
    if size > 15:
        return "High"
    elif size >= 10:
        return "Medium"
    return "Low"

high_risk_patients = []
survived_patients = []
advanced_deceased = []
tp53_patients = []
total_size = 0
medium_survivors = []
drug_a_count = 0
drug_a_survivor_count = 0

for patient in patients:
    total_size += patient["tumor"]["size"]
    gene = clean_gene(patient["gene"])
    size = patient["tumor"]["size"]
    risk = classify_tumor(size)

    patient["clean_gene"] = gene
    patient["risk"] = risk
    
    print(patient["id"], gene, size, risk)
    if patient["survived"]:
        survived_patients.append(patient["id"])
    if not patient["survived"] and patient["tumor"]["stage"] >= 3:
        advanced_deceased.append(patient["id"])
    if risk == "High":
        high_risk_patients.append(patient["id"])
    if gene == "TP53":
        tp53_patients.append(patient["id"])
    if risk == "Medium" and patient["survived"]:
        medium_survivors.append(patient["id"])
    if patient["treatment"] == "Drug-A":
        drug_a_count += 1
    if patient["treatment"] == "Drug-A" and patient["survived"]:
        drug_a_survivor_count += 1

average_tumor_size = total_size / len(patients)
survival_rate = (len(survived_patients) / len(patients)) * 100


print("High Risk Patients:", high_risk_patients)
print("Survived Patients:", survived_patients)
print("Average Tumor Size:", average_tumor_size)
print("Advanced Deceased:", advanced_deceased)
print("TP53 Patients:", tp53_patients)
print("Medium Survivors:", medium_survivors)
print(len(survived_patients), "Patients survived out of", len(patients))
print("Survival rate:", survival_rate, "%")
print("Drug-A Patients Count:", drug_a_count)
print("Drug-A Survivor Count:", drug_a_survivor_count)




