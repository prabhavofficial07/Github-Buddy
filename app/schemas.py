from pydantic import BaseModel,Field,field_validator

# https://github.com/sunpy/sunpy
class UrlValidator(BaseModel):
    url:str =Field(...,min_length=10)

    @field_validator('url')
    @classmethod
    def check_url(cls,value):
        # If people paste links without the http method 
        if not value.startswith("https://"):
            value = "https://" + value

        # checkimg the initial part of the link
        if not value.startswith("https://github.com/"):
            raise ValueError("Link Must be Of The Type https://github.com/xyz/repo or github.com/xyz/repo ")
        # check later part of the link 
        more_checks = value[19:]

        # checking if the 2 blocs bw along the slash and  characters in owner and repo present or not 
        check_char = more_checks.strip('/').split('/')
        if len(check_char) != 2 :
            raise ValueError("Invalid Form/Missing Owner Or repo In The Url")
        # checking alphanumericity and ome speical chars for the names 
        def CheckSpecial(char:str):
            for i in char:
                if i.isalnum() or i in '-._':
                    continue
                else :
                    raise ValueError("Invalid Link Input") 
            return True

        CheckSpecial(check_char[0])    
        CheckSpecial(check_char[1])

        # checking the slash  
 
        return value
    

        

