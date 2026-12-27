patient = {
    "id": "P08",
    "gene": "TP53",
    "tumor_size": 11
}
patient["tumor_size"] = 14
patient["survived"] = True
del patient["gene"]

#print(len(patient))
#print(patient["gene"]) #KeyError: 'gene'
#print(patient.get("gene")) #None

#.get() gets you the value of the key, if it exists, otherwise it returns None or a default value you can specify
gene = patient.get("gene", "Unknown")
print(gene) #Unknown (is the default value we specified)

#in gives you True / False
print("gene" in patient)
print("age" in patient)
print("PTEN" in patient)

#"TP53" in patient.values() would be True, because "TP53" is a value in the dictionary, not a key.

#.keys(),.values(),.items() give you the keys, values, and key-value pairs of the dictionary, respectively.
for key, value in patient.items():
    print(key, value)

#TASK1
patient = {
    "id": "P10",
    "gene": "EGFR",
    "tumor_size": 21,
    "survived": False
}

for key, value in patient.items():
    print(key, "=", value)

#NESTED DICTIONARIES
patient = {
    "id": "P11",
    "tumor": {
        "size": 18,
        "stage": 3
    },
    "gene": {
        "name": "TP53",
        "mutated": True
    }
}
patient["tumor"]["size"] = 20
patient["gene"]["mutated"] = False
patient["tumor"]["grade"] = 2

#TASK2
patients = [
    {
        "id": "P01",
        "tumor": {"size": 8, "stage": 1},
        "gene": {"name": "TP53", "mutated": True}
    },
    {
        "id": "P02",
        "tumor": {"size": 17, "stage": 3},
        "gene": {"name": "EGFR", "mutated": False}
    },
    {
        "id": "P03",
        "tumor": {"size": 14, "stage": 2},
        "gene": {"name": "BRCA1", "mutated": True}
    }
]
for patient in patients:
    print(patient["id"], patient["gene"]["name"], patient["tumor"]["size"])

#STRING OPERATIONS
##.upper(), .lower(), .title() change the case of the string.
gene = "Tp53"
print(gene.upper())  # TP53
print(gene.lower())  # tp53
print(gene.title())  # Tp53
### if you wanna save that change, you need to assign it back to the variable
gene = gene.upper()
print(gene)  # TP53
##.strip() removes whitespace from the beginning and end of a string.
gene = "   TP53   "
gene = gene.strip()
print(gene)  # TP53
##.replace(old, new) replaces all occurrences of old with new in the string.
gene = "BRCA-1"
gene = gene.replace("-", "")
print(gene)  # BRCA1

### OR
gene = "    brca-1   "
clean_gene = gene.strip().upper().replace("-", "")
print(clean_gene)

##in in strings checks if you have those characters in a string (True/False)
gene = "TP53_MUTATED"

print("TP53" in gene) #True
print("tp53" in gene) #False, it's case sensitive, "TP53" != "tp53"
# "if "TP53" in gene.upper():" IS THE WAY TO GO
#mfs still having problems with stops 
#[5:11]  # 11 dahil değil
#[5:]    # stop YOK → sona kadar HER ŞEY
##.startswith(), .endswith() (True/False)
##.split() 
sample = "P01,TP53,12,True"

parts = sample.split(",") #["P01", "TP53", "12", "True"] 
#sample          # string
#parts           # list
#parts[0]        # "P01"
#parts[1]        # "TP53"
data = "P07|BRCA-1|18|False"
parts = data.split("|") # ["P07", "BRCA-1", "18", "False"]
data.split("-") # ["P07|BRCA", "1|18|False"]
parts[1].replace("-", "") 

## LIST OPERATIONS
##.append(), .remove(), .pop()
genes = ["TP53", "EGFR", "PTEN", "BRCA1"]

genes.remove("PTEN")
removed = genes.pop(0)
genes.append("KRAS")

print(genes) # ["EGFR", "BRCA1", "KRAS"]
print(removed) # "TP53"
##funfact, genes.pop() removes the last data of your list

###task
genes = ["TP53", "EGFR", "PTEN", "BRCA1"]

x = genes.pop()
genes.remove("EGFR")
genes.append(x)

print(genes) # ["TP53", "PTEN", "BRCA1"]
print(x) # "BRCA1"
print(len(genes)) #3

# in = is there ?
if "TP53" in genes:
    print("TP53 found")

#.count()
genes = ["TP53", "EGFR", "TP53", "PTEN", "TP53"]

genes.count("TP53") #3
#.index()
genes.index("PTEN") #3
print("PTEN" in genes) # True

#.sort() "CHANGES" AND SAVES the EXISTING list in an ascending order
genes = ["TP53", "BRCA1", "EGFR", "PTEN"]

genes.sort() #["BRCA1", "EGFR", "PTEN", "TP53"] #changes the list alphabetically
#genes.sort(reverse=True)) #['TP53', 'PTEN', 'EGFR', 'BRCA1']
print(genes)

#.sorted() generates a NEW sorted list 
sizes = [18, 7, 22]

sorted_sizes = sorted(sizes)
print(sizes)
print(sorted_sizes)

##task
sizes = [15, 6, 21, 10]

sorted_sizes = sorted(sizes) #sorted_sizes = [6, 10, 15, 21]
sizes.append(8) #sizes = [15, 6, 21, 10, 8]
sizes.sort(reverse=True) #[21, 15, 10, 8, 6]

print(sorted_sizes) #[6, 10, 15, 21]
print(sizes) #[21, 15, 10, 8, 6]

## while & break

#this shit gives you 1 2 3 4 5:
x = 1
while x <= 10:
    print(x)

    if x == 5:
        break

    x += 1 
#and this shit gives you 1 2 3 4:
x = 1
while x <= 10:
    if x == 5:
        break #breaks the while loop, so whole code below also breaks

    print(x)
    x += 1

# Another one
x = 2

while x < 10:
    print(x)
    x += 2

    if x == 6:
        break

print("Final:", x) # outside the loop
#2
#4
#Final: 6

# The difference between break and return is one of them is for breaking the loop, and the other one is for breaking the FUNCTION
#see for break example:
while condition:
    if something:
        break
print("hello") # still prints hello
#for return:
def test():
    if something:
        return

    print("hello") # will not print, 'cause it's inside the function

# FUNCTIONS II
## more than one parameter..?
#eg1
def patient_summary(patient_id, gene):
    return patient_id + " - " + gene
result = patient_summary("P01", "TP53")
print(result) # P01 - TP53

#eg2
def calculate_growth(initial_size, growth):
    final_size = initial_size + growth
    return final_size
size = calculate_growth(12, 4) # 16

#eg3
def patient_risk(size, mutated):
    if size > 15 and mutated:
        return "High"
    else:
        return "Standard"
patient_risk(18, True) # "High"
patient_risk(18, False) # "Standard"

#TASK1
def calculate_score(size, survived):
    if survived:
        return size * 2
    else:
        return size

a = calculate_score(10, True)
b = calculate_score(15, False)
c = calculate_score(a, True)

print(a) # 20
print(b) # 15
print(c) # 40 (a = 20)
# setting a default parameter:
def calculate_growth(size, growth=2): #growth=2 is the default if not given 
    return size + growth
calculate_growth(10) #12
calculate_growth(10, 5) #15

#TASK2 huhh
def adjust_size(size, increase=2):
    return size + increase


def classify(size):
    if size >= 15:
        return "High"
    return "Low"


def analyze(size):
    new_size = adjust_size(size)
    result = classify(new_size)
    return result


a = analyze(12)
b = analyze(14)

print(a) # "Low"
print(b) # "High"

#DAY2FINAL_BOSS
patients = [
    {"id": "P01", "gene": " tp53 ", "size": 8},
    {"id": "P02", "gene": "egfr", "size": 14},
    {"id": "P03", "gene": " brca-1 ", "size": 19}
]

def clean_gene(gene):
    return gene.strip().upper().replace("-", "")

def classify(size):
    if size >= 15:
        return "High"
    elif size >= 10:
        return "Medium"
    return "Low"

results = []

for patient in patients:
    gene = clean_gene(patient["gene"])
    risk = classify(patient["size"])

    if risk != "Low":
        results.append(gene)

print(results) # ["EGFR", "BRCA1"]
print(len(results)) # 2
print(results[-1]) # BRCA1
