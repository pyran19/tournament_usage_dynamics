import numpy as np

import pytest
from calc.calc import StrictCalc
from calc.linear import LinearCalc
from usage.usage_ratio import NormalizedUsage
from usage.dynamics import UsageDynamics
from pool.pool import Pool
from pool_reader import get_pool_from_json, get_linear_data_from_json


class TestLinearCalc:
    def test_calc(self):
        # win_prob = np.array([[0.5, 0.6, 0.3], [0.4, 0.5, 0.8], [0.7, 0.2, 0.5]])
        # nash = [0.5, 0.333333333, 0.1666666666]
        # pool = Pool(win_prob=win_prob, nash=nash)
        pool = get_pool_from_json("123")
        usage = NormalizedUsage(pool.nash)
        calc = LinearCalc()
        result = calc.calc(init_usage=usage, pool=pool, depth=1)
        dynamics=result.usage_dynamics
        assert isinstance(dynamics, UsageDynamics)
        # B is identity matrix, so usage remains the same
        assert len(dynamics.usage) == 2
        assert np.allclose(dynamics.usage[0].usage_list, usage.usage_list)
        assert np.allclose(dynamics.usage[1].usage_list, usage.usage_list)
        assert dynamics.calc_type == calc
        assert dynamics.pool == pool
    def test_makematrix(self):
        pool = get_pool_from_json("janken") 
        linear_data = get_linear_data_from_json("janken")
        calc=LinearCalc()
        result = calc.calc(init_usage=pool.nash ,pool=pool, depth=3 )
        B=result.condition.jacobian
        expectedB=np.array(linear_data["jacobian"])
        assert np.allclose(B,expectedB)

    def test_eigen(self):
        pool = get_pool_from_json("janken") 
        linear_data = get_linear_data_from_json("janken")
        calc=LinearCalc()
        result = calc.calc(init_usage=pool.nash ,pool=pool, depth=3 )
        eigen=result.condition.eigen_values
        expected_eigen=[complex(ev["real"], ev["imag"]) for ev in linear_data["eigen_values"]]
        assert np.allclose(eigen,expected_eigen)


class TestStrictCalc:
    def test_calc(self):
        # win_prob = np.array([[0.5, 0.6, 0.3], [0.4, 0.5, 0.8], [0.7, 0.2, 0.5]])
        # nash = [0.5, 0.333333333, 0.1666666666]
        # pool = Pool(win_prob=win_prob, nash=nash)
        pool = get_pool_from_json("123")
        init_usage = NormalizedUsage(pool.nash)
        calc = StrictCalc()
        result = calc.calc(init_usage, pool, 1)
        dynamics=result.usage_dynamics
        assert isinstance(dynamics, UsageDynamics)
        assert len(dynamics.usage) == 2
        assert np.allclose(dynamics.usage[0].usage_list, init_usage.usage_list)
        assert np.allclose(dynamics.usage[1].usage_list, init_usage.usage_list)
        assert dynamics.calc_type == calc
        assert dynamics.pool == pool
