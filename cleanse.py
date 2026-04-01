from typing import List
import csv
from PIL import Image
import os
from deepface import DeepFace
import json

#  PATH SETUP
input_dir = "./input"
output_dir = "./output"
threshold = 40




def cleanse():
    totalFiles =0
    removedFiles =0
    for i, filename in enumerate(os.listdir(input_dir)):
        path = input_dir + "/" + filename
        img = Image.open(path)
        width = img.width
        pixellist = []
        for x in range(width):
            pixels = img.load()
            pixellist.append(pixels[x, 20])
        
        needle = pixellist[4]
        count = pixellist.count(needle)
        percentage = count / width * 100
        
        totalFiles +=1
        if(percentage < threshold):
            os.rename(path, output_dir + "/" + filename)
        else:
            removedFiles +=1

    return [totalFiles, removedFiles]
def recognize():
    export_csv = []
    notdetected = 0
    for i, filename in enumerate(os.listdir(output_dir)):
        path = output_dir + "/" + filename
        try:
            objs: List[dict] = DeepFace.analyze(img_path=path, actions=['age', 'gender', 'race', 'emotion'])
            print(filename)
            if objs:
                for face in objs:
                    export_csv.append({
                        "age": face['age'],
                        "gender": face['dominant_gender'],
                        "race": face['dominant_race'],
                    })
        except:
            print(f"No face detected {path}")
            notdetected +=1

    if export_csv:
        with open("report.csv", 'w', newline='') as myfile:
            writer = csv.DictWriter(myfile, fieldnames=["age", "gender", "race"])
            writer.writeheader()
            writer.writerows(export_csv)
        print(f"Report successfully exported. exported {len(export_csv)} entries to report.csv. {notdetected} pictures not exported.")

input("Cleansing from input folder.")
cleansedData = cleanse()
print(f"From a total of {cleansedData[0]} files, {cleansedData[1]} have been removed")
input("Hit enter to continue to face recognition of remaining files")
recognize()