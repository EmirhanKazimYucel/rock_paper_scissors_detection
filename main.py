from ultralytics import YOLO

model = YOLO("best.pt") 

result = model(source= "deney2.jpg", save=True)
 
result[0].show()