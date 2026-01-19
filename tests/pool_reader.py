"""テスト用utility: jsonからPoolを読み込む"""

from __future__ import annotations

import json
import numpy as np
from pathlib import Path
from pool.pool import Pool, calc_nash


class PoolJsonReader:
    """テスト用: jsonファイルからPoolを読み込む"""
    
    def get_pool(self, key: str) -> Pool:
        """
        data/{key}/winprob.jsonからPoolを読み込む
        (テスト時はnashを含めて読み込む)
        
        :param key: pool_idのキー (e.g. "123")
        :return: 読み込んだPool
        """
        # data/{key}/winprob.jsonを参照
        data_dir = Path(__file__).parent.parent / "data" / key
        with open(data_dir / "winprob.json") as f:
            data = json.load(f)
        
        # jsonからwin_probとnashを読み込み
        win_prob = np.array(data["win_prob"])
        nash = np.array(data["nash"])
        
        return Pool(win_prob=win_prob, nash=nash)


def get_pool_from_json(key: str) -> Pool:
    """テスト用ヘルパー関数: jsonからPoolを読み込む"""
    reader = PoolJsonReader()
    return reader.get_pool(key)



def get_linear_data_from_json(key: str) -> dict:
    """テスト用: jsonからlinear（ヤコビアンと固有値）を読み込む"""
    data_dir = Path(__file__).parent.parent / "data" / key
    with open(data_dir / "winprob.json") as f:
        data = json.load(f)
    return data.get("linear")