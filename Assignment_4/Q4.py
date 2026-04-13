def manyeven():
  size=int(input("Enter size of array "))
  print("Enter element")
  ans=[]
  for i in range(0,size):
   ans1 =int(input())
   ans.append(ans1)

  odd=0
  even=0
  for i in ans:
    if(i%2!=0):
      odd=odd+1
    else:
      even=even+1
  print(f"odd no. are {odd} and even are {even} ")

def main():
  manyeven()
if __name__=="__main__":
  main()