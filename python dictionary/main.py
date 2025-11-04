myfriend={
    "john":13,
    "Felipe":12,
    "rose":10,
    "Jack":50
}

#print
print(myfriend)

#looping through
for bday in myfriend:
    print(bday)

#accesing items
print(myfriend["rose"])

#add new value
myfriend["Franklin"]=14
print(myfriend)

#change a value
myfriend["john"]=14
print (myfriend)

#delete a value
del myfriend["Jack"]
print(myfriend)