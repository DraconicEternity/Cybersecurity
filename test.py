# tell de letters die voor komen het gegevn woord
def telLetters(text):
    letter_count = {}
    for char in text:
        if char.isalpha():
            char_lower = char.lower()
            if char_lower in letter_count:
                letter_count[char_lower] += 1
            else:
                letter_count[char_lower] = 1
    return letter_count

# versleutel het bericht
def versleutel(text, shift):
    encrypted_text = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            encrypted_char = chr((ord(char) - ascii_offset + shift) % 26 + ascii_offset)
            encrypted_text += encrypted_char
        else:
            encrypted_text += char
    return encrypted_text

# maak de versleuteling ongedaan
def ontsleutel(text, shift):
    decrypted_text = ""
    for char in text:
        if char.isalpha():
            ascii_offset = 65 if char.isupper() else 97
            decrypted_char = chr((ord(char) - ascii_offset - shift) % 26 + ascii_offset)
            decrypted_text += decrypted_char
        else:
            decrypted_text += char
    return decrypted_text

# opdracht 1
print(versleutel("ABC", 3))
print(versleutel("xyz", 3))
print(versleutel("Hello, World!", 13))
print(ontsleutel("DEF", 3))
print(versleutel(versleutel("Nova", 13), 13))
# opdracht 2
print(ontsleutel("PBX WBM EXXL AXXYM WX XXKLMX VHWX ZXDKTTDM" , 19))
# opdracht 3
print(ontsleutel("jod no cdoox oox loodto fob nob xoob" , 10))
print(telLetters("Aap"))
print(telLetters("Een EEND!"))
print(telLetters("123 ?!"))
# opdracht 4
print(telLetters("PPY RZPOP DZQEHLCP OPGPWZAPC OPYVE LWETUO YL ZGPC OP GPTWTRSPTO GLY KTUY NZOP. STU HPPE OLE PPY LLYGLWWPC RPPY SLLDE SPPQE PY PWVP QZFE KLW GTYOPY. OLLCZX EPDE STU KTUY TYGZPC, MPHLLCE STU HLNSEHZZCOPY YZZTE WPPDMLLC PY GPCECZFHE STU YZZTE OP RPRPGPYD OTP PPY RPMCFTVPC TYGZPCE. HTP OPKP EPVDE VLY WPKPY SPPQE OP QCPBFPYETPLYLWJDP MPRCPAPY. SPE HLNSEHZZCO GZZC OP GZWRPYOP ZAOCLNSE TD PYTRXL."))
print(ontsleutel("PPY RZPOP DZQEHLCP OPGPWZAPC OPYVE LWETUO YL ZGPC OP GPTWTRSPTO GLY KTUY NZOP. STU HPPE OLE PPY LLYGLWWPC RPPY SLLDE SPPQE PY PWVP QZFE KLW GTYOPY. OLLCZX EPDE STU KTUY TYGZPC, MPHLLCE STU HLNSEHZZCOPY YZZTE WPPDMLLC PY GPCECZFHE STU YZZTE OP RPRPGPYD OTP PPY RPMCFTVPC TYGZPCE. HTP OPKP EPVDE VLY WPKPY SPPQE OP QCPBFPYETPLYLWJDP MPRCPAPY. SPE HLNSEHZZCO GZZC OP GZWRPYOP ZAOCLNSE TD PYTRXL." , 11))
# opdracht 5