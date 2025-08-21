import random
letters=['a','b','c','d','e','f','g','h','i','j','k','l','m',
         'n''o','p','q','r','s','t','u','v','w','x','y','z',
         'A','B','C','D','E','F','G','H','I','J','K','L','M',
         'N','O','P','Q','R','S','T','U','V','W','X','Y','Z']
numbers=['0','1','2','3','4','5','6','7','8','9']
symbols=['!','#','$','%','^','&','*','(',')','+']

print("Welcome to Password Generator!\n") #Print starting Welcome line

n_letters=int(input("How many letters you want in password:\n")) #Letters tobe have in password
n_symbols=int(input("How many symbols you want in password:\n")) #symbols tobe have in password
n_numbers=int(input("How many numbers you want in password:\n")) #numbers tobe have in password

password_list=[]
for i in range(1,n_letters+1): #Random letters
    char=random.choice(letters)
    password_list+=char
for i in range(1,n_symbols+1): #Random symbols
    char=random.choice(symbols)
    password_list+=char
for i in range(1,n_numbers+1): #Random numbers
    char=random.choice(numbers)
    password_list+=char
    
# print(password_list)
random.shuffle(password_list) #shuffling the generated password
# print(password_list)

password=""
for char in password_list: #List --> String
    password+=char
print(password) #Final O/P