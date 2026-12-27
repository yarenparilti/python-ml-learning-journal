data = [
    ["P01", ["TP53", "EGFR"]],
    ["P02", ["PTEN"]],
    ["P03", ["TP53", "PTEN", "EGFR"]]
]

#print(len(data[1][1])) ##thats a list##


patients = [
    {"id": "P01", "tumor_size": 12},
    {"id": "P02", "tumor_size": 8},
    {"id": "P03", "tumor_size": 15}
]

patients = [
    {"id": "P01", "tumor_size": 12, "survived": True},
    {"id": "P02", "tumor_size": 8, "survived": False},
    {"id": "P03", "tumor_size": 15, "survived": True},
    {"id": "P04", "tumor_size": 6, "survived": True}
]
survived_count = 0
total_size = 0
for patient in patients:
    total_size += patient["tumor_size"]
    if patient["survived"]:
        survived_count += 1
   

print("Total survived:", survived_count)
print("Average tumor size:", total_size / len(patients))

#day 1 goes on
survived_patients = []
survived_patients.append("P01")
len(survived_patients)
print("Survived patients:", survived_patients)

#denemeler
patients = [
    {"id": "P01", "tumor_size": 12, "survived": True},
    {"id": "P02", "tumor_size": 8, "survived": False},
    {"id": "P03", "tumor_size": 15, "survived": True},
    {"id": "P04", "tumor_size": 6, "survived": True}
]
survived_patients = []
large_tumor_patients = []
for patient in patients:
    if patient["survived"]:
        survived_patients.append(patient["id"])
    if patient["tumor_size"] > 10:
        large_tumor_patients.append(patient["id"])
    

print(survived_patients)
print(large_tumor_patients)


#genes
genes = ["TP53", "EGFR", "PTEN", "BRCA1", "KRAS"]

for i in range(len(genes)):
    print(i, genes[i])
range(len(genes)) #perfectly len-1

#task

patients = [
    {"id": "P01", "tumor_size": 12, "survived": True},
    {"id": "P02", "tumor_size": 8, "survived": False},
    {"id": "P03", "tumor_size": 15, "survived": True},
    {"id": "P04", "tumor_size": 6, "survived": True},
    {"id": "P05", "tumor_size": 18, "survived": False}
]

total_patients = len(patients)
survived_count = 0
survived_patients = []
total_tumor_size = 0
large_tumor_patients = []

for patient in patients:
    total_tumor_size += patient["tumor_size"]
    if patient["survived"]:
        survived_count += 1
        survived_patients.append(patient["id"])
    if patient["tumor_size"] > 10:
        large_tumor_patients.append(patient["id"])

average_tumor_size = total_tumor_size / total_patients
survival_rate = survived_count / total_patients * 100


print("Total patients:", total_patients)
print("Survived Count:", survived_count)
print("Survived Patients:", survived_patients)
print("Survival Rate", survival_rate, "%")
print("Patients with large tumor size:", large_tumor_patients)
print("Average tumor size:", average_tumor_size)

#def + return
patients = [
    {"id": "P01", "tumor_size": 12},
    {"id": "P02", "tumor_size": 8},
    {"id": "P03", "tumor_size": 15}
]
def classify_tumor(size):
    if size > 10:
        return "Large"
    else:
        return "Not Large"

for patient in patients:
    result = classify_tumor(patient["tumor_size"])
    print(patient["id"], result)

#function task
def tumor_risk(size):
    if size > 15:
        return "High Risk"
    elif size >= 10:
        return "Medium Risk"
    else:
        return "Low Risk"

risk1 = tumor_risk(18)
risk2 = tumor_risk(12)
risk3 = tumor_risk(6)

print(risk1)
print(risk2)
print(risk3)
# task idk
patients = [
    {"id": "P01", "tumor_size": 12, "survived": True},
    {"id": "P02", "tumor_size": 8, "survived": False},
    {"id": "P03", "tumor_size": 17, "survived": True},
    {"id": "P04", "tumor_size": 5, "survived": True},
    {"id": "P05", "tumor_size": 21, "survived": False}
]

def tumor_risk(size):
    if size > 15:
        return "High Risk"
    elif size >= 10:
        return "Medium Risk"
    else:
        return "Low Risk"

for patient in patients:
    risk = tumor_risk(patient["tumor_size"])
    print("Patient ID:", patient["id"], "Risk Level:", risk)

    #trial and error

def tumor_risk(size):
    if size > 15:
        return "High"
        print("I hate my life :3")
    else:
        return "Low"

print(tumor_risk(12))

#LEN: STRING VE LIST AYRIMI. FOR THE LAST FUCKING TIME.

genes = (["TP53", "EGFR", "PTEN", "BRCA1"])
print(len(genes[len(genes)-1])) #BRCA1])) # HELLFUCKINGYEAHH




