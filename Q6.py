def howmanyV_C():
  value=input("Enter any alphabet : ")
  value=value.lower() 
  vowel="aeiou"
  consonent="bcdfghjklmnpqrstvwxyz"
  V=0
  C=0
  for i in value:
   if (i in vowel):
    V=V+1
   elif(i in consonent):
    C=C+1
   else:
    print("ja abcd sik ke aa ")
    
  print(f"There are {V} vowels and {C} consonents in this letter")
def main():
 howmanyV_C()
if __name__=="__main__":
  main()