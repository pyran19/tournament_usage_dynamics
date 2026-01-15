from abc import ABC, abstractmethod

class Visualizer(ABC):
    @abstractmethod
    def show(self):
        """
        副作用無し
        表の出力
        """

    @abstractmethod
    def save_png(id:str=""):
        """
        pngとしてグラフを保存
        メタデータとの紐づけのためにid受け取る
        """