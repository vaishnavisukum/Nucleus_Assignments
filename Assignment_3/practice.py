
def main():
   a=1234
   num=0
   digit=len(str(a))
   num=10**(digit-1)
   val=a//num
   print(val)

if __name__ == "__main__":
    main()