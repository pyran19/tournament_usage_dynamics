from __future__ import annotations

from dataclasses import dataclass

import json
import numpy as np
from pathlib import Path
from nashpy import Game

@dataclass
class Pool:
    win_prob:np.ndarray  # 将来的にはWinProbabilityクラスにすることも検討。現状ndarrayのままで十分
    nash:np.ndarray

# あとで適当なクラスのメソッドとしてコピペ
def calc_nash(pool):
    game=Game(A=pool.win_prob)
    eps=game.support_enumeration
    return eps[0]



# TODO:ファイルからのnash読み込みは本来テスト用の機能
# テスト用のファイルに移動して本体ではwin_probのみ読み込み→計算によるnash導出とする
class JsonReader():
    def get_pool(self, key) -> Pool:
        currentdir=Path(__file__).parent
        with open(currentdir/"example.json") as f:
            data=json.load(f)[key]
        return Pool(win_prob=np.array(data["win_prob"]), nash=np.array(data["nash"]))

def get_pool(key) -> Pool:
    reader=JsonReader()
    return reader.get_pool(key)