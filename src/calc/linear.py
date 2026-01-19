from __future__ import annotations
## 線形近似用の解析

from dataclasses import dataclass
import numpy as np

from .calc import Calculator, CalcResult ,Condition
from usage.dynamics import UsageDynamics
from usage.usage_ratio import Usage, NormalizedUsage


@dataclass
class LinearCalcResult(CalcResult):
    """線形近似の結果と中間量"""
    condition:LinearCondition

@dataclass
class LinearCondition(Condition):
    jacobian: np.ndarray
    eigen_values: list[complex]
    eigen_vectors: list[np.ndarray]


class LinearCalc(Calculator):
    def __init__(self):
        pass

    def calc(self, init_usage, pool, depth) -> LinearCalcResult:
        dynamics=[init_usage] # ちゃんと計算式に差し替え
        # 適切にBを定めてからBの連続作用として推移を計算。
        # 一旦単位行列で仮置きして推移の計算ロジックを確認

        # 固有値・固有ベクトルを計算
        self.calc_jacobian(A=pool.win_prob,nash=pool.nash)
        self.calc_eigen()

        current_usage = init_usage
        for i in range(depth):
            du=current_usage - pool.nash
            current_usage = pool.nash + self.jacobian.dot(du)
            dynamics.append(NormalizedUsage(current_usage))
        
        usage_dynamics = UsageDynamics(usage=dynamics, calc_type=self, pool=pool)

        cond = LinearCondition(
            jacobian=self.get_jacobian(),
            eigen_values=self.get_eigen_val(),
            eigen_vectors=self.get_eigen_vec()
        )
        return LinearCalcResult(
            usage_dynamics=usage_dynamics,
            condition=cond
        )
    def calc_jacobian(self,A:np.ndarray, nash:np.ndarray):
        """
        一次近似による変換行列を計算
        u'= Bu  なるBを求める
        u'_i= sum_j (delta_ij u_j + v_i A_ij u_j)
        なので
        B=単位行列+vA
        """
        if A.shape[0] != A.shape[1]:
            raise Exception("勝率行列Aは正方行列である必要があります")
        n=np.shape(A)[0]
        unit_matrix=np.eye(n)
        self.jacobian=unit_matrix + 2*np.dot(np.diag(nash),A)

    def calc_eigen(self):
        """
        ヤコビアン行列の固有値と固有ベクトルを計算
        複素固有値を持つため、複素数の配列として返す
        """
        eigen_values, eigen_vectors = np.linalg.eig(self.jacobian)
        # 固有値を複素数として保存
        self.eigen_values = eigen_values.astype(complex)
        # 固有ベクトルは列ベクトルとしてリストで保存
        self.eigen_vectors = [eigen_vectors[:, i] for i in range(eigen_vectors.shape[1])]
    def get_jacobian(self) -> np.ndarray:
        return self.jacobian
    def get_eigen_val(self) -> list[complex]:
        return self.eigen_values
    def get_eigen_vec(self) -> list:
        return self.eigen_vectors
