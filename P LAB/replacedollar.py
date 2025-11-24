n=input(" enter a string")
firstchar=n[0]
modifiedstring=firstchar+n[1:].replace(firstchar,'$')
print("modified string",modifiedstring)
