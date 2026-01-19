from __future__ import annotations

import matplotlib.pyplot as plt
import numpy as np

from .visualizer import Visualizer


# 推移をグラフ出力
# usageにベクトル列があるので棒グラフにして出力。ベクトル１つ１つが合計100%になる使用率なので横に並べる
# 計算条件無くさないようにメタデータをテキストとしても残す

class AbsVisualizer(Visualizer):
    def __init__(self, usage_dynamics):
        self.usage_dynamics = usage_dynamics

    def show(self):
        self._plot()
        plt.show()

    def save_png(self, id: str = ""):
        self._plot()
        filename = f"{id}_usage_dynamics.png" if id else "usage_dynamics.png"
        plt.savefig(filename)

    def _plot(self):
        fig, ax = plt.subplots()
        num_steps = len(self.usage_dynamics.usage)
        num_pokemon = len(self.usage_dynamics.usage[0])
        x = np.arange(num_steps)
        width = 0.8
        bottom = np.zeros(num_steps)
        for i in range(num_pokemon):
            usages = [u.usage_list[i] for u in self.usage_dynamics.usage]
            ax.bar(x, usages, width, bottom=bottom, label=f'Pokemon {i+1}')
            bottom += usages
        ax.set_xlabel('Time Step')
        ax.set_ylabel('Usage Rate (%)')
        ax.set_title('Usage Dynamics')
        ax.set_xticks(x)
        ax.set_xticklabels([f'T{i}' for i in range(num_steps)])
        ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
        ax.set_yticklabels(['0%', '20%', '40%', '60%', '80%', '100%'])
        ax.set_ylim(0, 1.0)
        ax.legend()
