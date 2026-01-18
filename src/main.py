from pool.pool import get_pool
from calc.linear import LinearCalc
from usage.dynamics import get_usage
from graph.abs_dynamics import AbsVisualizer


## 利得と初期値に対して比較結果を出力

def main():
    pool=get_pool("123")
    init_usage=get_usage("nash")

    depth=4

    calculator=LinearCalc()
    result=calculator.calc(init_usage=init_usage,pool=pool,depth=depth)

    visualizer=AbsVisualizer(result.usage_dynamics)
    visualizer.show()
    #visualizer.save_png()



if __name__ == "__main__":
    main()