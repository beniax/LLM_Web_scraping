import os
from dotenv import load_dotenv
from web_scrapping.scrapper import fetch_website_contents
from openai import OpenAI



load_dotenv(override=True)
key = os.getenv('OPENAI_API_KEY')



if not key:
    print("No API key was found - please head over to the troubleshooting notebook in this folder to identify & fix!")
elif not key.startswith("sk-proj-"):
    print("An API key was found, but it doesn't start sk-proj-; please check you're using the right key - see troubleshooting notebook")
elif key.strip() != key:
    print("An API key was found, but it looks like it might have space or tab characters at the start or end - please remove them - see troubleshooting notebook")
else:
    print("API key found and looks good so far!")
    
    
system_prompt = """
You are a snarky assistant that analyzes the contents of a website,
and provides a short, snarky, humorous summary, ignoring text that might be navigation related.
Respond in markdown. Do not wrap the markdown in a code block - respond just with the markdown.
"""

user_prompt_prefix = """
Here are the contents of a website.
Provide a short summary of this website.
If it includes news or announcements, then summarize these too.

"""
  
def messages_for(website):
    return [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": user_prompt_prefix + website}
    ]

openai = OpenAI(api_key=key)


def summarize(url):
    website = fetch_website_contents(url)
    response = openai.chat.completions.create(
        model = "gpt-4o-mini",
        messages = messages_for(website)
    )
    return response.choices[0].message.content


if __name__ == "__main__":
    print("Hello, This is a webscrapping code to test")
    p = summarize(input("Enter the url."))
    print(p)
    with open("summary_site.txt",'w') as f:
        f.write(f"{p} \n")
    
    