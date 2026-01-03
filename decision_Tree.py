# DECISION TREE :- classification method

# what is decision tree ? 
'''

decision tree is like root to leaf wherre every level we have filter or question
it is like human brain how human takes decisions means ask one question based on that question ask second question then 
sequencial ask question based on answer yes no  and goes to conclusion

you want to buy pet

root buy pet ? YES (0) (((((((((((categorical so encoding)))))))))))
next level :- for short time or long time ? LONG (1)
next level :- only veg food or nonveg ? VEG (0)
next level :- for fun or special purpose like army ? fun/army ? FUN (0)
then sequencial etc
then goes to ONE LEAF NODE conclude at one node only that is numerical 0 OR 1 because it is classification means not
NOT NOT NOT NOT 0 OR 1 BUT 1 0 2 3 4 5 6 7 SO THIS IS CALLED 8 (0 TO 7) CLASSIFICATION MODEL


EVERY LEAF NODE HAS A LABEL ASSIGNED TO IT
0 LEAF NODE :- HORSE
1 LEAF NODE :- FISH
2 LEAF NODE :- CAT
3 LEAF NODE :- COW
4 LEAF NODE :- DOG
5 LEAF NODE :- OX
6 LEAF NODE :- CAMEL
7 LEAF NODE :- GIRRRAFE


WHY LABEL ASSIGNED TO IT :- THIS IS TERMINATED NODE SO THIS IS THE FINAL PREDICTION OF YOUR MODEL SO PREDICTION SHOULD HAVE
ANSWER THAT UNDERSTANDABLE BY HUMAN USERS

intermidiate node is like a path to better conclusion

SPLITTING :- all the 10 peoples have data 
one person one row but row values are    pet level question 1 , pet level question 2 , pet level question 3 ,
pet level question 4
this is one row and we have 10 rows like this

the root node is you want pet ?

yes NO

basedd on this 10 rows 6 goes to left side yes and 4 goes to right side no

furtherrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrrr

based on this 6 datapoint goes to for short term or long term ?

3 goes to long term then 3 goes to short term

then further one datapoint goes to leaf node other one goes to other leaf node other one goes to other leaf node


handle all numerical inputs, all categorical inputs, all mixed inputs
'''

# based on model input features the mpodel predicts tennis playing YES or NO

'''
DAY          OUTLOOK         TEMP        HUMIDITY        WIND        TENNIS

0            SUNNY           HOT         HIGH            WEAK          NO
1            OVERCAST        HOT         NORMAL          STRONG        NO
3           OVERCAST         HOT         HIGH            WEAK          YES
4            RAINY           HOT         HIGH            WEAK          NO
5            RAINY           HOT         NORMAL          STRONG        NO
6           OVERCAST         HOT         HIGH            WEAK          YES


BUTTTTTTTTTTTTTTTTTTTTTTTT MODEL SEE ONE FEATURE AT A TIME ONE INPUT FEATURE ONLY THAT MODEL SEE

WHICH IS ROOT NODE ?
WE MAKE BEST CHOICE AT EACH STEP

IDENTIFY BEST FEATURE/VARIABLE FOR THE EACH NODE


FIRST FIND ROOT NODE



WE HAVE 8 APPLICATIONS THAT HAVE Y OUTPUT HIRED OR NOT HIRED
based on that data in future after making decisions then then completed process then they think to make a model

root node is give all applications
then itermidiate node is experiance > 5 year or < 5 year   # BUT MODEL TAKES ONE COLUMN ONLY SO NOT MORE INTERMIDIATE NODE
BUT HEAR FOR EXANMPLE
##################################### ONE FEATURE ONE COLUMN TAKES THE MODEL THEN ONE ROOT NODE ONE INTERMIDIATE THEN DIRECT
LEAF NODE

then certification or not on right side and current salary < 50,00,000 or > 50,laks
then further further

hired or rejected AND IN RIGHT SIDE TOO  hired or rejected

8 applicants 4 are > 5 and 4 are belongs to < 5

then from 4 in that 4 have certification

2 hired 2 not hired

2 BELONGS TO 1 CLASS HIRED
2 ARE BELONGS TO 0 CLASS NOT HIRED

IN RIGHT SIDE

FROM 4 THE 3 HAVE > 50,000,00 SALARY

FROM 3 THERE IS 1 HIRED 2 NOT HIRED
1 BELONGS TO 1 CLASS HIRED
2 ARE BELONGS TO 0 CLASS NOT HIRED

IF FROM 4 ALL BELONGS TO 1 CLASS 4 HIRED OR 4 NOT HIRED THAT IS 100% PURE LEAF NODE "PURE LEAF NODE"
PURE HAVE SAME LABELS AND SAME CLASS SO CALLED 100% PURE OR PERFECTLY HOMOGENEOUS
'''
# PLEASEEEEEEEEEEEEEEEEEEEEEE SEEEEEEEEEEEEEEEEEEEEEEE THISSSSSSSSSSSSSSSSSSSSSS
'''
AND WHEN WE NOT FIND 100% PURE LEAF NODES THEN MAKE ANOTHER MORE LEAF NODES MORE LEAF NODES MORE LEAF NODES

AND A TREE WHICH HAVE ONLY ROOT NODE OR ROOT AND DIRECT LEAF NODE THEN THAT IS CALLED """STUB""" TREE

CALCULATE IMPURITY SCOREEEEEEE FOR EACH FOR EACH FOR EACH THEN SELECT ONE

now     MAKE THIS AS A ROOT NODE
'''
# NOW MAKE THIS AS A ROOT NODE

# how to quantify 
'''
entropy :- measure of uncertainity and measure of impurity and measure of unpredictability

100 times biased coin tossed
heads is 98 times
tails is 2 times

then tossed 101th time

then entropy selects 1 HEADS IS SELECTSSSSSSSSSSSSSSSS so it goes to much certainity then it selects heads

but 50 50 then that is very uncertain

'''




































#################################################################################################################
#############
'''
DECISION TREE – Classification Method
What is a Decision Tree?

A decision tree is a supervised machine learning algorithm used mainly for classification (and also for regression).
It follows a tree-like structure, where decisions are made from the root node to the leaf node.

At each level of the tree, the model asks a question (condition) based on one feature.
Depending on the answer (Yes/No or condition true/false), the data moves to the next level.
This process continues sequentially until the model reaches a leaf node, which gives the final prediction.

Decision trees work similarly to human decision-making, where one question leads to another and finally to a conclusion.
'''

#####

'''
Example: Buying a Pet (Human Analogy)

Root node: Do you want to buy a pet? → Yes / No

Next level: Short-term or long-term?

Next level: Vegetarian food or non-vegetarian food?

Next level: For fun or special purpose (army, work)?

The model continues asking questions based on previous answers and finally reaches one leaf node, where the decision is made.
'''


####
'''
Classification Output

In a classification model, the output is a class label.
It can be binary or multi-class.

Example (Multi-class classification): binary (0 or 1 )

Class 0 → Horse

Class 1 → Fish

Class 2 → Cat

Class 3 → Cow

Class 4 → Dog

Class 5 → Ox

Class 6 → Camel

Class 7 → Giraffe

Here, the model predicts one class out of 8 possible classes (0 to 7).
'''


'''
Intermediate Nodes

Intermediate nodes represent decision rules.
They guide the data step-by-step toward a better and more accurate conclusion.
'''

###########

'''
Splitting Concept (Data Flow Explanation)

Assume:

Each person’s data is one row

Each row contains answers to questions like:

Pet question 1

Pet question 2

Pet question 3

Pet question 4

If there are 10 people, then the dataset has 10 rows.

Root node: Do you want a pet?

6 rows go to Yes

4 rows go to No

From the 6 rows:

Next question: Short-term or long-term?

3 go to Long-term

3 go to Short-term

From these, the data continues splitting until:

Some rows reach one leaf

Others reach different leaf nodes'''


#######
'''
Data Types Handling (input features or columns can be)

Decision trees can handle:

Numerical features

Categorical features (after encoding)

Mixed datasets'''

###### VERYYYYYYY INTRESTING ######################

'''
Example: Tennis Prediction Dataset 

The model predicts whether tennis will be played (Yes/No) based on input features.


| Day | Outlook  | Temp | Humidity | Wind   | Tennis |
| --- | -------- | ---- | -------- | ------ | ------ |
| 0   | Sunny    | Hot  | High     | Weak   | No     |
| 1   | Overcast | Hot  | Normal   | Strong | No     |
| 2   | Overcast | Hot  | High     | Weak   | Yes    |
| 3   | Rainy    | Hot  | High     | Weak   | No     |
| 4   | Rainy    | Hot  | Normal   | Strong | No     |
| 5   | Overcast | Hot  | High     | Weak   | Yes    |
'''

############
'''
The decision tree:

-> Looks at one feature at a time

-> Chooses the best feature at each step

-> Makes the best possible split at that node'''

#############
'''
Root Node Selection

The model evaluates all input features

It selects the feature that makes the best split

This feature becomes the root node'''

#########
'''

Hiring Example (Classification Case)

Assume:

8 job applications

Output: Hired (1) or Not Hired (0)

Root node:

All applications start here

First split:

Experience > 5 years or ≤ 5 years

4 applications on each side

Left side (> 5 years):

Certification present or not

2 hired

2 not hired

Right side (≤ 5 years):

Salary > 50,00,000 or ≤ 50,00,000

1 hired

2 not hired

Each split uses only one feature at a time.
👉 One split = one feature only

The model chooses one feature

Applies one condition on that feature

Splits the data into branches
'''
#########

'''
Further Splitting

When a node is not 100% pure, the model:

Creates more splits

Adds more leaf nodes

Continues until stopping conditions are met'''

######

'''
Impurity Calculation

At each node:

Impurity is calculated for each feature

The feature with lowest impurity is selected

That feature becomes the next split (root or intermediate node)'''


#######
'''
Entropy

Entropy measures:

Uncertainty

Impurity

Unpredictability

Example:

A biased coin is tossed 100 times

Heads = 98

Tails = 2

The next toss is highly predictable, so entropy is low.

If:

Heads = 50

Tails = 50

Then uncertainty is high, so entropy is maximum.'''

# Conclusion
'''
Decision trees:

Ask one question at a time

Split data step-by-step

Aim to reach pure leaf nodes

Use impurity measures like entropy to make decisions'''


################################

# i can not understand how root node is selected ?

################################
'''
BIG IDEA (one line)

👉 Root node is the feature that makes the data most “clean” after splitting.

Clean =

Less mixing of classes

More same-label data together'''

##########
'''
STEP 1: What does the model want?

The decision tree wants:

Leaf nodes with only one class

Minimum confusion

Maximum certainty'''

'''
So at the root, it asks:

“If I split on this feature, will the data become cleaner?” s'''

# step 2
'''
STEP 2: What does the model actually do?

Suppose you have 3 input features:

Experience

Salary

Certification

And output:

Hired (1)

Not hired (0)

The model tries ALL features one by one:

Try splitting on Experience

Try splitting on Salary

Try splitting on Certification

⚠️ It does not guess.
It calculates.'''

### step 3
'''
STEP 3: What does it calculate?

For each feature, the model calculates:

Impurity BEFORE split

Impurity AFTER split

Impurity = how mixed the classes are
(Using Entropy or Gini Index)
'''

# step 4
'''
STEP 4: Choose the best split

The feature that:

Reduces impurity the most

Makes child nodes more pure

👉 becomes the ROOT NODE
'''


##
'''
VERY SIMPLE INTUITION EXAMPLE (NO FORMULA)
Dataset (8 applicants)

| Experience | Hired |
| ---------- | ----- |
| >5         | 1     |
| >5         | 1     |
| >5         | 1     |
| >5         | 1     |
| ≤5         | 0     |
| ≤5         | 0     |
| ≤5         | 1     |
| ≤5         | 0     |


Try Feature 1: Experience

5 → all hired (pure ✅)

≤5 → mostly not hired

➡️ Very clean split 👍

Try Feature 2: Salary

Both sides mixed (1 and 0 together)

➡️ Confusing split 👎


Result

✔ Experience creates cleaner groups
❌ Salary does not

👉 Experience becomes ROOT NODE

'''
#############step 5
'''
STEP 5: Then what?

After root node:

The same process repeats independently for each child node

Again, all remaining features are tested

Best one is chosen'''

'''
One golden line (remember this)

The root node is the feature that gives the maximum impurity reduction (maximum information gain).'''

# selecting root node
'''
To select the root node, the decision tree:

Looks at all input columns (features)
Example:

Experience

Salary

Certification

For each column, it performs one split

Experience → >5 and ≤5

Salary → >50,00,000 and ≤50,00,000

Certification → Yes and No

After each split, the data is divided into groups

Each group contains rows with Hired (1) or Not Hired (0)

For each feature’s split, the model checks impurity

If groups are mixed (both 1 and 0) → high impurity

If groups contain mostly one class → low impurity

The feature whose split produces the lowest impurity

i.e., the cleanest separation between Hired and Not Hired
→ is selected as the root node'''

####### simple terms in
'''
means in simple terms 

each column divide in one condition and then direct compare to Y (output) if
this column the whole column is experiance then apply only one condition
experiance <5 > 5 and based on this filter the each value direct compares with Y and make group

>5 hired
>5 hired
<5 not
<5 hired'''



###################333333333333333333333333333333333333333333333333333333333333333
'''
>5  → Hired
>5  → Hired
≤5  → Not Hired
≤5  → Hired
What is happening here (correct understanding)
The model takes one feature → Experience

Applies one condition → >5 and ≤5

This creates two groups

Group 1: Experience > 5
nginx
Copy code
Hired
Hired
👉 This group is 100% pure (very good)

Group 2: Experience ≤ 5
mathematica
Copy code
Not Hired
Hired
👉 This group is mixed (not perfect)

Now the IMPORTANT CLARIFICATION 🔑
❗ The model does NOT require both groups to be perfect.

What it checks is:

Overall impurity after the split

Using both groups together (weighted)

So even if:

One group is perfectly pure

The other group is slightly mixed

👉 The split can still be the best among all features'''



#################################
'''
Your idea (in simple words)

You are saying:

For Experience > 5 → 100% pure

For Experience ≤ 5 → 50% pure

So overall purity feels like ~75%

Then compare this with Salary and Certification

The feature with better overall purity is selected

👉 This intuition is CORRECT.
################################################################
##############################################################
Small but important refinement 🔧

In machine learning:

We do not directly average purity

We calculate weighted impurity


Why weighted?

Because:

Some groups may have more data

Bigger groups matter more than smaller ones

Example:

Experience > 5  → 6 rows (100% pure)
Experience ≤ 5  → 2 rows (50% pure)


This is better than:

Experience > 5  → 1 row (100% pure)
Experience ≤ 5  → 7 rows (50% pure)


So the model weights impurity by group size.


'''

# for intermidiate nodes
'''

Step 2: Build tree step-by-step (top → down)

After root node is fixed:

Data is split

For each child node, the same logic is applied again

Now:

Try remaining features

Choose best split

Create intermediate node

Continue until stopping condition'''


#################################################################################################################
# # entropy :- class1(probabl) log2 (class 1 probab)  + p2 of (class2) log2 p2 (of class2)
#  H = − (p1 ​log2 ​p1   ​+      p2 ​log2 ​p2​)
# 1 class have 3 data points black and 3 data points red then entropy is 1
'''
so maximum impurity 1'''
'''
H=−(0.5log2​0.5+0.5log2​0.5)

H= − (0.5 × −1 + 0.5 × −1) = 1

🔹 Maximum entropy (maximum impurity)
✔ Completely mixed data'''

# 1 class have 6 datapoints and all are red
'''
red :- 6/6    :- 1    (100% pure)
black :- 0/6   :- 0    (no impurity)   entropy is 0      

H=−(1log2 1 +0 log2 0)

0 log2 0 = 0
h = 0
🔹 Minimum entropy (pure node)
✔ No impurity
'''

# 1 class have 2 red 4 black
'''
p(class 1) :- 4/6
p(class 2) :- 2/6  

:-entropy is  0.914 


H= − (0.67 log2​ 0.67 + 0.33 log2​ 0.33)
H≈0.914

🔹 High impurity but not maximum
'''

# 5 red  1 black
'''
p(class 1) :- 5/6 :- 0.83
p(class2) :- 1/6            :- 0.17 

h = 0.63       

H=−(0.83log2​0.83+0.17log2​0.17)

H≈0.65

🔹 Less impurity than 4–2 split
✔ More pure

'''

#  it not cont simple average 2 & 3
'''
simple mean 2+3/2

weighted  :- 0.5(2) + (0.5)3
w1 2 + w2 3
'''

# information gain
'''
h before - h after

entropy before the split - h after the split'''

# we have table in that we have column overlook
'''
overlook have rain sunny overcast

sunny :- 1, 2, 8, 9, 11, row index
overcast :- 3 7 12 13
rain :-4 5 6 10 14

now check labels tennis play or not play of particular column

sunny :- 3 yes no 2
overcast :- 4 yes 0 no
rain :- 2 yes 3 no

now calculate weighted average :-

w1p1 + w2 p2 + w3 p3

= w1 (5/14) + w2 (4/14) + w3(5/14)   this 4/14 and 5/14 is just datapoints which have sunny datqapoints which have overcast
# w1 is 5/14                         w2 is 4/14        w3 is 5/14



gain(outlook ) = 0.94 - (5/14 * i (2/5 , 3/5)  +  4/14 * i (4/4, 0/4)  + 5/14   * i (2/5 , 3/5) )


i (2/5 , 3/5)    is h1 impurity 1   entropy 1
 i (4/4, 0/4)     is h2    entropy 2
  i (2/5 , 3/5)       is h3 entropy 3 
  
Step 4: Information Gain
Gain(Outlook)=0.94 - 0.693 
=0.247


Step 5: Feature selection

Information Gain is calculated for all attributes

Attribute with highest Information Gain is selected as root node

If Outlook has highest gain, then it becomes root
  
  
so it counts for all columnssss and if if if this outlook feature is select for root then ?


Tree construction after selecting Outlook
Overcast

Yes = 4, No = 0

Entropy = 0

✅ Leaf node → Play Tennis = YES



'''


# Gini ::- 1 - you have dataset where outcome can 2 yes or no

#  1 - p(yes)square  + p(no)square

'''
0.5 and 0.5 then 
1 - 0.5square + 0.5square

1 - 0.25 + 0.25
1-  0.5
= 0.5       entropy gives 1 when highest impurity but gini is 0.5 when highest impurity''' 

'''
every is yes

1 -  1square + 0square
1 - 1
= 0'''

# infogain is also count from gini
'''
gini before - gini after'''


###########################################
'''
we select leaf node which is pure that is overcast but what about sunny and rain if we made them intermidisate node 
then where we put alll other columns and if we put all other columns after root node left side other column right side other
column then where we put sunny and rainy i am not able to understand can you explain by visuals or code snippet that makes 
treee'''

'''
First fix this misunderstanding ❗

❌ Wrong idea:

After root node, we put other columns left/right

✅ Correct idea:

After root node, we put VALUES of that column, not other columns.
'''

'''
Step 1: Root node = Outlook

You calculated Information Gain and selected Outlook as root.

Outlook has 3 values:

Sunny
Overcast
Rain
'''


'''
Step 2: Check purity of each branch
Overcast

Yes = 4

No = 0

Entropy = 0 (PURE)

So Overcast becomes a LEAF NODE'''

# key idea
'''
Step 3: What about Sunny and Rain?

They are NOT pure, so:

We do NOT remove them

We do NOT put columns beside them

We split INSIDE them

This is the key idea 🔑
'''

'''
Step 4: Split Sunny using remaining columns

For Sunny subset, we now look at other columns:

Humidity

Wind

Temperature

Suppose Humidity gives highest gain for Sunny.


            Outlook
          /    |       \
       Sunny  Overcast   Rain
        |        |        
     Humidity   YES       
     /     \
  High   Normal
   |        |
  NO       YES
👉 Humidity is placed UNDER Sunny, not beside Outlook.

'''

'''
Step 5: Split Rain separately

Now do the same for Rain, but ONLY using Rain rows.

Suppose Wind gives highest gain.
'''
'''
                 Outlook
          /         |          \
       Sunny      Overcast      Rain
        |             |           |
     Humidity         YES        Wind
     /     \                      /   \
  High   Normal               Strong  Weak
   |        |                   |       |
  NO       YES                 NO      YES
'''


'''
VERY IMPORTANT RULE (WRITE THIS)

Each node uses one column

Child nodes contain values of that column

If node is impure, we:

Take remaining columns

Split inside that node

Different branches can use different columns'''

'''
Decision Tree grows DOWNWARD, not sideways.
Each branch lives its own life.   branch is not whole column it is sunny rain overcast'''

# whether a patient have heart disease or not 1 for yes 0 for no

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv('C:/Users/ABCD/Downloads/heart (1) (1).csv')

print(df.head())
'''
   age  sex  cp  trestbps  chol  fbs  restecg  thalach  exang  oldpeak  slope  ca  thal  target
0   63    1   3       145   233    1        0      150      0      2.3      0   0     1       1
1   37    1   2       130   250    0        1      187      0      3.5      0   0     2       1
2   41    0   1       130   204    0        0      172      0      1.4      2   0     2       1
3   56    1   1       120   236    0        1      178      0      0.8      2   0     2       1
4   57    0   0       120   354    0        1      163      1      0.6      2   0     2       1'''

print(df.shape)
# (303, 14)
print(df.isnull().sum().sum()) # 0

print(df.duplicated().sum()) # 1

df.drop_duplicates(inplace=True)

print(df.duplicated().sum()) # 0

# for i in df.columns:
#    sns.boxplot(df[i])
#    plt.xlabel(i)
#    plt.show()


# since the number of rows is less and medical data so we not remove

from sklearn.model_selection import train_test_split # split the data into training and testing
from sklearn.metrics import accuracy_score, confusion_matrix # to evaluate model performance
from sklearn.tree import DecisionTreeClassifier # load model library model building

x = df.drop('target', axis=1)
y = df['target']

x_train , x_test , y_train , y_test = train_test_split(x,y, test_size=0.30, random_state=42)

dt = DecisionTreeClassifier()

model= dt.fit(x_train , y_train)

y_pred = model.predict(x_test)

acc = accuracy_score(y_test , y_pred) # Accuracy  0.8131868131868132
print("Accuracy ", acc)

acc_in_p = accuracy_score(y_test , y_pred) * 100 # accuracy in percentage
print(acc_in_p) # 81.31868131868131

cm = confusion_matrix(y_test , y_pred)
print(cm)
'''
[[36  6]
 [11 38]]'''
###############################################################################
# to increase the accuracy or performance of the model we use hyperparameter tuning
# trying to imporove the output to select parameters input parameters

# We already built a decision tree, now we try to make it better by choosing the best settings.
# These settings are NOT learned from data, they are given by us.
###############################################################################
# you can decreaset he depth of model (level decrease height decrease)

# second is
'''a node can split by two means any node in binary tree split in two we can change them'''

# third
'''default leaf node is 1 that 1 node then that is leaf node but we can change them'''

# entropy and gini







'''
1️⃣ Why hyperparameter tuning?

Your current model:

DecisionTreeClassifier()


uses default values, which:

may overfit

may underfit

may not give best accuracy

So we try different combinations of parameters and pick the best one.'''


'''
2️⃣ What are those parameters (in simple words)?
🔹 criterion
'criterion': ['gini', 'entropy']


👉 How the tree decides best split

Gini → measures impurity (faster)

Entropy → measures information gain (more theoretical)

📌 Tree will try both and see which works better.'''


'''
max_depth
'max_depth': [3, 5, 13]


👉 Maximum height of the tree

Small depth → simple model (less overfitting)

Large depth → complex model (more overfitting)

📌 Tree will try depth = 3, then 5, then 13.'''



'''
min_samples_split
'min_samples_split': [2, 5, 10]


👉 Minimum samples required to split a node

2 → split easily

10 → split only when enough data

📌 Controls overfitting.'''

'''
min_samples_leaf
'min_samples_leaf': [1, 2, 5]


👉 Minimum samples in a leaf node

1 → very specific rules

5 → more general rules'''



'''
3️⃣ What is param_grid really doing?
param_grid = {
   'criterion' : ['gini', 'entropy'],
   'max_depth': [3,5,13],
   'min_samples_split' : [2,5,10],
   'min_samples_leaf' : [1,2,5]
}


📌 This tells ML:

“Try ALL possible combinations of these values”

Example combinations:

gini, depth=3, split=2, leaf=1

gini, depth=3, split=2, leaf=2

entropy, depth=5, split=10, leaf=5
…and so on.

🔢 Total combinations =
2 × 3 × 3 × 3 = 54 models'''


'''
4️⃣ What is GridSearchCV (IDEA ONLY)?
GridSearchCV(DT, param_grid, scoring='accuracy')


👉 Means:

Build many Decision Tree models

Each with different parameter values

Use cross-validation 
###############################################################3 
what is the cross validation

🔹 First: What problem does Cross-Validation solve?

When you do this:

train_test_split(x, y, test_size=0.30)


👉 The model learns from ONE split only.

If the split is:

lucky → accuracy looks high

unlucky → accuracy looks low

So result depends on how data was split ❌

🔹 Cross-Validation = Repeated Testing

👉 Instead of one train–test split, we do multiple splits.

This gives a more reliable performance estimate.

🔹 Think like this (Real-life example)
Suppose:

You study for an exam

You test yourself only once

That result may be:

easy questions

tough questions

📌 Better idea?

Test yourself many times with different question sets
→ Average score = real capability

That is cross-validation.


.

🔹 k-Fold Cross-Validation (MOST COMMON)
Example: 5-fold CV

Divide data into 5 equal parts

Use:

4 parts → training

1 part → testing

Repeat this 5 times

Each part becomes test set once

Take average accuracy

🔹 Why GridSearchCV uses Cross-Validation?

In this line:

GridSearchCV(DT, param_grid, scoring='accuracy')


Internally it does:

For each parameter combination

Perform k-fold cross-validation

Compute average accuracy

Pick best parameters

📌 So result is not dependent on one lucky split.



🔹 What you have

54 parameter combinations (models)

5-fold cross-validation

👉 In your case
= 54 × 5
= 270 model trainings

🔹 What actually happens (step-by-step)
Step 1: Parameter combinations

GridSearch creates 54 different Decision Tree setups:


Step 2: Cross-validation for EACH model

For ONE model:

Fold 1 → train on 4 folds, test on 1

Fold 2 → train on 4 folds, test on 1

Fold 3 → train on 4 folds, test on 1

Fold 4 → train on 4 folds, test on 1

Fold 5 → train on 4 folds, test on 1

📌 That is 5 trainings, NOT exponential.


Step 3: Average score

For each model:

Accuracy = average of 5 fold accuracies


Step 4: Best model selection

After 270 trainings:

Compare 54 average accuracies

Select best parameters
############################################################

Select best-performing model

📌 It automates trial-and-error.'''

# GridSearchCV is used to test all possible combinations of t
# hese parameters and select the best model based on evaluation metrics like accuracy.

'''
🔴 Key Point to Remember

| Term            | Meaning             |
| --------------- | ------------------- |
| Parameters      | Learned from data   |
| Hyperparameters | Set by user         |
| GridSearchCV    | Automated tuning    |
| Purpose         | Improve performance |
'''


# parameter grid

param_grid = {
   'criterion' : ['gini' , 'entropy'], 
   'max_depth': [3,5,13],  # list(range(1,10))
   'min_samples_split' : [2,5,10],  # list(range(1,10))
   'min_samples_leaf' : [1,2,5] # list(range(1,10))
}
   # in this ml makes model of combination of gini 3 2 1      then gini 3 2 2    then gini 3 2 5    and all other combinations

# DT = DecisionTreeClassifier(random_state=42)


# grid_search= GridSearchCV(DT , param_grid , scoring = 'accuracy')
# grid_search.fit(x_train , y_train)

# print("BEST parameters ", grid_search.best_params_)
# print("Best Accuracy " , grid_search.best_score_)


# # evaluate on test set

# best_model = grid_search.best_estimator_
# test_accuracy = best_model.score(x_test , y_test)
# print("Test accuracy ", test_accuracy)
