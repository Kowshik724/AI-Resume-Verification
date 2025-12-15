import os

print("Current folder:", os.getcwd())
print("Files here:", os.listdir())

resumes_folder = os.path.join(os.getcwd(), "resumes")
print("Resumes folder exists?", os.path.exists(resumes_folder))
if os.path.exists(resumes_folder):
    print("Files in resumes folder:", os.listdir(resumes_folder))
