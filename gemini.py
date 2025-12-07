import google.generativeai as genai
import os

genai.configure(api_key='AIzaSyAJSQhwgqWPVIPsApnbhkA_ps_hVFkW6Es')

model = genai.GenerativeModel('gemini-pro')
response = model.generate_content('today top news in india ')

print(response.text)