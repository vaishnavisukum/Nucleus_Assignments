def alph(s):
    if len(s) == 1:
        yield s
        return

    for i in range(0,len(s)):
        fixed = s[i] # fix a letter
        remaining = s[:i] + s[i+1:] # print everything till s[:i] but not i (excluding i) and then from s[i+1:] to end 

        for p in alph(remaining): # recursion call the function multiple times so that if there are 3 letters it will run 3!=6 times used permutations
          yield fixed + remaining


def main():
    print("Enter number of alphabets:")
    n = int(input())

    letters = []
    for i in range(n):
        ch = input("Enter alphabet: ")
        letters.append(ch)


    word = "".join(letters)

    count = 0
    for p in alph(word):
        print(p)
        count += 1

    print("Total:", count)


if __name__ == "__main__":
    main()