patient = {
    "id": "P21",
    "gene": " brca-1 ",
    "tumor": {
        "size": 18,
        "stage": 3
    },
    "survived": False
}
def analyze_patient(patient):
    clean_gene = patient["gene"].strip().upper().replace("-","")
    
    if patient["tumor"]["size"] > 15:
        risk = "High"
    elif patient["tumor"]["size"] >= 10:
        risk = "Medium"
    else:
        risk = "Low"

    patient["clean_gene"] = clean_gene
    patient["risk"] = risk

    return patient

result = analyze_patient(patient)

print(result)
print(patient)


#Q1
def analyze_patient(patient):
    patient["risk"] = "High"

patient = {"id": "P01"}

result = analyze_patient(patient)

print(patient) # {'id': 'P01', 'risk': 'High'}
print(result) # None (There's no "return" in the function. Therefore, there's simply no output.)

#Questions...
patient = {"id": "P01"}

def analyze_patient(patient):
    patient["risk"] = "High"

print(patient) # {'id': 'P01'}, no risk 
#but if you call the function;
patient = {"id": "P01"}

def analyze_patient(patient):
    patient["risk"] = "High"

analyze_patient(patient) # You called the function. "Patient" is now changed.

print(patient) # {'id': 'P01', 'risk': 'High'}

#   def function(...):       → function'ı TANIMLADIM

#   function(...)            → function'ı ÇALIŞTIRDIM

#   x = function(...)        → function'ı ÇALIŞTIRDIM
#                           + return ettiği şeyi x'e koydum

# Enough for today, I'm sick as fuckkk//: 


print("Analyzed tumor", analyze_patient)


def analyze_tumor(size):
    return 