from Listner import *
from rich import print


if __name__ == "__main__":
   counter = 0
       
   while True:
     try :
         speech = Listner()
         if "سمع الله لمن حمده" in speech :
              counter += 1
              if counter == 4 :
                 exit()
  
     except Exception :
        ...
        
     finally :
         print(f"[blue] {numbers[counter]} [/blue]" )   
