import sys
import os
import ata

def main():
    ata.start()
    if("-bare" in sys.argv):
        print("You're speaking to the agent.")
        print("Format messages as: MSG | [path/to/attachments]")
        print("Example: What is this? | picture.png")
        user_input = ""
        c: ata.chat = ata.chat()
        while(user_input != "quit"):
            user_input = input()
            if(user_input != "quit"):
                splits = user_input.split('|')
                attachments = []
                if(len(splits) > 1):
                    for i in range(1, len(splits)):
                        with open(splits[i].lstrip(), "rb") as f:
                            attachments.append(f.read())
                print(f"Agent: {c.say(splits[0], attachments)}")

if __name__ == "__main__":
    main()
