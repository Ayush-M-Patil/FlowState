#FlowState
1. Project Description
A local tool that cleans messy datasets with full transparency. It profiles the data, finds problems, and proposes fixes with explanations. Nothing changes until the user approves. Once a dataset is clean, the tool keeps watching it: whenever new data is appended, it checks the new rows against everything it learned from the clean data and flags errors and suggested corrections, each with an explanation, for the user to approve.

2. Learning
-mkdir :- Creates Directory
-cd :- Gets us into that directory
-.venv :- A virtual environment for your project. (A private box for libraries for your project in order to avoid clashes between different projects)
-polar library :- a dataframe library
-py -c :- running one line in python in terminal
-pip freeze :- lists every installed library and its version.
-M main :- main line of your codes
-push :- uploads your snapshots

3. Errors
-could not prase float as an integer
So, what happened was, polar doesn't know the data type of columns, so inorder to identify the data type, polars reads the first 100 samples and then according to the data it identifies each column. So on reading the first 100 rows it identified it as int and when a decimal/float came it couldn't find such data type, so the code crashed.
Solution :- telling it to read more rows, 
using : infer_schema_length