import os
from dotenv import load_dotenv

load_dotenv()


"""

#retrive the token by its name



token = os.getenv("GROQ_API_KEY")


if token:
    print("Token is loaded susccessfully",token[:3])


else:
    print("No Token is found, check the dotenv file")
"""

import groq



