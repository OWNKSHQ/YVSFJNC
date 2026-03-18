#!/usr/bin/env python3
"""
KIOS 簡化測試
僅測試模塊導入和基本數據結構
"""

import os
import json

from kios_bt.bt_factory import BehaviorTreeFactory
from kios_world.world_interface import WorldInterface

def test_imports():
    """測試模塊導入"""
    print("=" * 60)
    print("測試 1: 模塊導入")
    print("=" * 60)
    
    print("\n✓ kios_bt.bt_factory.BehaviorTreeFactory 導入成功")
    print("✓ kios_world.world_interface.WorldInterface 導入成功")
    
    return True

def test_world_state_structure():
    """測試世界狀態數據結構"""
    print("\n" + "=" * 60)
    print("測試 2: 世界狀態數據結構")
    print("=" * 60)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    world_state_path = os.path.join(current_dir, "experiments/demo/world_state.json")
    
    with open(world_state_path, "r") as f:
        world_state = json.load(f)
    
    print(f"\n世界狀態文件: {world_state_path}")
    print(f"\n數據結構:")
    print(f"  - objects: {len(world_state['objects'])} 個對象")
    print(f"  - constraints: {len(world_state['constraints'])} 個約束")
    print(f"  - relations: {len(world_state['relations'])} 個關係")
    
    print("\n示例對象:")
    for i, obj in enumerate(world_state['objects'][:3]):
        print(f"  {i+1}. {obj['name']}")
        print(f"     屬性: {obj['properties']}")
    
    print("\n示例約束:")
    for i, constraint in enumerate(world_state['constraints'][:3]):
        print(f"  {i+1}. {constraint['source']} --{constraint['name']}--> {constraint['target']}")
    
    print("\n示例關係:")
    for i, relation in enumerate(world_state['relations']):
        print(f"  {i+1}. {relation['source']} --{relation['name']}--> {relation['target']}")
    
    return True

def test_scene_structure():
    """測試場景數據結構"""
    print("\n" + "=" * 60)
    print("測試 3: 場景數據結構")
    print("=" * 60)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    scene_path = os.path.join(current_dir, "experiments/demo/scene.json")
    
    with open(scene_path, "r") as f:
        scene = json.load(f)
    
    print(f"\n場景文件: {scene_path}")
    print(f"\n數據結構鍵: {list(scene.keys())}")
    
    if 'reference_objects' in scene:
        print(f"\n參考對象數量: {len(scene['reference_objects'])}")
        print("示例參考對象:")
        for i, (name, obj) in enumerate(list(scene['reference_objects'].items())[:3]):
            print(f"  {i+1}. {name}")
    
    if 'tools' in scene:
        print(f"\n工具數量: {len(scene['tools'])}")
        print("工具列表:")
        for i, (name, tool) in enumerate(scene['tools'].items()):
            print(f"  {i+1}. {name}")
    
    return True

def test_data_directory():
    """測試數據目錄結構"""
    print("\n" + "=" * 60)
    print("測試 4: 數據目錄結構")
    print("=" * 60)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(current_dir, "data")
    
    print(f"\n數據目錄: {data_dir}")
    
    if os.path.exists(data_dir):
        subdirs = [d for d in os.listdir(data_dir) if os.path.isdir(os.path.join(data_dir, d))]
        files = [f for f in os.listdir(data_dir) if os.path.isfile(os.path.join(data_dir, f))]
        
        print(f"\n子目錄 ({len(subdirs)}):")
        for subdir in subdirs:
            print(f"  - {subdir}")
        
        print(f"\n文件 ({len(files)}):")
        for file in files[:5]:  # 只顯示前5個
            print(f"  - {file}")
        
        # 檢查 world_definition.json
        world_def_path = os.path.join(data_dir, "world_definition.json")
        if os.path.exists(world_def_path):
            print(f"\n✓ 找到 world_definition.json")
        else:
            print(f"\n✗ 未找到 world_definition.json")
    else:
        print(f"\n✗ 數據目錄不存在")
    
    return True

def main():
    """主測試函數"""
    print("\n" + "=" * 60)
    print("KIOS 項目簡化測試")
    print("=" * 60)
    
    tests = [
        ("模塊導入", test_imports),
        ("世界狀態數據結構", test_world_state_structure),
        ("場景數據結構", test_scene_structure),
        ("數據目錄結構", test_data_directory),
    ]
    
    results = []
    for test_name, test_func in tests:
        try:
            success = test_func()
            results.append((test_name, "✓ 通過" if success else "✗ 失敗"))
        except Exception as e:
            results.append((test_name, f"✗ 錯誤: {str(e)}"))
            print(f"\n錯誤: {e}")
            import traceback
            traceback.print_exc()
    
    # 顯示測試結果
    print("\n" + "=" * 60)
    print("測試結果總結")
    print("=" * 60)
    for test_name, result in results:
        print(f"{test_name}: {result}")
    
    print("\n" + "=" * 60)
    print("測試完成！")
    print("=" * 60)
    
    # 顯示下一步建議
    print("\n下一步建議:")
    print("1. 配置 OpenAI API Key (如需使用 LLM 功能)")
    print("2. 查看 experiments/demo/ 目錄中的示例腳本")
    print("3. 閱讀 README.md 了解更多使用方法")

if __name__ == "__main__":
    main()
