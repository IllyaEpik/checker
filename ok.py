import os
os.system("git init")
os.system("git remote add origin 'https://github.com/IllyaEpik/checker'")
os.system("git add .")
commitName = input("commit: \n")
branchName = input("\nbranch: \n")
os.system(f"git commit -m '{commitName}'")
os.system(f"git commit -m '{branchName}'")
os.system(f"git push -u origin {branchName}")