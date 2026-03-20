def reverse(a:int):
    digit=len(str(a))
    list=[]
    for i in range(1,digit+1):
        val=a%10
        list.append(val)
        a=a//10
    return list
def main():
   a=int(input("Enter no. to reverse "))
   ans_value=reverse(a)
   print(ans_value) 

if __name__ == "__main__":
    main()