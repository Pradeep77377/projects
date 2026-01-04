import os

#specify the directory you want to list
directory_path ='/new folder'

#list all files and directories in the specified path
content =os.listdir(directory_path)

#print each file and directory name 
for item in contents:
    print(item)