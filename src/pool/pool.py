from __future__ import annotations

from dataclasses import dataclass

import json
import numpy as np
from pathlib import Path
from nashpy import Game

@dataclass
class Pool:
    win_prob:np.ndarray  # 将来的にはWinProbabilityクラスにすることも検討。現状ndarrayのままで十分
    nash:np.ndarray|None = None
    label: list[str] | None = None  # オプショナル: グラフのラベルとして使用

    def __post_init__(self):
        if self.nash is None:
            self.nash = self.calc_nash()

    def calc_nash(self) -> np.ndarray|None:
        game = Game(self.win_prob)
        # support_enumerationはジェネレータを返すので、最初のナッシュ均衡を取得
        equilibria = list(game.support_enumeration())
        if equilibria:
            # 最初のプレイヤーの混合戦略を返す
            return equilibria[0][0]
        return None


class PoolJsonReader:
    """win_probのみをjsonから読み込む"""
    
    def get_pool(self, pool_id: str) -> Pool:
        """
        data/{pool_id}/winprob.jsonからwin_probを読み込んでPoolを作成
        ナッシュ均衡は計算で導出される

        :param pool_id: pool_idのキー (e.g. "123")
        :return: 読み込んだPool（nashは計算で導出）
        """
        data_dir = Path(__file__).parent.parent.parent / "data" / pool_id
        with open(data_dir / "winprob.json",encoding="utf-8") as f:
            data = json.load(f)

        win_prob = np.array(data["win_prob"])
        label_data = data.get("label")
        if label_data and isinstance(label_data, list) and len(label_data) == len(win_prob):
            pool_label = label_data
        else:
            pool_label = None

        return Pool(win_prob=win_prob,  label=pool_label)


def get_pool(pool_id: str) -> Pool:
    """本番用: win_probを読み込みナッシュ均衡を計算"""
    reader = PoolJsonReader()
    return reader.get_pool(pool_id)
