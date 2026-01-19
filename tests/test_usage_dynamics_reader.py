"""テスト用utility: jsonからUsageDynamicsを読み込む"""

from __future__ import annotations

import json
import numpy as np
from pathlib import Path
from usage.usage_ratio import Usage
from usage.dynamics import UsageDynamics
from pool_reader import PoolJsonReader


class UsageDynamicsJsonReader:
    """テスト用: jsonファイルからUsageDynamicsを読み込む"""
    
    def get_usage_dynamics(self, key: str) -> UsageDynamics:
        """
        example.jsonからキーに対応するUsageDynamicsを読み込む
        (テスト時は全てのusageを含めて読み込む)
        
        :param key: jsonファイル内のキー
        :return: 読み込んだUsageDynamics
        """
        from calc.linear import LinearCalc
        
        # data/フォルダを参照
        data_dir = Path(__file__).parent.parent / "data"
        with open(data_dir / "usage.json") as f:
            data = json.load(f)[key]
        
        # jsonからpool情報を取得
        pool_key = data["pool"]
        pool = PoolJsonReader().get_pool(pool_key)
        
        # usage情報を読み込み
        usages = [Usage(np.array(u)) for u in data["usage"]]
        
        # calcタイプを設定
        calc = LinearCalc()
        
        return UsageDynamics(usage=usages, calc_type=calc, pool=pool)


def get_usage_dynamics_from_json(key: str) -> UsageDynamics:
    """テスト用ヘルパー関数: jsonからUsageDynamicsを読み込む"""
    reader = UsageDynamicsJsonReader()
    return reader.get_usage_dynamics(key)


def get_usage_from_json(key: str):
    """テスト用ヘルパー関数: jsonから初期Usageを読み込む"""
    return get_usage_dynamics_from_json(key)[0]
