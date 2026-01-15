from __future__ import annotations

from abc import ABC,abstractmethod
from typing import TYPE_CHECKING
from copy import copy

import numpy as np

if TYPE_CHECKING:
    from usage.usage_ratio import Usage
    from usage.dynamics import UsageDynamics
    from pool.pool import Pool

class Calculator(ABC):
    @abstractmethod
    def calc(self,init_usage:Usage,pool:Pool,depth:int)->UsageDynamics:
        pass


class LinearCalc(Calculator):
    def calc(self,init_usage,pool,depth):
        from usage.dynamics import UsageDynamics
        dynamics=[init_usage] # ちゃんと計算式に差し替え
        # 適切にBを定めてからBの連続作用として推移を計算。
        # 一旦単位行列で仮置きして推移の計算ロジックを確認
        B=np.array([
            [1,0,0],
            [0,1,0],
            [0,0,1],
        ])

        for i in range(depth):
            dynamics.append(B.dot(init_usage))
        return UsageDynamics(usage=dynamics, calc_type=self, pool=pool)


class StrictCalc(Calculator):
    def calc(self,init_usage,pool,depth:int):
        """
        アダマール積を使った厳密な使用率推移

        u_i' = u_i sum_j A_ij u_j
        """
        from usage.dynamics import UsageDynamics
        dynamics=[init_usage] # ちゃんと計算式に差し替え

        n=len(init_usage)
        new_usage=copy(init_usage)
        old_usage=copy(init_usage)
        for d in depth:
            Au=np.dot(pool.win_prob,old_usage)
            for i in range(n):
                new_usage[i]=old_usage[i]*Au[i]
            dynamics.append(new_usage)

        return UsageDynamics(usage=dynamics, calc_type=self, pool=pool)
