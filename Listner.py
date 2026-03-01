import speech_recognition as sr

def Listner() -> str | Exception :
    reco = sr.Recognizer()
    

    with sr.Microphone() as mic :

      reco.pause_threshold = 0.8
      reco.phrase_threshold = 0.6
      print("")
      audio = reco.listen(mic)
    
    text = reco.recognize_google(audio , language="ar")
    if text : 
        return text 
    else:
        raise  Exception("Error !!!") 


numbers = ["""
                ____ 
               |    |
               |    |
               |____|
    
            """ ,
          """
                 /|
                / |
               /  |
                  |
                  |
          """ ,
           """
                ____
                    |
                ____|
               |
               |_____
       
          """  ,
           """
                ____
                    |    
                ____|
                    |
                ____|
  
           """ ,
          """
               |    |
               |____|
                    |
                    |
          """ ]


# print(Listner())