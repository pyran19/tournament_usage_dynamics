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
    
    def get_usage_dynamics(self, pool_id: str, usage_key: str) -> UsageDynamics:
        """
        data/{pool_id}/usage/{usage_key}.jsonからUsageDynamicsを読み込む
        (テスト時は全てのusageを含めて読み込む)
        
        :param pool_id: pool_idのキー (e.g. "123")
        :param usage_key: usage内のキー (e.g. "nash")
        :return: 読み込んだUsageDynamics
        """
        from calc.linear import LinearCalc
        
        # data/{pool_id}/フォルダを参照
        pool_dir = Path(__file__).parent.parent / "data" / pool_id
        pool = PoolJsonReader().get_pool(pool_id)
        
        # usage情報を読み込み
        usage_file = pool_dir / "usage" / f"{usage_key}.json"
        with open(usage_file) as f:
            data = json.load(f)
        
        usages = [Usage(np.array(u)) for u in data["usage"]]
        
        # calcタイプを設定
        calc = LinearCalc()
        
        return UsageDynamics(usage=usages, calc_type=calc, pool=pool)


def get_usage_dynamics_from_json(pool_id: str, usage_key: str) -> UsageDynamics:
    """テスト用ヘルパー関数: jsonからUsageDynamicsを読み込む"""
    reader = UsageDynamicsJsonReader()
    return reader.get_usage_dynamics(pool_id, usage_key)


def get_usage_from_json(pool_id: str, usage_key: str):
    """テスト用ヘルパー関数: jsonから初期Usageを読み込む"""
    return get_usage_dynamics_from_json(pool_id, usage_key)[0]
