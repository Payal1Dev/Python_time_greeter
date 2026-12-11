import datetime
now = datetime.datetime.now()
hour = now.hour
minute = now.minute
print("Current time",hour,":",minute)
name = "Payal"
if hour >=20  or hour <5: 
  print("Good Night",name)
elif 5 <= hour <12: 
  print("Good morning",name)
elif 12<= hour <17:
  print("Good afternoon",name)
else:
   print("Good Night",name)



