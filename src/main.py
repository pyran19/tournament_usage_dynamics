from pool.pool import get_pool
from calc.linear import LinearCalc
from calc.calc import StrictCalc
from usage.dynamics import get_usage
from graph.abs_dynamics import AbsVisualizer


## 利得と初期値に対して比較結果を出力

def main():
    pool_id = "janken"
    usage_key = "321"
    
    pool = get_pool(pool_id)
    init_usage = get_usage(pool_id, usage_key)

    depth = 10

    calculator = StrictCalc()
    result = calculator.calc(init_usage=init_usage, pool=pool, depth=depth)

    visualizer = AbsVisualizer(result.usage_dynamics)
    visualizer.show()
    visualizer.save_png(pool_id, usage_key)



if __name__ == "__main__":
    main()
