from pool.random_gen import get_random_pool
from usage.usage_rate import NormalizedUsage
from calc.linear import LinearCalc
from calc.calc import StrictCalc
from graph.abs_dynamics import AbsVisualizer


import numpy as np
## 利得行列をランダムに与えて固有値と固有ベクトルを列挙

def main():
    pool = get_random_pool()
    depth = 10

    calculator = LinearCalc()
    result = calculator.calc(init_usage=NormalizedUsage(pool.nash), pool=pool, depth=depth)

    print("=========")
    print(f"行列サイズ: {pool.win_prob.shape[0]}, サポートサイズ: {np.count_nonzero(pool.nash)}")
    print("勝率行列:")
    print(pool.win_prob)
    print("固有値:")
    print(result.condition.eigen_values)
    print("固有ベクトル:")
    print(result.condition.eigen_vectors)
    print("=========")

    visualizer = AbsVisualizer(result.usage_dynamics)
    visualizer.show()
    # visualizer.save_png(pool_id, usage_key)



if __name__ == "__main__":
    main()
