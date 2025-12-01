
import os
from dotenv import load_dotenv

load_dotenv()


prompt = "Translate the following ENglish sentence into French: 'The weather is nice today'"

client = OpenAI(api_key=os.getenv("api_key"))

completion = client.chat.completions.create(
    model="gpt-4o-mini",
    messages=[
    {"role": "developer", "content": "You are a helpful assistant."}, 
    {"role": "user", "content": prompt}
    ], tempreature = 0

)     # type: ignore
print(completion.choices[0].message.content)
