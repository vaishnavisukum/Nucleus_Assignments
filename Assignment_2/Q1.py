def Quiz():
  print("Lets beign the quiz")
  que={
  
    "What is the output of print(2 + 3 * 2)?": 
         ["10", "12", "8", "7"],

    "Which data type stores multiple values?": 
        ["int", "list", "float", "string"],
        
    "How many times will this loop run? for i in range(3)": 
        ["2", "3", "4", "Infinite"],
    
    "What will this print? x=5, if x>3": 
        ["Yes", "No", "Error", "Nothing"],
     
    "What keyword we use to define a function in Python?": 
      ["function", "def", "create", "func"],
    }
    
  answer=["8","list","3","Yes","def"]
  point=0
  for i in que:
    print(f" {i}")
    print(f" {que[i]}")
    ans=input("Ans : ")
    for k in range(0,5):
      if ans==answer[k]:
        point=point+1 
                  
  print(f"{point}/5")
def main():
  Quiz()
if __name__=="__main__":
  main()