class voter:
   def __init___(self,name,age,voterid,citizenship):
       self.name=name
       self.age=age
       self.voterid=voterid
       self.citizenship=citizenship
   def welcome(self):   
       print(f"welcome{self.name},your voterid{self.voterid},your age is{self.age},your citizenship{self.citizenship}")

   def citizenship_check(self):
       if self.citizenship.lower() == "india":
           print(f"{self.name} is an indian citizen and is eligible to vote.")
       else:
           print(f"{self.name}is not indian citizen and not eligible to vote.")
class Validation(voter):
    def __init__(self,voter):
        self.voter=voter
    def validate_age(self):
        if self.voter.age>=18:
            print(f"{self.voter.name} is eligible to vote based on age.")
        elif self.voter.age<18:
            print(f"{self.voter.name} is not eligible to vote based on name") 
        else:
            print(f"{self.voter.age} is not eligible to vote")                       
    )
voter1=voter("mouni",177,20,"rpt")
voter1.welcome() 
voter1.citizenship_check()
voter_validation=validation(voter1)
voter_validation.validation_age()
print("This is third commit")
print("This is dummy")
          
             