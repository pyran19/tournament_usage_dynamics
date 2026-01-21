from __future__ import annotations

import os
import matplotlib.pyplot as plt
import numpy as np

from .visualizer import Visualizer
from usage.dynamics import UsageDynamics


# 推移をグラフ出力
# usageにベクトル列があるので棒グラフにして出力。ベクトル１つ１つが合計100%になる使用率なので横に並べる
# 計算条件無くさないようにメタデータをテキストとしても残す

class AbsVisualizer(Visualizer):
    def __init__(self, usage_dynamics: 'UsageDynamics'):
        self.usage_dynamics = usage_dynamics

    def show(self):
        self._plot()
        plt.show()

    def save_png(self, id: str = "", usage_key: str = ""):
        self._plot()
        filename = f"{id}_{usage_key}_usage_dynamics.png" if id and usage_key else f"{id}_usage_dynamics.png" if id else "usage_dynamics.png"
        output_dir = f"data/{id}/output" if id else "output"
        os.makedirs(output_dir, exist_ok=True)
        filepath = os.path.join(output_dir, filename)
        plt.savefig(filepath)

    def _plot(self):
        # 日本語フォント設定, Yu Gothic優先、ない時は'Segoe UI Emoji'の絵文字を使う
        plt.rcParams['font.family'] = ['Yu Gothic', 'Segoe UI Emoji']  # Windowsの場合の日本語フォント

        fig, ax = plt.subplots()
        num_steps = len(self.usage_dynamics.usage)
        num_pokemon = len(self.usage_dynamics.usage[0])
        x = np.arange(num_steps)
        width = 0.8
        bottom = np.zeros(num_steps)
        pool = self.usage_dynamics.pool
        for i in range(num_pokemon):
            usages = [u.usage_list[i] for u in self.usage_dynamics.usage]
            label = pool.label[i] if pool.label and i < len(pool.label) else f'Character {i+1}'
            ax.bar(x, usages, width, bottom=bottom, label=label)
            bottom += usages

        # ナッシュ均衡の値に対応する高さに点線を入れる
        if pool.nash is not None:
            cumulative_nash = np.cumsum(pool.nash)
            for nash_height in cumulative_nash[:-1]:  # 最後の1.0は省く
                ax.axhline(y=nash_height, linestyle='--', color='red', linewidth=2, label='Nash Equilibrium' if nash_height == cumulative_nash[0] else "")

        ax.set_xlabel('Numver of Rounds')
        ax.set_ylabel('Usage Rate (%)')
        ax.set_title('勝ち上がりによる使用率の変遷')
        ax.set_xticks(x)
        ax.set_xticklabels([f'{i}回戦' for i in range(num_steps)])
        ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.set_yticklabels(['0%', '20%', '40%', '60%', '80%', '100%'])
        ax.set_ylim(0, 1.0)
        ax.legend()
