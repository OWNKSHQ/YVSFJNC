#!/usr/bin/env python3
"""
KIOS 基本功能測試腳本
測試世界狀態加載、行為樹工廠等核心功能
"""

import os
import json
from pprint import pprint

# 導入 KIOS 核心模塊
from kios_bt.bt_factory import BehaviorTreeFactory
from kios_world.world_interface import WorldInterface

def test_world_state():
    """測試世界狀態加載"""
    print("=" * 60)
    print("測試 1: 世界狀態加載")
    print("=" * 60)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    world_state_path = os.path.join(current_dir, "experiments/demo/world_state.json")
    
    # 加載世界狀態
    with open(world_state_path, "r") as f:
        world_state = json.load(f)
    
    print(f"\n世界狀態文件: {world_state_path}")
    print(f"對象數量: {len(world_state['objects'])}")
    print(f"約束數量: {len(world_state['constraints'])}")
    print(f"關係數量: {len(world_state['relations'])}")
    
    # 創建世界接口
    world_interface = WorldInterface()
    world_interface.load_world_from_json(world_state)
    
    print("\n世界狀態加載成功！")
    print("\n對象列表:")
    for obj in world_state['objects'][:5]:  # 只顯示前5個
        print(f"  - {obj['name']}: {obj['properties']}")
    
    return True

def test_behavior_tree_factory():
    """測試行為樹工廠"""
    print("\n" + "=" * 60)
    print("測試 2: 行為樹工廠")
    print("=" * 60)
    
    bt_factory = BehaviorTreeFactory()
    print("\n行為樹工廠創建成功！")
    print(f"工廠類型: {type(bt_factory)}")
    
    return True

def test_scene_loading():
    """測試場景加載"""
    print("\n" + "=" * 60)
    print("測試 3: 場景配置加載")
    print("=" * 60)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    scene_path = os.path.join(current_dir, "experiments/demo/scene.json")
    
    with open(scene_path, "r") as f:
        scene = json.load(f)
    
    print(f"\n場景文件: {scene_path}")
    print(f"場景配置鍵: {list(scene.keys())}")
    
    return True

def main():
    """主測試函數"""
    print("\n" + "=" * 60)
    print("KIOS 項目基本功能測試")
    print("=" * 60)
    
    tests = [
        ("世界狀態加載", test_world_state),
        ("行為樹工廠", test_behavior_tree_factory),
        ("場景配置加載", test_scene_loading),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, "✓ 通過" if success else "✗ 失敗"))
        except Exception as e:
            results.append((test_name, f"✗ 錯誤: {str(e)}"))
            print(f"\n錯誤: {e}")
    
    # 顯示測試結果
    print("\n" + "=" * 60)
    print("測試結果總結")
    print("=" * 60)
    for test_name, result in results:
        print(f"{test_name}: {result}")
    
    print("\n" + "=" * 60)
    print("測試完成！")
    print("=" * 60)

if __name__ == "__main__":
    main()
