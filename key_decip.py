from aes import AESCipher
a=[]
f=open("key.txt","r")
a=f.readlines()
f.close()
b=[]
for i in a:
    i=i.strip("\n")
    b.append(i)
c=[]
d=AESCipher("F^(H*(F^%%D)(V&Y&^")
for i in b:
    c.append(d.decrypt(i))
    print(d.decrypt(i))
