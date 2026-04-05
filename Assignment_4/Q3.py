def reverse_arr(): 
  size=int(input("Enter size of array "))
  print("Enter element")
  ans=[]
  for i in range(0,size):
   ans1 =int(input())
   ans.append(ans1)
  
  print(ans[-1::-1])
def main():
    reverse_arr()

if __name__ == "__main__":
    main()