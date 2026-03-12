import os

def find_index(start_dir):

    for root, dirs, files in os.walk(start_dir):

        for file in files:

            if file.lower() == "index.html":

                return root

    return None
