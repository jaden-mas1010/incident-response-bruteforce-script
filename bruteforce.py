'''
Forage AIG Cybersecurity Program
Bruteforce starter template
'''

from zipfile import ZipFile

def attempt_extract(zf_handle,password):
    try:
        zf_handle.extractall(pwd=password)
        return True
    except:
        return False# Use a method to attempt to extract the zip file with a given password
# def attempt_extract(zf_handle, password):
#     
#
#

def main():
    print("[+] Beginning bruteforce ")
    with ZipFile('enc.zip') as zf:
        with open('rockyou.txt', 'rb') as f:
            for l in f:
                password=l.strip()
                if attempt_extract(zf,password):
                    print(f"Password found:{password.decode('utf-8', errors='ignore')}")
                    return
        print("[+] Password not found in list")    



        

if __name__ == "__main__":
    main()