from groq import Groq


x = input("enter any word ------------------ :")
call_it = "find 10 rhyming word to subjected given word  "

client = Groq(api_key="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")

response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role" : "system","content" : call_it},
            {"role": "user", "content" :x}
        ]
    )


f=open("for4.txt","w")
f.write(response.choices[0].message.content)
f.close()
    
# print( response.choices[0].message.content )