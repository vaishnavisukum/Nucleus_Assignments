def Quiz():
  print("Lets beign the quiz")
  print("what is the first program you should begin your code journey with? ")
  print("a)hello world \n b)Jay Ganesh \n c)hello python")
  ans=input()
  ans.lower()
  if ans=="b":
    print("Answer is correct")
  else :
    print("Answer is wrong")
  print("next qyestion ")
  print("Python is based on / run on ? ")
  print("a)C \n b)C++ c)Console ")
  ans=input()
  ans.lower()
  if ans=="c":
    print("Answer is correct")
  else :
    print("Answer is wrong")

def main():
  Quiz()
if __name__=="__main__":
  main()