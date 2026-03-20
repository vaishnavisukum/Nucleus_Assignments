def reverse(a:int):
    digit=len(str(a))
    list=[]
    val1=a
    for i in range(1,digit+1):
        val=val1%10
        list.append(val)
        val1=val1//10
    list1=list[-1::-1]
    for i in range(0,digit):
     if list[i]!=list1[i]:
        return "not"
    else:
       return "palindrome"

        
def main():
  a=int(input("Enter no. "))
  ans=reverse(a)
  print(ans)
if __name__ == "__main__":
    main()