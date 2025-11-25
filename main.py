from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import os

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory="."), name="static")

@app.get("/")
def read_root():
    return FileResponse("dark.html")
class pal():
    def string(self,s):
        i=len(s)-1
        rev=""
        while i>=0:
            rev=rev+s[i]
            i=i-1
        return rev
    def intiger(self,n):
        temp=n
        rev=0
        while temp>0:
            digit=temp%10
            rev=rev*10+digit
            temp=temp//10
        return rev
    def check(self,input):
        if input.isdigit():
            num=int(input)
            return num==self.intiger(num)
        else:
  
            return input==self.string(input)
obj=pal()
@app.get("/palindrome")
def check_palindrome(input:str):
    if obj.check(input):
        return{"input":input,"result":"palindrome"}
    else:
        return{"input":input,"result":"not palindrome"}
    
    

    