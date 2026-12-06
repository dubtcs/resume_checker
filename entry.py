import sys
import os
import ata

def main():
    ata.start(True)    
    # This is just for testing
    # Command line is not acceptable for final submission    
    if("-bare" in sys.argv):
        print("Input quit to bail")
        user_input = "help"
        documents = []
        question = ""
        prompt = ""
        while(user_input != "quit"):
            if(user_input == "run"):
                response = ata.new_chat(documents, question, prompt)
                print(response)

            elif(user_input == "documents"):
                documents = []
                print("Enter a string to add to document list. Empty string will end document compilation.")
                while(True):
                    user_input = input()
                    if(user_input == ""):
                        break
                    documents.append(user_input)

            elif(user_input == "append"):
                print("Enter a string to add to document list. Empty string will end document compilation.")
                breaker = False
                while(True):
                    user_input = input()
                    if(user_input == ""):
                        break
                    documents.append(user_input)

            elif(user_input == "prompt"):
                print("Enter a string to be the new AI prompt.")
                prompt = input()
                user_input = ""

            elif(user_input == "question"):
                print("Enter a string to be the new user question.")
                question = input()
                user_input = ""

            elif(user_input == "help"):
                print("""
Commands:
append      : Append new entries to documents list
documents   : Enter new documents list
help        : Show help list
prompt      : Enter a new prompt. This controls how the AI responds and formats its responses.
question    : Enter a new user question
quit        : Quit the program
run         : Run current prompt setup
""")

            
            print("Enter a command:")
            user_input = input()


if __name__ == "__main__":
    main()
    