## 線形近似用の解析

from dataclasses import dataclass
import numpy as np

from .calc import Calculator, CalcResult
from usage.dynamics import UsageDynamics
from usage.usage_ratio import Usage


@dataclass
class LinearCalcResult(CalcResult):
    """線形近似の結果と中間量"""
    first_matrix: np.ndarray
    eigen_values: list[complex]
    eigen_vectors: list[np.ndarray]


class LinearCalc(Calculator):
    def __init__(self):
        pass

    def calc(self, init_usage, pool, depth) -> LinearCalcResult:
        dynamics=[init_usage] # ちゃんと計算式に差し替え
        # 適切にBを定めてからBの連続作用として推移を計算。
        # 一旦単位行列で仮置きして推移の計算ロジックを確認
        B=FirstMatrix(np.array([
            [1,0,0],
            [0,1,0],
            [0,0,1],
        ]) )

        # 固有値・固有ベクトルを計算
        B.calc_eigen()

        current_usage = init_usage.usage_list
        for i in range(depth):
            current_usage = B.dot(current_usage)
            dynamics.append(Usage(current_usage))
        
        usage_dynamics = UsageDynamics(usage=dynamics, calc_type=self, pool=pool)
        return LinearCalcResult(
            usage_dynamics=usage_dynamics,
            first_matrix=B.matrix,
            eigen_values=B.eigen_value,
            eigen_vectors=B.eigen_vector
        )

    def get_first_matrix(self):
        """
        一次近似の変換行列を出力
        """


class FirstMatrix:
    def __init__(self,matrix:np.ndarray):
        self.matrix=matrix
        self.eigen_value= []
        self.eigen_vector=[]

    def calc_eigen(self):
        """
        固有値を計算してself.eigen_valueとself.eigen.vectorとして保持。
        """
        # 実装中なので仮の値を設定
        self.eigen_value= [0,1,2]
        self.eigen_vector=[np.array([1,0,0])]

    def get_eigen_val(self) -> list[complex]:
        if self.eigen_value==[]:
            self.calc_eigen()
        return self.eigen_value
    def get_eigen_vec(self) -> list[np.ndarray]:
        if self.eigen_vector==[]:
            self.calc_eigen()
        return self.eigen_vector