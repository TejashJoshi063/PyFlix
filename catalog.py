import os
import sys
import subprocess

class Catalog:
    def __init__(self):
        self.movies = {}  # store as {name: filepath}

    def add_movie(self, name, path):
        self.movies[name] = path
        print(f"Movie '{name}' added!")

    def search_movie(self, name):
        if name in self.movies:
            print(f"Movie found: {name}")
            self.watch_movie(name)
        else:
            print(f"Movie '{name}' not found in catalog!")
    def watch_movie(self, name):
        path = self.movies.get(name)
        if path is None:
            print(f"Movie '{name}' not found in catalog!")
            return
        print(f"Now watching '{name}'... 🍿")
            # Use os.startfile on Windows, subprocess with appropriate opener on Mac/Linux
        if os.name == 'nt':
                os.startfile(path)
        elif os.name == 'posix':
                opener = self._get_opener_command()
                subprocess.call([opener, path])
        else:
                print("Unsupported OS: cannot open the movie file automatically.")
    
    def _get_opener_command(self):
            """
            Helper method to determine the correct opener command based on the platform.
            Returns 'open' for macOS, 'xdg-open' for Linux.
            """
            return "open" if sys.platform == "darwin" else "xdg-open"
if __name__ == "__main__":
    catalog = Catalog()
    catalog.add_movie("Avengers", "E:/Movies/Avengers.mp4")
    catalog.search_movie("Avengers")