import json
import numpy as np
import pytest
from pathlib import Path
from pool.pool import Pool, JsonReader


class TestPool:
    def test_pool_creation(self):
        win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        nash = np.array([0.5, 0.333333333, 0.1666666666])
        pool = Pool(win_prob=win_prob, nash=nash)
        assert np.array_equal(pool.win_prob, win_prob)
        assert np.array_equal(pool.nash, nash)


class TestJsonReader:
    def test_get_pool(self):
        reader = JsonReader()
        pool = reader.get_pool("123")
        expected_win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        expected_nash = np.array([0.5, 0.333333333, 0.1666666666])
        assert np.array_equal(pool.win_prob, expected_win_prob)
        assert np.array_equal(pool.nash, expected_nash)
