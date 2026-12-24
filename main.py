import os
import requests
import pandas as pd

url = os.environ["URL"]
api = os.environ["API"]

prompts_file = "prompts.csv"
models = [
    "openai/gpt-oss-20b",
    "google/gemma-4-e4b",
    "qwen/qwen3.5-9b",
    "deepseek/deepseek-r1-0528-qwen3-8b"
]
n = 100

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
        "\n".join([output["content"] if output["type"] == "message" else "" for output in response["output"]]),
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

prompts = pd.read_csv(prompts_file, index_col=0)
for model in models:
    model_dir = "responses/" + model + "/"
    if not os.path.exists(model_dir):
        os.makedirs(model_dir)
    for i in range(prompts.shape[0]):
        name = prompts.index[i]
        prompt = prompts.iloc[i].to_list()
        prompt_path = model_dir + name + ".csv"
        m = pd.read_csv(prompt_path, index_col=False).shape[0] if os.path.exists(prompt_path) else 0
        r = n - m
        for _ in range(r):
            pd.DataFrame([get_responses(model, prompt)]).to_csv(prompt_path, mode="a", header=False if os.path.exists(prompt_path) else True, index=False)
