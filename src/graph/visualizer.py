from abc import ABC, abstractmethod

class Visualizer(ABC):
    @abstractmethod
    def show(self):
        """
        副作用無し
        表の出力
        """

    @abstractmethod
    def save_png(self, id: str = "", usage_key: str = ""):
        """
        pngとしてグラフを保存
        メタデータとの紐づけのためにidとusage_keyを受け取る
        """
