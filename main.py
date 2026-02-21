import qrcode
import os

url = input("Enter the URL: ").strip()
file_name = input("Enter the name of the QR code file without .jpg: ").strip() #to give a name to the jpg file

folder_path = "qr code folder" #folder for the qr code jpgs

os.makedirs(folder_path , exist_ok = True) #to create a folder if there is no folder
file_path = os.path.join(folder_path , file_name + ".jpg" ) #for the path of the file

qr = qrcode.QRCode()  #for creating a qr code
qr.add_data(url)
img = qr.make_image() #image of the qe code
img.save(file_path)

print(f"QR code saved successfully as {file_name}.jpg")