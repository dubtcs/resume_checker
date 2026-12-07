import sys
import os
import aicv

def main():
    aicv.start()
    with open("chi.jpg", "rb") as f:
        print(aicv.run_prompt("Describe this image", f.read()))

if __name__ == "__main__":
    main()
