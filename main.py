
import os
import urllib.request
import zipfile

# Create dataset folder
os.makedirs("dataset", exist_ok=True)

# Official UCI dataset URL
url = "https://archive.ics.uci.edu/static/public/352/online+retail.zip"

# File locations
zip_path = "dataset/online_retail.zip"
excel_path = "dataset/Online Retail.xlsx"

print("Downloading Online Retail Dataset...")

# Download dataset
urllib.request.urlretrieve(url, zip_path)

print("Download completed!")

# Extract Excel file
with zipfile.ZipFile(zip_path, "r") as zip_file:
    zip_file.extractall("dataset")

# Rename extracted file if necessary
for file in os.listdir("dataset"):
    if file.lower() == "online retail.xlsx":
        old_path = os.path.join("dataset", file)
        if old_path != excel_path:
            os.rename(old_path, excel_path)

print("Dataset extracted successfully!")
print("Dataset location:", excel_path)

# Remove ZIP file
os.remove(zip_path)

print("Ready to start EDA!")
