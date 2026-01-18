from __future__ import annotations

import numpy as np

# 使用率
class Usage:
    def __init__(self, usage:np.ndarray ):
        self.usage_list=usage
        self.check()

    def check(self):
        if not np.isclose(sum(self.usage_list), 1.0):
            raise Exception("使用率は合計100%にする")

    ## 以下Usage同士のベクトル演算をusage_list同士の演算として一通り実装する
