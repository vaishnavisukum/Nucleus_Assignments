def print_series():
    n = int(input("Enter value of n: "))
    lista=[]
    ans=[]
    for a in range(1,n+1):
        lista.append(a)
    for i in range(0,n+1):
       if i + i + 1 <= len(lista): 
        # starts from i goes till i elements stops if there are not enough elements 
        print(*lista[i:i+i+1:], sep="",end="") # sep="" removes space between list elements

def main():
    print_series()

if __name__ == "__main__":
    main()
