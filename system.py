contador=0
carta=input("Qual carta saiu?").upper()
if carta=="2":
  contador+=1
elif carta=="3":
  contador+=1
elif carta=="4":
  contador+=1
elif carta=="5":
  contador+=1
elif carta=="6":
  contador+=1
elif carta=="7":
  contador+=0
elif carta=="8":
  contador+=0
elif carta=="9":
  contador+=0
elif carta=="10":
  contador-=1
elif carta=="J":
  contador-=1
elif carta=="Q":
  contador-=1
elif carta=="K":
  contador-=1
elif carta=="A":
  contador-=1
else:
  print("Carta inválida")
print(contador)
