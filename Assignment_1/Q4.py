def howmanyevenodd():
  i=0
  while i<=10:
    i=i+1
  list=[]
  init=True
  print("Enter no.")
  print("For stopping enter stop")
  while init:
   k=(input())
   if k!="stop":
    list.append(int(k))
   else:
     init=False
  print(f"list is {list}")

  odd=0
  even=0
  for i in list:
    if(i%2!=0):
      odd=odd+1
    else:
      even=even+1
  print(f"odd no. are {odd} and even are {even} ")

def main():
  howmanyevenodd()
if __name__=="__main__":
  main()