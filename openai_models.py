import openai

openai.api_key = ""

models = openai.Model.list()
for m in models["data"]:
    print(m["id"])
