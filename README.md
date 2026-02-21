# QR Code Generator

A simple Python script that generates QR codes from URLs and saves them as image files.

## Description

This program allows you to quickly create QR codes for any URL. The generated QR codes are saved as JPG images in an organized folder structure, making it easy to manage multiple QR codes.

## Features

- Generate QR codes from any URL
- Custom file naming for easy organization
- Automatic folder creation for storing QR codes
- Simple command-line interface

## Requirements

- Python 3.x
- qrcode library

## Installation

1. Make sure you have Python installed on your system

2. Install the required library:
```bash
pip install qrcode[pil]
```

## Usage

1. Run the script:
```bash
python main.py
```

2. When prompted, enter the URL you want to convert to a QR code

3. Enter a name for your QR code file (without the .jpg extension)

4. The QR code will be saved in the `qr code folder` directory

## Example

```
Enter the URL: https://www.example.com
Enter the name of the QR code file without .jpg: example_qr

QR code saved successfully as example_qr.jpg
```

The generated QR code will be located at: `qr code folder/example_qr.jpg`

## Output

- All QR codes are saved as JPG images
- Files are stored in a folder named "qr code folder" (created automatically if it doesn't exist)
- Each QR code is named according to your input

## Notes

- The program will create the output folder automatically if it doesn't exist
- The URL should be entered with the full protocol (e.g., https://www.example.com)

Free to use and modify as needed.