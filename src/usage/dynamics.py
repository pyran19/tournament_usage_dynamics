from __future__ import annotations

from dataclasses import dataclass,replace
from typing import TYPE_CHECKING

import json
import numpy as np
from pathlib import Path

if TYPE_CHECKING:
    from usage.usage_ratio import Usage
    from calc.calc import Calculator
    from pool.pool import Pool

from usage.usage_ratio import Usage

@dataclass
class UsageDynamics:
    """
    calcで計算した推移を格納する。
    計算条件等のデータも格納
    """
    usage:list[Usage]
    calc_type: Calculator
    pool:Pool

    def __post_init__(self):
        self.tournament_n = len(self.usage)

    def get_init_usage(self):
        return self.usage[0]

    def get_inner_dynamics(self,s:slice) -> UsageDynamics:
        """
        配列のスライスと同様の受け取り方をして、対応する推移の一部を新しいUsageDymicsとして返す。
        
        :param self: Description
        """
        self.tournament_n=len(self.usage[s])
        return  replace(self, usage=self.usage[s])


class UsageJsonReader:
    """初期usageのみをjsonから読み込む"""
    
    def get_init_usage(self, pool_id: str, usage_key: str):
        """
        data/{pool_id}/usage/{usage_key}.jsonから初期usageを読み込む
        usageの第1配列のみを抽出（以降の推移は計算で導出）
        
        :param pool_id: pool_idのキー (e.g. "123")
        :param usage_key: usage内のキー (e.g. "nash")
        :return: 初期Usage
        """
        data_dir = Path(__file__).parent.parent.parent / "data" / pool_id / "usage"
        with open(data_dir / f"{usage_key}.json") as f:
            data = json.load(f)
        
        init_usage_array = data["usage"][0]
        return Usage(np.array(init_usage_array))


def get_init_usage(pool_id: str, usage_key: str):
    """本番用: 初期usageを読み込む"""
    reader = UsageJsonReader()
    return reader.get_init_usage(pool_id, usage_key)


def get_usage(pool_id: str, usage_key: str):
    """本番用: 初期usageを読み込む（別名ヘルパー関数）"""
    return get_init_usage(pool_id, usage_key)