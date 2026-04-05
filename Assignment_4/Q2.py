def smallest_element():
  size=int(input("Enter size of array "))
  
  print("Enter element")
  ans=[]

  for i in range(0,size):
   ans1 =int(input())
   ans.append(ans1)
   min_num=ans[0]
   for i in  ans:
     
     if i<min_num:
        min_num=i
     
  print(f"min num is {min_num}")      
       
     
def main():
    smallest_element()
   
if __name__ == "__main__":
    main()