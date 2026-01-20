from __future__ import annotations

import numpy as np

# 使用率
class Usage:
    def __init__(self, usage:np.ndarray ):
        self.usage_list=usage

    def __add__(self, other: Usage) -> Usage:
        """Usage同士の加算"""
        if isinstance(other, Usage):
            return Usage(self.usage_list + other.usage_list)
        return Usage(self.usage_list + other)

    def __sub__(self, other: Usage) -> Usage:
        """Usage同士の減算"""
        if isinstance(other, Usage):
            return Usage(self.usage_list - other.usage_list)
        return Usage(self.usage_list - other)

    def __mul__(self, scalar) -> Usage:
        """Usageのスカラー倍"""
        return Usage(self.usage_list * scalar)

    def __rmul__(self, scalar) -> Usage:
        """右からのスカラー倍"""
        return Usage(scalar * self.usage_list)

    def __truediv__(self, scalar) -> Usage:
        """Usageのスカラー除算"""
        return Usage(self.usage_list / scalar)

    def __eq__(self, other) -> bool:
        """Usage同士の等価性チェック"""
        if isinstance(other, Usage):
            return np.allclose(self.usage_list, other.usage_list)
        return np.allclose(self.usage_list, other)

    def __repr__(self) -> str:
        return f"Usage({self.usage_list})"

    def __str__(self) -> str:
        return str(self.usage_list)

    def __len__(self) -> int:
        return len(self.usage_list)
    
    def __getitem__(self,key):
        return self.usage_list[key]

class NormalizedUsage(Usage):
    def __init__(self,usage:np.ndarray):
        super().__init__(usage)
        self.check_normalize()

    def check_normalize(self):
        total_usage=sum(self.usage_list)
        if not np.isclose(total_usage, 1.0, atol=1e-3, ):
            raise Exception(f"使用率は合計100%にする:{total_usage}")
        else:
            self.usage_list=self.usage_list/total_usage
