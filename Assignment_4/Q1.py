def large_element():
  size=int(input("Enter size of array "))
  max_num=0
  print("Enter element")
  ans=[]
  for i in range(0,size):
   ans1 =int(input())
   ans.append(ans1)
   for i in  ans:
     if i>max_num:
        max_num=i
     elif i==max_num:
        max_num=i
  print(f"max num is {max_num}")      
       
     
def main():
    large_element()
   
if __name__ == "__main__":
    main()