import numpy as np
import pytest
from calc.calc import LinearCalc, StrictCalc
from usage.usage_ratio import Usage
from usage.dynamics import UsageDynamics
from pool.pool import Pool


class TestLinearCalc:
    def test_calc(self):
        win_prob = np.array([[0.5, 0.6, 0.3], [0.4, 0.5, 0.8], [0.7, 0.2, 0.5]])
        nash = [0.5, 0.333333333, 0.1666666666]
        pool = Pool(win_prob=win_prob, nash=nash)
        usage_list = np.array([0.5, 0.3, 0.2])
        init_usage = Usage(usage_list)
        calc = LinearCalc()
        dynamics = calc.calc(init_usage, pool, 1)
        assert isinstance(dynamics, UsageDynamics)
        # B is identity matrix, so usage remains the same
        expected_usage = [init_usage, init_usage]
        assert len(dynamics.usage) == 2
        assert np.allclose(dynamics.usage[0].usage_list, init_usage.usage_list)
        assert np.allclose(dynamics.usage[1].usage_list, init_usage.usage_list)
        assert dynamics.calc_type == calc
        assert dynamics.pool == pool


class TestStrictCalc:
    def test_calc(self):
        win_prob = np.array([[0.5, 0.6, 0.3], [0.4, 0.5, 0.8], [0.7, 0.2, 0.5]])
        nash = [0.5, 0.333333333, 0.1666666666]
        pool = Pool(win_prob=win_prob, nash=nash)
        usage_list = np.array([0.5, 0.3, 0.2])
        init_usage = Usage(usage_list)
        calc = StrictCalc()
        dynamics = calc.calc(init_usage, pool, 1)
        assert isinstance(dynamics, UsageDynamics)
        # Calculate expected second usage
        Au = np.dot(win_prob, usage_list)
        assert len(dynamics.usage) == 2
        assert np.allclose(dynamics.usage[0].usage_list, init_usage.usage_list)
        assert dynamics.calc_type == calc
        assert dynamics.pool == pool
