# AI to APP
# APP to AI

import aic

def start(bare_mode: bool = False) -> bool:
    status = aic.start()
    if(status):
        print("Shit is running son.")
    else:
        print("Shit is FUCKED!")
    return status

class chat_instance:
    docs: list[str]
    question: str
    prompt: str

_documents = []
_question = ""
_prompt = ""

def new_chat(documents: list[str], question: str, prompt: str) -> str:
    _documents = documents
    _question = question
    _prompt = prompt
    response = aic.run_prompt(_documents, _question, _prompt)
    # _documents.append(response)
    return response

def chat_question(question: str) -> str:
    _question = question
    return aic.run_prompt(_documents, _question, _prompt)
