from .pool import Pool

import random
import numpy as np

class Generator:
    def generate_random_pool(self) -> Pool:
        n=random.randint(3,6) # 3-6の間でランダムに行列サイズ決定
        return self.gen_finite_size_pool(n)

    def gen_finite_size_pool(self, n: int) -> Pool:
        """
        n x nのランダムな勝率行列を持つPoolを生成
        対称ゲームなので転置部分の合計は1、対角成分は0.5に設定
        n: 行列サイズ
        """

        A_base = []
        for i in range(n):
            row = []
            for j in range(i):
                row.append(1 - A_base[j][i])
            row.append(0.5)  # 対角成分
            for j in range(i+1,n):
                row.append(random.uniform(0,1))
            A_base.append(row)

        pool = Pool(win_prob=np.array(A_base))
        return pool

def get_random_pool() -> Pool:
    """ランダムなPoolを生成して返すヘルパー関数"""
    generator = Generator()
    return generator.generate_random_pool()