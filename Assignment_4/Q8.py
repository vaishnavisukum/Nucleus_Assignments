def rmov_dupe_elm():
    print("enter size of list ")
    n = int(input())

    list1 = []
    for i in range(0,n):
        a = int(input())
        list1.append(a)

    ans_list = []

    while list1: 
        min_num = list1[0]

     
        for j in list1:
            if j < min_num:
                min_num = j

        ans_list.append(min_num)  # add element to new list
        list1.remove(min_num)    # removes element from old list  
     
    clean_arr=[]
    for i in range(0,len(ans_list)):
      if i == 0 or ans_list[i] != ans_list[i-1]:
            clean_arr.append(ans_list[i])
    
    print(F"Array without duplicate elements {clean_arr}")
def main():
    rmov_dupe_elm()


if __name__ == "__main__":
    main()