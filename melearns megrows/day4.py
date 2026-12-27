patients = [
    {
        "id": "P01",
        "gene": " tp53 ",
        "tumor": {"size": 18, "stage": 3},
        "survived": False
    },
    {
        "id": "P02",
        "gene": " BRCA-1 ",
        "tumor": {"size": 12, "stage": 2},
        "survived": True
    },
    {
        "id": "P03",
        "gene": "egfr ",
        "tumor": {"size": 7, "stage": 1},
        "survived": True
    },
    {
        "id": "P04",
        "gene": " PT-EN ",
        "tumor": {"size": 21, "stage": 4},
        "survived": False
    },
    {
        "id": "P05",
        "gene": "kras",
        "tumor": {"size": 15, "stage": 2},
        "survived": True
    },
    {
        "id": "P06",
        "gene": " tp-53",
        "tumor": {"size": 9, "stage": 1},
        "survived": True
    }
]

high_risk_ids = []
high_risk_deceased = []
survived_ids = []
tp53_ids = []
total_size = 0

def analyze_patient(patient):
    clean_gene =  patient["gene"].strip().upper().replace("-","")

    if patient["tumor"]["size"] > 15:
        risk = "High"
    elif patient["tumor"]["size"] >= 10:
        risk = "Medium"
    else:
        risk = "Low"

    patient["clean_gene"] = clean_gene
    patient["risk"] = risk

    return patient

for patient in patients:
    analyze_patient(patient)

    total_size += patient["tumor"]["size"]

    if patient["risk"] == "High":
        high_risk_ids.append(patient["id"])

    if patient["risk"] == "High" and not patient["survived"]:
        high_risk_deceased.append(patient["id"])

    if patient["clean_gene"] == "TP53":
        tp53_ids.append(patient["id"])

    if patient["survived"]:
        survived_ids.append(patient["id"])

    print(patient["id"], patient["clean_gene"], patient["risk"])

survival_rate = len(survived_ids) / len(patients) * 100
average_tumor_size = total_size / len(patients)

print("High risk IDs:", high_risk_ids)
print("High risk deceased", high_risk_deceased)
print("Survived IDs:", survived_ids)
print("TP53 IDs", tp53_ids)
print("Average Tumor Size:", round(average_tumor_size, 2))
print("Survival Rate", round(survival_rate, 2), "%")






#
patients = [
    {
        "id": "P01",
        "tumor": {"size": 22, "stage": 4}
    },
    {
        "id": "P02",
        "tumor": {"size": 15, "stage": 3}
    },
    {
        "id": "P03",
        "tumor": {"size": 10, "stage": 2}
    },
    {
        "id": "P04",
        "tumor": {"size": 9, "stage": 1}
    },
    {
        "id": "P05",
        "tumor": {"size": 16, "stage": 3}
    },
    {
        "id": "P06",
        "tumor": {"size": 4, "stage": 1}
    },
    {
        "id": "P07",
        "tumor": {"size": 13, "stage": 2}
    }
]
def classify(patient):
    if patient["tumor"]["size"] > 15:
        risk = "High"
    elif patient["tumor"]["size"] >= 10:
        risk = "medium"
    else:
        risk = "low"

    patient["risk"] = risk
    return patient

for patient in patients:
    print(classify(patient))