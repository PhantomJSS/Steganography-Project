# Import library for handling command-line arguments
import argparse

# Import steganography classes for different file types
from stegclasses.metaprogram import PDFMetaData
from stegclasses.image import ImageSteg
from stegclasses.audio import AudioSteg

# Function to handle encryption based on file type
def encrypt(type, input, name, msg, output, parser):
    # If the file type is PDF, use metadata steganography
    if type == "pdf":
        # Ensure metadata key name is provided
        if name:
            PDFMetaData.encrypt(pdf=input, meta=name, message=msg, opdf=output)
        else:
            parser.error('PDF metadata name required to run')
    
    # If the file type is an image, use image steganography
    elif type == "image":
        ImageSteg.encrypt(input=input, msg=msg, out=output)
    
    # If the file type is audio, use audio steganography
    elif type == "audio":
        AudioSteg.encrypt(input=input, msg=msg, output=output)
    
    # Handle invalid file types
    else:
        parser.error('Only acceptable formats are file, image, and audio')

# Function to handle decryption based on file type
def decrypt(type, input, parser):
    # Decrypt hidden data from a PDF file
    if type == "pdf":
        PDFMetaData.decrypt(pdf=input)
    
    # Decrypt hidden data from an image file
    elif type == "image":
        ImageSteg.decrypt(input=input)
    
    # Decrypt hidden data from an audio file
    elif type == "audio":
        AudioSteg.decrypt(input=input)
    
    # Handle invalid file types
    else:
        parser.error('Only acceptable formats are file, image, and audio')

# Main function to parse arguments and control program flow
def main():
    # Create argument parser with description
    parser = argparse.ArgumentParser(description='Performs steganography on a file (PDF), image, and audio file of choosing')

    # Flag for decryption
    parser.add_argument('-d', action='store_true', help='Decrypt a File')
    
    # Flag for encryption
    parser.add_argument('-e', action='store_true', help='Encrypt a File')
    
    # File type (pdf, image, audio)
    parser.add_argument('-t', required=True, type=str, help='Type of File To Perform Steganography On')
    
    # Input file path
    parser.add_argument('-f', required=True, type=str, help='Required to Run (File Path)')
    
    # Output file path (for encryption)
    parser.add_argument('-o', required=False, type=str, help='Specifies the Output File Path')
    
    # Message to hide (for encryption)
    parser.add_argument('-m', required=False, type=str, help='Hidden Message for Steganography')
    
    # Metadata key name for PDF (must start with /)
    parser.add_argument('-mn', required=False, type=str, help='Metadate Key Name, Must Start with /')

    # Parse command-line arguments
    args = parser.parse_args()

    # Ensure either encrypt or decrypt flag is set
    if not (args.d or args.e):
        parser.error('Either the Decrypt or Encrypt flag must be triggered for the decrypt function to work')

    # Ensure input file is provided
    if not args.f:
        parser.error('The File Path flag must be triggered for the Encrypt/Decrypt function to work')

    # If decrypt flag is set, call decrypt function
    if args.d:
        decrypt(type=args.t, input=args.f, parser=parser)

    # If encrypt flag is set and required arguments are provided, call encrypt
    elif args.e and args.o and args.m:
        encrypt(type=args.t, input=args.f, name=args.mn, msg=args.m, output=args.o, parser=parser)

    # Handle missing required encryption arguments
    else:
        parser.error("Encryption requires the -e, -m, and -o flags to operate")

# Run main function when script is executed directly
if __name__ == "__main__":
    main()