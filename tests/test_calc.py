import numpy as np

import pytest
from calc.calc import StrictCalc
from calc.linear import LinearCalc
from usage.usage_ratio import NormalizedUsage
from usage.dynamics import UsageDynamics
from pool.pool import Pool
from pool_reader import get_pool_from_json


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
    @pytest.mark.skip("未実装のため実装後テストを有効化")
    def test_makematrix(self):
        pool = get_pool_from_json("123") 
        calc=LinearCalc()
        result = calc.calc(init_usage=pool.nash ,pool=pool, depth=3 )
        B=result.condition.jacobian
        expectedB=np.array(
            [
                [1.33333, 0.6666667,0],
                [0,11.333333,0.6666667],
                [0.6666667,0,1.33333333]
            ]
        )
        assert np.allclose(B,expectedB)

    @pytest.mark.skip("未実装のため実装後テストを有効化")
    def test_eigen(self):
        pool = get_pool_from_json("123") 
        calc=LinearCalc()
        result = calc.calc(init_usage=pool.nash ,pool=pool, depth=3 )
        eigen=result.condition.eigen_values
        ROOT3=1.7320508
        expected_eigen=[2,complex(1,1j/ROOT3),complex(1,-1j/ROOT3)]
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
