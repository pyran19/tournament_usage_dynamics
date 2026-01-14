import numpy as np
import pytest
from calc.calc import LinearCalc, StrictCalc
from usage.usage_ratio import Usage
from usage.dynamics import UsageDynamics
from pool.pool import Pool


class TestLinearCalc:
    def test_calc_(self):
        win_prob = np.array([[50, 60, 30], [40, 50, 80], [70, 20, 50]])
        nash = [0.5, 0.333333333, 0.1666666666]
        pool = Pool(win_prob=win_prob, nash=nash)
        usage_list = np.array([0.5, 0.3, 0.2])
        init_usage = Usage(usage_list)
        calc = LinearCalc()
        dynamics = calc.calc_(init_usage, pool, 1)
        assert isinstance(dynamics, UsageDynamics)
        assert dynamics.usage == [init_usage]  # 未実装なので初期値のみ
        assert dynamics.calc_type == calc
        assert dynamics.pool == pool


class TestStrictCalc:
    def test_calc_(self):
        win_prob = np.array([[50, 60, 30], [40, 50, 80], [70, 20, 50]])
        nash = [0.5, 0.333333333, 0.1666666666]
        pool = Pool(win_prob=win_prob, nash=nash)
        usage_list = np.array([0.5, 0.3, 0.2])
        init_usage = Usage(usage_list)
        calc = StrictCalc()
        dynamics = calc.calc_(init_usage, pool, 1)
        assert isinstance(dynamics, UsageDynamics)
        assert dynamics.usage == [init_usage]  # 未実装なので初期値のみ
        assert dynamics.calc_type == calc
        assert dynamics.pool == pool
