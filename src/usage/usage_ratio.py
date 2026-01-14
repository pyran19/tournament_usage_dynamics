from __future__ import annotations

import numpy as np

# 使用率
class Usage:
    def __init__(self, usage:np.ndarray ):
        self.usage_list=usage
        self.check()

    def check(self):
        if sum(self.usage_list) != 1:  # TODO 精度を考慮する
            raise Exception("使用率は合計100%にする")
