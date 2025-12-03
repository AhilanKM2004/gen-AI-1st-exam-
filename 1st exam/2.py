from groq import Groq

x=input("enter your fav place----------------:")
y=input("enter you current location----------------:")
call_it = " user will give you their favourite place location as x value and their current location as y value . all you have to do is make a trip plan by listing the cash requirement , best route ,safe or not and finally say life is short so - go catch your dream at any cost"

client = Groq(api_key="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")

response = client.chat.completions.create (
    model="llama-3.3-70b-versatile",
    messages=[
            {"role" : "system","content" : call_it},
            {"role": "system", "content" :  f"""{x},{y}"""} ]

)

print( response.choices[0].message.content )