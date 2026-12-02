# rg, DEV128

class Movie:
    def __init__(self, name="", year=0):
        self.name = name
        self.year = year

    def getStr(self):
        return f"{self.name} ({self.year})"
