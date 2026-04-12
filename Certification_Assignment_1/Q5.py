def asc_list():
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

    print("Sorted list:", ans_list)


def main():
    asc_list()


if __name__ == "__main__":
    main()