import numpy as np
from PIL import Image
import csv

def main():
    # Open cats.csv to read and write information retrieved to analysis.csv
    with open("cats.csv","r") as file, open("analysis.csv","w") as outfile:
        # Read csv in dictionary format
        reader = csv.DictReader(file)
        # Write a dictionary-like csv to analysis.csv 
        writer = csv.DictWriter(outfile, fieldnames=["cats", "brightness"])
        # Write csv headers: cats, brightness
        writer.writeheader()
        for row in reader:
            brightness = calculate_brightness(f"{row["cats"]}.jpg")
            print(brightness)
            # Write row using data from cats column in cats.csv and brightness calculated
            writer.writerow({"cats": row["cats"], "brightness": brightness})

# Function to obtain image brightness
def calculate_brightness(image_path):
    with Image.open(image_path) as img:
        brightness = np.mean(np.array(img.convert("L"))) / 255
    return round(brightness,2)

main()