import os 

# Specify the directory you want to list
directory_path = '/'

# list of all files and direatories in the spiecifide path
content = os.listdir(directory_path)

# Print each file and direactory
for item in content:
    print(item)