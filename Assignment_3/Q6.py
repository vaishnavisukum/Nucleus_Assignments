def fseq(a):
   value=0
   list=[]
   for i in range(0,a):
      if i==0:
       list.append(i)
      elif i==1:
        list.append(i)
      else:
       value=list[i-2]+list[i-1]
       list.append(value)
 
   return list

def main():
  a=int(input("Enter no. "))
   
  ans=fseq(a)
  print(ans)
    

if __name__ == "__main__":
    main()