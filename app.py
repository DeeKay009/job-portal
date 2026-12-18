#import flask - pkg , Flask - class // port - 5000

# steps 
# PHASE 1- registration
#1. Create app
#2 Register routes
# 3. Start server
# 4.Wait for requests

# PHASE 2 - request handling

# 1. Receive http request
# 2. Find asociated fn
# 3. Exceute fn
# 4. Send Response
# 5. WAit for next request


from flask import Flask
# create the app object
app = Flask(__name__)

jobs = [{"id": 101 ,
         "title":"Software Developer",
          "company":"TD",
           "location":"Toronto" },

            {"id": 102 ,
         "title":"Data Analyst",
          "company":"RBC",
           "location":"WAterloo"},

           {"id": 103 ,
         "title":"QA Tester",
          "company":"Google",
           "location":"Kitchener" }

           
           ]




   

