from __future__ import annotations

from abc import ABC,abstractmethod
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from usage.usage_ratio import Usage
    from usage.dynamics import UsageDynamics
    from pool.pool import Pool

class Calculator(ABC):
    @abstractmethod
    def calc_(self,init_usage:Usage,pool:Pool,depth:int)->UsageDynamics:
        pass


class LinearCalc(Calculator):
    def calc_(self,init_usage,pool,depth:int):
        from usage.dynamics import UsageDynamics
        dynamics=[init_usage] # ちゃんと計算式に差し替え
        return UsageDynamics(usage=dynamics, calc_type=self, pool=pool)


class StrictCalc(Calculator):
    def calc_(self,init_usage,pool,depth:int):
        """
        アダマール積を使った厳密な使用率推移
        """
        from usage.dynamics import UsageDynamics
        dynamics=[init_usage] # ちゃんと計算式に差し替え

        return UsageDynamics(usage=dynamics, calc_type=self, pool=pool)
