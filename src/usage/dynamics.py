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
from pool.pool import JsonReader as PoolJsonReader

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


class JsonReader:
    def get_usage_dynamics(self, key: str) -> UsageDynamics:
        from calc.linear import LinearCalc
        currentdir = Path(__file__).parent
        with open(currentdir / "example.json") as f:
            data = json.load(f)[key]
        pool_key = data["pool"]
        pool = PoolJsonReader().get_pool(pool_key)
        usages = [Usage(np.array(u)) for u in data["usage"]]
        calc = LinearCalc()
        return UsageDynamics(usage=usages, calc_type=calc, pool=pool)


def get_usage(key):
    reader=JsonReader()
    return reader.get_usage_dynamics(key)[0]