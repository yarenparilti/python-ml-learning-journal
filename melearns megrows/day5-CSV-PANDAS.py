print(df.head()) # .head() shows the first 5 rows of the data frame(df)
print(df.shape) # .shape() gives you rows and columns of the df. ex: (1000, 8) = 1000 rows, 8 columns
print(df.columns) # gives you the column names of the df

#ROW    = bir patient/sample/observation
#COLUMN = o patient hakkında ölçülen bir variable/feature

df.info() # you don't have to use "print" with this one. info() already does that
#int64    → integer        42
#float64  → ondalıklı sayı 18.5
#bool     → True / False
#object   → çoğunlukla text/string (ex: gene)

# PANDASTAKI FARK:
#1
genes = []

for patient in patients:
    genes.append(patient["gene"])

    # HAS NOW TURNED INTO:

df["gene"] # Butun dataset'in gene column'unu verir.

#2
total_size = 0

for patient in patients:
    total_size += patient["tumor"]["size"]

average = total_size / len(patients)
#2 in pandas
df["tumor_size"].mean()

#3
P01 → False
P02 → True
P03 → True
P04 → False
df["survived"].sum() #gives you how many "survived = true"s you have in the dataset
# The answer is 2 in this case.
# True == 1, False == 0
df["survived"].mean()
# gives you (0 + 1 + 1 + 0) / 4 = 0.5 --> 50%

# FILTERING

df["tumor_size"] > 15 # Gives you a whole list of True/False of this column.

df[df["tumor_size"] > 15] # Gets you the "True" ones only.
# which is something like:
# id	gene	tumor_size	survived
# P01	TP53	18	        False
# P04	PTEN	21          False


high_risk = df[df["tumor_size"] > 15] 
#which is this function without pandas:
high_risk = []

for patient in patients:
    if patient["tumor"]["size"] > 15:
        high_risk.append(patient)

# Q1, write a dataframe that gives you the survived patients.
survivors = df[df["survived"] == True] # Not = "True", true isn't a string it's a boolean, 
                                       # and you're checking if survived is true, so we use ==, to check if it is.
#or even better:
survivors = df[df["survived"]] # 'cause the survived column is already boolean masked.
 # now 2 conditions at the same time:
 # as in: if patient["tumor"]["size"] > 15 and not patient["survived"]:
high_risk_deceased = df[
    (df["tumor_size"] > 15) & (df["survived"] == False)
] # "&" works as "and" in pandas

# using mask to filter te dataframe:
mask = df["tumor_size"] > 15

high_risk = df[mask]

        # is the same as:

high_risk = df[df["tumor_size"] > 15]

                # or

mask1 = df["tumor_size"] > 15
mask2 = df["survived"] == False

final_mask = mask1 & mask2

high_risk_deceased = df[final_mask]

# mask is always a list of true/false

df["tumor_size"] > 15 # creates the mask
df[df["tumor_size"] > 15] # filters it

df[
    (df["tumor_size"] > 15) &
    (df["survived"] == False)
]                       # filters the scenerios wen both of them are true

# we can also use "|" in pandas as "or"
mask = (df["tumor_size"] >= 15) | (df["survived"] == False)

# Question
tp53_large = df[
    ______________________________
]

    # Answer

tp53_large = df[
    (df["tumor_size"] > 15) & (df["gene"] == "TP53")
]           # this creates 2 masks and then compares them using &:
# True  & True  → True
# False & False → False
# False & False → False
# True  & True  → True
# False & False → False
                            # and then the df[...] on the outside gives you the true outputs only

# .values_counts() gives you the value counts.

df["gene"].value_counts() # bu column'daki her unique değerden kaç tane var?

# example
gene_counts = df["gene"].value_counts()

print(gene_counts["TP53"]) # gives you how many TP53 you have in that list

# .groupby()

| patient | treatment | tumor_size |

| P01       | Drug-A | 10 |
| P02       | Drug-B | 20 |
| P03       | Drug-A | 14 |
| P04       | Drug-B | 16 |
| P05       | Drug-A | 12 |

# Question: Drug-A kullanan hastaların ortalama tumor size'ı kaç? Drug-B'nin kaç?
df.groupby("treatment")["tumor_size"].mean() 
# treatment
# Drug-A    12.0
# Drug-B    18.0

# Another example:
df.groupby("gene")["survived"].mean() #gives you the survived means of all gene groups
    # and survived mean gives you the "survival rate" of these groups.

#.sum()
df.groupby("treatment")["survived"].sum() # gives you the total amount of patients that survived each treatment group
 ## and note that survived count is not enough to say that a treatment was more successful;
 ## so, ".mean()" could be better to use in comparisons

# TASK 1
import pandas as pd

data = {
    "id": ["P01", "P02", "P03", "P04", "P05", "P06", "P07", "P08"],
    "gene": ["TP53", "BRCA1", "EGFR", "TP53", "KRAS", "EGFR", "TP53", "BRCA1"],
    "tumor_size": [18, 12, 7, 21, 15, 16, 9, 14],
    "stage": [3, 2, 1, 4, 2, 3, 1, 2],
    "treatment": ["Drug-A", "Drug-B", "Drug-A", "Drug-C", "Drug-B", "Drug-A", "Drug-C", "Drug-A"],
    "survived": [False, True, True, False, True, True, True, False]
}

df = pd.DataFrame(data)

large_tumors = df[df["tumor_size"] > 15]
survivors = df[df["survived"]]
tp53_large = df[
    (df["tumor_size"] > 15) & (df["gene"] == "TP53")
]
df["gene"].value_counts()
df["tumor_size"].mean()
df["survived"].mean()
df.groupby("treatment")["survived"].mean()
df.groupby("gene")["tumor_size"].mean()

##BONUS
advanced_deceased = df[
    (df["stage"] >= 3) & (df["survived"] == False)
]
advanced_deceased_ids = advanced_deceased["id"]
                # or
advanced_deceased_ids = df[
    (df["stage"] >= 3) & (df["survived"] == False)
]["id"]
