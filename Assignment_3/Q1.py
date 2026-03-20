def factorial(a):
  val=1
  for i in range(1,a+1):
    val=i*val
  return val

def main():
  print("Enter a no. you want factorial of :")
  fact=int(input())
  ans_value=factorial(fact)
  print(f"Answer is {ans_value}")
if __name__=="__main__":
  main()