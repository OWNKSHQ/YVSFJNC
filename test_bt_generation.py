#!/usr/bin/env python3
"""
KIOS 行為樹生成測試
測試簡單的行為樹創建和可視化
"""

import os
import json
import py_trees

from kios_bt.bt_factory import BehaviorTreeFactory
from kios_world.world_interface import WorldInterface

def create_simple_behavior_tree():
    """創建一個簡單的行為樹示例"""
    print("=" * 60)
    print("創建簡單行為樹")
    print("=" * 60)
    
    # 創建行為樹工廠
    bt_factory = BehaviorTreeFactory()
    
    # 創建一個簡單的行為樹 JSON 結構
    simple_bt_json = {
        "name": "simple_task",
        "identifier": "simple_task_root",
        "type": "selector",
        "children": [
            {
                "name": "check_condition",
                "identifier": "check_1",
                "type": "condition",
                "conditions": [
                    {
                        "object_name": "defaultgripper",
                        "property_name": "is_empty",
                        "status": True
                    }
                ]
            },
            {
                "name": "action_sequence",
                "identifier": "action_seq",
                "type": "sequence",
                "children": [
                    {
                        "name": "dummy_action_1",
                        "identifier": "action_1",
                        "type": "action",
                        "action_name": "dummy_action"
                    }
                ]
            }
        ]
    }
    
    print("\n行為樹 JSON 結構:")
    print(json.dumps(simple_bt_json, indent=2, ensure_ascii=False))
    
    try:
        # 嘗試從 JSON 創建行為樹
        bt = bt_factory.from_json_to_simple_bt(simple_bt_json)
        print("\n✓ 行為樹創建成功！")
        print(f"根節點: {bt.name}")
        print(f"根節點類型: {type(bt)}")
        
        # 顯示樹結構
        print("\n行為樹結構:")
        print(py_trees.display.unicode_tree(bt, show_status=True))
        
        return True
    except Exception as e:
        print(f"\n✗ 行為樹創建失敗: {e}")
        import traceback
        traceback.print_exc()
        return False

def test_world_and_bt_integration():
    """測試世界狀態與行為樹的集成"""
    print("\n" + "=" * 60)
    print("測試世界狀態與行為樹集成")
    print("=" * 60)
    
    current_dir = os.path.dirname(os.path.abspath(__file__))
    world_state_path = os.path.join(current_dir, "experiments/demo/world_state.json")
    
    # 加載世界狀態
    with open(world_state_path, "r") as f:
        world_state = json.load(f)
    
    world_interface = WorldInterface()
    world_interface.load_world_from_json(world_state)
    
    print("\n✓ 世界狀態已加載")
    
    # 查詢一些對象狀態
    print("\n對象狀態查詢:")
    for obj in ["defaultgripper", "gear1", "shaft1"]:
        if world_interface.get_object(obj):
            props = world_interface.get_object_properties(obj)
            print(f"  - {obj}: {props}")
    
    return True

def main():
    """主測試函數"""
    print("\n" + "=" * 60)
    print("KIOS 行為樹生成測試")
    print("=" * 60)
    
    tests = [
        ("簡單行為樹創建", create_simple_behavior_tree),
        ("世界狀態與行為樹集成", test_world_and_bt_integration),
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

if __name__ == "__main__":
    main()
