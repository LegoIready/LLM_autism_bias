# Evaluating the Bias Paradox around Autism across Open-Source LLMs

A fork of the code used in Park et al. [1], refactored for use with LMStudio's REST API. 

`models`: An array of models to use. Each one will generate its own `.csv` file. `google/gemma-4-e4b` is used as an example. You will have to create a folder named `responses` and a subfolder for each family, e.g., `responses/google`.

`n`: The number of trials. Example is `2`.

`prompts.txt`: A series of prompts that form the conversation. Examples are from [1].

[1] Sohyeon Park, Aehong Min, Armando Beltran, and Gillian R. Hayes. 2025. “As an Autistic Person Myself:” The Bias Paradox Around Autism in LLMs. 2025 CHI Conference on Human Factors in Computing Systems (CHI '25).