import pandas as pd

class ServerData:

    def __init__(self, file):
        self.__file = file
        self.__data = None

    def load_data(self):
        self.__data = pd.read_csv(self.__file)
        return self.__data

    def get_data(self):
        return self.__data