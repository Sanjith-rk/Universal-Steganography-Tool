import os
def detect_file_type(file_path):
    with open(file_path,"rb") as f:
        header=f.read(8)
    if header.startswith(b'\x89PNG'):
        return "PNG Image"
    elif header.startswith(b'\xFF\xD8\xFF'):
        return "JPEG Image"
    else:
        return "Unknown"
def analyze_file(file_path):
    size=os.path.getsize(file_path)
    print("[+] File size:",size,"bytes")
if __name__=="__main__":
    path=input("Enter file path: ")
    if not os.path.exists(path):
        print("[-] File not found")
        exit()
    file_type=detect_file_type(path)
    print("[+] File type:",file_type)
    analyze_file(path)

