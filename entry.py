import sys
import os
import ata

def main():
    ata.start()
    if("-bare" in sys.argv):
        print("You're speaking to the agent.")
        print("\tFormat messages as: MSG | [path/to/attachments]")
        print("\tExample: What is this? | picture.png")
        user_input = ""
        c: ata.chat = ata.chat()
        while(True):
            user_input = input()
            if(user_input[0] == '!'):
                splits = user_input.split(' ', 1)
                if(splits[0] == "!quit"):
                    break
                elif(splits[0] == "!spill"):
                    print(c.spill())
                elif(splits[0] == "!new"):
                    if(len(splits) > 1):
                        c = ata.chat(splits[1])
                        print(f"New chat started, system prompt: {splits[1]}")
                    else:
                        c = ata.chat()
                        print("New chat started.")
            else:
                splits = user_input.split('|')
                attachments = []
                if(len(splits) > 1):
                    for i in range(1, len(splits)):
                        with open(splits[i].lstrip(), "rb") as f:
                            attachments.append(f.read())
                print(f"Agent: {c.say(splits[0], attachments)}")

if __name__ == "__main__":
    main()
