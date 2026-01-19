import numpy as np
import pytest
from usage.usage_ratio import Usage, NormalizedUsage
from usage.dynamics import UsageDynamics
from pool.pool import Pool
from calc.linear import LinearCalc
from test_usage_dynamics_reader import get_usage_dynamics_from_json


class TestUsage:
    def test_usage_creation_valid(self):
        usage_list = np.array([0.5, 0.3, 0.2])
        usage = Usage(usage_list)
        assert np.array_equal(usage.usage_list, usage_list)

    def test_usage_creation_invalid_sum(self):
        usage_list = np.array([0.5, 0.3, 0.3])  # sum > 1
        with pytest.raises(Exception, match="使用率は合計100%にする"):
            NormalizedUsage(usage_list)


class TestUsageDynamics:
    def test_usage_dynamics_creation(self):
        win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        nash = [0.5, 0.333333333, 0.1666666666]
        pool = Pool(win_prob=win_prob, nash=nash)
        usage_list = np.array([0.5, 0.3, 0.2])
        init_usage = Usage(usage_list)
        calc = LinearCalc()
        dynamics = UsageDynamics(usage=[init_usage], calc_type=calc, pool=pool)
        assert dynamics.tournament_n == 1
        assert dynamics.get_init_usage() == init_usage

    def test_get_inner_dynamics(self):
        win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        nash = [0.5, 0.333333333, 0.1666666666]
        pool = Pool(win_prob=win_prob, nash=nash)
        usage_list = np.array([0.5, 0.3, 0.2])
        init_usage = Usage(usage_list)
        calc = LinearCalc()
        usage_list2 = np.array([0.4, 0.4, 0.2])
        usage2 = Usage(usage_list2)
        dynamics = UsageDynamics(usage=[init_usage, usage2], calc_type=calc, pool=pool)
        inner = dynamics.get_inner_dynamics(slice(0, 1))
        assert inner.tournament_n == 1
        assert inner.usage == [init_usage]


class TestUsageDynamicsJsonReading:
    def test_get_usage_dynamics(self):
        """jsonからUsageDynamicsを読み込むテスト"""
        dynamics = get_usage_dynamics_from_json("123", "nash")
        expected_win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        expected_nash = np.array([0.5, 0.333333333, 0.1666666666])
        expected_usage = np.array([0.5, 0.333333333, 0.1666666666])
        assert np.array_equal(dynamics.pool.win_prob, expected_win_prob)
        assert np.array_equal(dynamics.pool.nash, expected_nash)
        assert len(dynamics.usage) == 4
        for usage in dynamics.usage:
            assert np.allclose(usage.usage_list, expected_usage)
        assert isinstance(dynamics.calc_type, LinearCalc)
