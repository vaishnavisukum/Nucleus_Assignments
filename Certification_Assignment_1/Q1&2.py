def Namaskar():
  list=["N","a","m","a","s","k","a","r"]
  for i,k in enumerate(list):
        yield k*(i+1)
        
def main():
   print("Namaskar")
   for itm in Namaskar():
     print(itm,end="")
  
if __name__ == "__main__":
    main()