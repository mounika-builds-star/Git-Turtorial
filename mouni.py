class voter:
   def __init___(self,name,age,voterid,citizenship):
       self.name=name
       self.age=age
       self.voterid=voterid
       self.citizenship=citizenship
   def welcome(self):   
       print(f"welcome{self.name}your voterid{self.voterid}your age is{self.age}your citizenship{self.citizenship}") 
voter1=voter("mouni",177,20,"rpt")
voter1.welcome()         

             