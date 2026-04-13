def merg_arr():
    n1=int(input("Enter size of 1st array "))
    arr1=[]
    for i in range(0,n1):
        a1=int(input())
        arr1.append(a1)
    
    n2=int(input("Enter size of 1st array "))
    arr2=[]
    for j in range(0,n2):
       a2=int(input())
       arr2.append(a2)
       arr1.append(a2)

    print("Merged array is")
    print(arr1)
def main():
    merg_arr()

if __name__ == "__main__":
    main()