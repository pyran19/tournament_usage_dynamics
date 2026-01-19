import json
import numpy as np
import pytest
from pathlib import Path
from pool.pool import Pool, calc_nash
from pool_reader import get_pool_from_json


class TestPool:
    """Poolクラス基本機能のテスト"""
    
    def test_pool_creation(self):
        """Poolの作成が成功すること"""
        win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        nash = np.array([0.5, 0.333333333, 0.1666666666])
        pool = Pool(win_prob=win_prob, nash=nash)
        assert np.array_equal(pool.win_prob, win_prob)
        assert np.array_equal(pool.nash, nash)

    def test_pool_payoff_matrix_shape(self):
        """Poolの利得行列の形状が正しいこと"""
        win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        nash = np.array([0.5, 0.333333333, 0.1666666666])
        pool = Pool(win_prob=win_prob, nash=nash)
        assert pool.win_prob.shape == (3, 3)
        assert pool.nash.shape == (3,)


class TestPoolJsonReading:
    """jsonからPoolを読み込むテスト"""
    
    def test_json_reading_success(self):
        """jsonからの読み込みが成功すること"""
        pool = get_pool_from_json("123")
        assert pool is not None
        assert isinstance(pool.win_prob, np.ndarray)
        assert isinstance(pool.nash, np.ndarray)
    
    def test_json_values_correctness(self):
        """jsonから読み込んだ値が正しいこと"""
        pool = get_pool_from_json("123")
        expected_win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        expected_nash = np.array([0.5, 0.333333333, 0.1666666666])
        assert np.array_equal(pool.win_prob, expected_win_prob)
        assert np.array_equal(pool.nash, expected_nash)
    
    def test_pool_payoff_matrix_set_correctly(self):
        """jsonから読み込んだPoolの利得行列が正しく設置されていること"""
        pool = get_pool_from_json("123")
        expected_win_prob = np.array([[0.50, 0.60, 0.30], [0.40, 0.50, 0.80], [0.70, 0.20, 0.50]])
        assert pool.win_prob.shape == (3, 3)
        assert np.allclose(pool.win_prob, expected_win_prob)


class TestNashEquilibriumCalculation:
    """ナッシュ均衡計算のテスト"""
    
    def test_nash_calculation_from_json_pool(self):
        """jsonから読み込んだPoolのナッシュ均衡計算が正しく得られること"""
        # jsonからPoolを読み込む（ナッシュ均衡を含む）
        pool_from_json = get_pool_from_json("123")
        
        # 計算によってナッシュ均衡を導出（win_probから計算）
        # calc_nashはGame(A=pool.win_prob).support_enumerationを返すので、
        # その第1要素を取得する
        calculated_nash = calc_nash(pool_from_json)
        
        # 計算結果がjsonから読み込んだナッシュ均衡と一致すること
        assert np.allclose(calculated_nash, pool_from_json.nash)

