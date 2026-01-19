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
        
        # 固有値の順番が保証されてないので総当たり
        patterns = {
            "order123": np.allclose(eigen[0],expected_eigen[0]) and np.allclose(eigen[1],expected_eigen[1]) and np.allclose(eigen[2],expected_eigen[2]),
            "order132": np.allclose(eigen[0],expected_eigen[0]) and np.allclose(eigen[1],expected_eigen[2]) and np.allclose(eigen[2],expected_eigen[1]),
            "order213": np.allclose(eigen[0],expected_eigen[1]) and np.allclose(eigen[1],expected_eigen[0]) and np.allclose(eigen[2],expected_eigen[2]),
            "order231": np.allclose(eigen[0],expected_eigen[1]) and np.allclose(eigen[1],expected_eigen[2]) and np.allclose(eigen[2],expected_eigen[0]),
            "order312": np.allclose(eigen[0],expected_eigen[2]) and np.allclose(eigen[1],expected_eigen[0]) and np.allclose(eigen[2],expected_eigen[1]),
            "order321": np.allclose(eigen[0],expected_eigen[2]) and np.allclose(eigen[1],expected_eigen[1]) and np.allclose(eigen[2],expected_eigen[0]),
        }
        
        passed = [name for name, result in patterns.items() if result]
        assert passed, f"No matching eigen value order found.\nResults:\n" + "\n".join(f"  {name}: {result}" for name, result in patterns.items())

    def test_eigen2(self):
        pool = get_pool_from_json("123") 
        linear_data = get_linear_data_from_json("123")
        calc=LinearCalc()
        result = calc.calc(init_usage=pool.nash ,pool=pool, depth=3 )
        eigen=result.condition.eigen_values
        expected_eigen=[complex(ev["real"], ev["imag"]) for ev in linear_data["eigen_values"]]
        
        # 固有値の順番が保証されてないので総当たり
        patterns = {
            "order123": np.allclose(eigen[0],expected_eigen[0]) and np.allclose(eigen[1],expected_eigen[1]) and np.allclose(eigen[2],expected_eigen[2]),
            "order132": np.allclose(eigen[0],expected_eigen[0]) and np.allclose(eigen[1],expected_eigen[2]) and np.allclose(eigen[2],expected_eigen[1]),
            "order213": np.allclose(eigen[0],expected_eigen[1]) and np.allclose(eigen[1],expected_eigen[0]) and np.allclose(eigen[2],expected_eigen[2]),
            "order231": np.allclose(eigen[0],expected_eigen[1]) and np.allclose(eigen[1],expected_eigen[2]) and np.allclose(eigen[2],expected_eigen[0]),
            "order312": np.allclose(eigen[0],expected_eigen[2]) and np.allclose(eigen[1],expected_eigen[0]) and np.allclose(eigen[2],expected_eigen[1]),
            "order321": np.allclose(eigen[0],expected_eigen[2]) and np.allclose(eigen[1],expected_eigen[1]) and np.allclose(eigen[2],expected_eigen[0]),
        }
        
        passed = [name for name, result in patterns.items() if result]
        assert passed, f"No matching eigen value order found.\nResults:\n" + "\n".join(f"  {name}: {result}" for name, result in patterns.items())

class TestStrictCalc:
    def test_calc(self):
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
