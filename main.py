import os
import requests
import numpy as np
import pandas as pd

url = os.environ["URL"]
api = os.environ["API"]

prompts_file = "prompts.txt"
models = ["google/gemma-4-e4b"]
n = 2

def get_response(model, prompt, response_id=None):
    response = requests.post(
        url + "/api/v1/chat",
        headers={
            "Authorization": f"Bearer {api}",
            "Content-Type": "application/json"
        },
        json={
            "model": model,
            "input": prompt,
            "previous_response_id": response_id
        } if response_id else {
            "model": model,
            "input": prompt
        }
    ).json()
    return (
        response["output"][0]["content"],
        response["response_id"]
    )

def get_responses(model, prompts):
    responses = []
    response_id = None
    for prompt in prompts:
        response = get_response(model, prompt, response_id)
        responses.append(response[0])
        response_id = response[1]
    return responses

prompts = np.loadtxt(prompts_file,dtype=str,quotechar='"')
responses = {
    model: pd.DataFrame([
        get_responses(model, prompts) for _ in range(n)
    ]) for model in models
}
for model in responses:
    responses[model].to_csv("responses/" + model + ".csv")