# Additive Cipher

def encrypt(k, text):
    enc_string = ""
    for i in text:
        if i.isalpha():
            # uppercase letters
            if i.isupper():
                enc_val = (ord(i) - ord('A') + k) % 26 + ord('A')
            # lowercase letters
            else:
                enc_val = (ord(i) - ord('a') + k) % 26 + ord('a')
            enc_string += chr(enc_val)
        else:
            # keep spaces and punctuation as is
            enc_string += i
    return enc_string


def decrypt(k, text):
    enc_string = ""
    for i in text:
        if i.isalpha():
            # uppercase letters
            if i.isupper():
                enc_val = (ord(i) - ord('A') - k) % 26 + ord('A')
            # lowercase letters
            else:
                enc_val = (ord(i) - ord('a') - k) % 26 + ord('a')
            enc_string += chr(enc_val)
        else:
            enc_string += i
    return enc_string

text = "Nighdfdf"
k = 13
enc_text = encrypt(k, text)
print(enc_text)
dec_text = decrypt(k,enc_text)
print(dec_text)



# Multiplicative Cipher
def find_mulinv(a):
 for i in range(1,26):
  if (a*i)%26==1:
   return i
  


def encrypt(text,k):
  inv_key = find_mulinv(k)
  if not inv_key:
   return "Inverse Key doesnt exist cannot perform encryption!!"
  else:
   enc_string =""
   for i in text:
    if i.isalpha():
     val = ord(i)
     if i.isupper():
      enc_val = (val*k - ord("A"))%26+ord("A")
     else:
      enc_val = (val*k - ord("a"))%26+ord("a")
     enc_string+=chr(enc_val)
    else:
     enc_string+=" "
   return enc_string


def decrypt(text,k):
 inv_key = find_mulinv(k)
 dec_text = ""
 if inv_key:
  for i in text:
   if i.isalpha():
    val = ord(i)
    if i.isupper():
     dec_val = (val*inv_key-ord("A"))%26+ord("A")
    else:
     dec_val = (val*inv_key-ord("a"))%26+ord("a")
    dec_text+=chr(dec_val)
   else:
    dec_text+=" "
 return dec_text

enc_string = (encrypt("dfgdfg",7))
dec_string = (decrypt(enc_string,7))
print(enc_string)
print(dec_string)



# Affine Cipher
def find_mulinv(a):
 for i in range(1,26):
  if (a*i)%26==1:
   return i
  


def encrypt(text,k1,k2):
  inv_key = find_mulinv(k1)
  if not inv_key:
   return "Inverse Key doesnt exist cannot perform encryption!!"
  else:
   enc_string =""
   for i in text:
    if i.isalpha():
     val = ord(i)
     if i.isupper():
      enc_val = (((val)- ord("A")*k1)+k2 )%26+ord("A")
     else:
      enc_val = ((((val)- ord("a"))*k1)+k2 )%26+ord("a")
     enc_string+=chr(enc_val)
    else:
     enc_string+=" "
   return enc_string


def decrypt(text,k1,k2):
 inv_key = find_mulinv(k1)
 dec_text = ""
 if inv_key:
  for i in text:
   if i.isalpha():
    val = ord(i)
    if i.isupper():
     dec_val = ((((val)- ord("A")-k2)*inv_key) )%26+ord("A")
    else:
     dec_val = ((((val)- ord("a")-k2)*inv_key) )%26+ord("a")
    dec_text+=chr(dec_val)
   else:
    dec_text+=" "
 return dec_text

enc_string = (encrypt("sdfsdf",7,3))
dec_string = (decrypt(enc_string,7,3))
print(enc_string)
print(dec_string)



