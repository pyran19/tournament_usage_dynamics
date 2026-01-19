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
        example.jsonからキーに対応するPoolを読み込む
        (テスト時はnahsを含めて読み込む)
        
        :param key: jsonファイル内のキー
        :return: 読み込んだPool
        """
        # data/フォルダを参照
        data_dir = Path(__file__).parent.parent / "data"
        with open(data_dir / "pool.json") as f:
            data = json.load(f)[key]
        
        # jsonからwin_probとnashを読み込み
        win_prob = np.array(data["win_prob"])
        nash = np.array(data["nash"])
        
        return Pool(win_prob=win_prob, nash=nash)


def get_pool_from_json(key: str) -> Pool:
    """テスト用ヘルパー関数: jsonからPoolを読み込む"""
    reader = PoolJsonReader()
    return reader.get_pool(key)
