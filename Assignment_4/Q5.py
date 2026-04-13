def search_elm(a):
  ans=[11,22,33,44,55,66,77,88,99,111]
  present=0
  for i in range(0,len(ans)):
      if a ==ans[i]:
        present=present+1 
  
  if present>0:
      print(f"Element {a} is present is array ")
  else:
      print(f"Element {a} is not present is array ")

def main():
   inp=int(input("enter element to search "))    
   search_elm(inp)
if __name__ == "__main__":
       main()