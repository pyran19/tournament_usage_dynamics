from __future__ import annotations

from dataclasses import dataclass

import json
import numpy as np
from pathlib import Path

@dataclass
class Pool:
    win_prob:np.ndarray  # 将来的にはWinProbabilityクラスにすることも検討。現状ndarrayのままで十分
    #eigen_val:list[float]
    #eigen_vec:list[list[float]]
    nash:np.ndarray

# 利得行列
class WinProbability:
    def _init__(self, prob:np.ndarray):
        self.prob = prob

    ## 加減算などのベクトル操作をself.probの加減算として実装    
    def __add__(self, vec):
        self.prob += vec

class JsonReader():
    def get_pool(self,key) -> Pool:
        currentdir=Path(__file__).parent
        with open(currentdir/"example.json") as f:
            data=json.load(f)[key]
        return Pool(win_prob=np.array(data["win_prob"]), nash=np.array(data["nash"]))

def get_pool(key) -> Pool:
    reader=JsonReader()
    return reader.get_pool(key)