from __future__ import annotations

from abc import ABC,abstractmethod
from typing import TYPE_CHECKING
from copy import copy
from dataclasses import dataclass

import numpy as np

if TYPE_CHECKING:
    from usage.usage_ratio import Usage
    from usage.dynamics import UsageDynamics
    from pool.pool import Pool

@dataclass
class CalcResult:
    """全ての近似手法の基底結果クラス"""
    usage_dynamics: UsageDynamics
    condition:  Condition

@dataclass
class Condition:
    """
    計算条件
    usageが推移しても変動しないもの
    """
    pass

class Calculator(ABC):
    @abstractmethod
    def calc(self,init_usage:Usage,pool:Pool,depth:int)->CalcResult:
        pass


@dataclass
class StrictCalcResult(CalcResult):
    """厳密法の結果"""
    pass


class StrictCalc(Calculator):
    def calc(self,init_usage,pool,depth:int)->StrictCalcResult:
        """
        アダマール積を使った厳密な使用率推移

        u_i' = 2*u_i sum_j A_ij u_j
        """
        from usage.dynamics import UsageDynamics
        from usage.usage_ratio import Usage
        dynamics=[init_usage] # ちゃんと計算式に差し替え

        n=len(init_usage.usage_list)
        new_usage=copy(init_usage.usage_list)
        old_usage=copy(init_usage.usage_list)
        for _ in range(depth):
            Au=np.dot(pool.win_prob,old_usage)
            for i in range(n):
                new_usage[i]=2*old_usage[i]*Au[i]
            dynamics.append(Usage(new_usage))
            old_usage = copy(new_usage)
            new_usage = copy(new_usage)

        usage_dynamics = UsageDynamics(usage=dynamics, calc_type=self, pool=pool)
        return StrictCalcResult(usage_dynamics=usage_dynamics, condition=Condition())
