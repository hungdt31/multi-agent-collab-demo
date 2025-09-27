#!/usr/bin/env python3
"""
Script test đơn giản để kiểm tra hệ thống hoạt động.
"""

import sys
import os

# Thêm src vào path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.puppet import MathPuppet, LogicPuppet, CodePuppet, CreativePuppet
from src.orchestration.puppeteer import Puppeteer
from src.environment.task_generator import TaskGenerator


def test_puppets():
    """Test các tác nhân Puppet."""
    print("🧪 Testing Puppets...")
    
    puppets = [MathPuppet(), LogicPuppet(), CodePuppet(), CreativePuppet()]
    
    # Test MathPuppet
    math_puppet = puppets[0]
    result = math_puppet.process("15 + 27 * 3")
    print(f"  MathPuppet: {result['result']} (confidence: {result['confidence']:.2f})")
    
    # Test LogicPuppet
    logic_puppet = puppets[1]
    result = logic_puppet.process("Nếu A = B và B = C, thì A = C đúng không?")
    print(f"  LogicPuppet: {result['result'][:50]}... (confidence: {result['confidence']:.2f})")
    
    # Test CodePuppet
    code_puppet = puppets[2]
    result = code_puppet.process("Viết hàm tính giai thừa")
    print(f"  CodePuppet: {result['result'][:50]}... (confidence: {result['confidence']:.2f})")
    
    # Test CreativePuppet
    creative_puppet = puppets[3]
    result = creative_puppet.process("Ứng dụng di động mới")
    print(f"  CreativePuppet: {result['result'][:50]}... (confidence: {result['confidence']:.2f})")
    
    print("✅ Puppets test passed!")


def test_puppeteer():
    """Test Puppeteer."""
    print("\n🧪 Testing Puppeteer...")
    
    puppets = [MathPuppet(), LogicPuppet(), CodePuppet(), CreativePuppet()]
    puppeteer = Puppeteer(puppets, learning_rate=0.01, exploration_rate=0.3, max_steps=5)
    
    # Test một episode đơn giản
    task = "Tính 10 + 5 * 2"
    episode_result = puppeteer.execute_episode(task, training=False)
    
    print(f"  Task: {task}")
    print(f"  Reward: {episode_result['reward']:.3f}")
    print(f"  Length: {episode_result['length']} steps")
    print(f"  Success: {episode_result['success']}")
    print(f"  Puppets used: {episode_result['final_context']['used_puppets']}")
    
    print("✅ Puppeteer test passed!")


def test_task_generator():
    """Test TaskGenerator."""
    print("\n🧪 Testing TaskGenerator...")
    
    generator = TaskGenerator()
    
    # Test các loại task
    math_task = generator.get_random_task('math')
    print(f"  Math task: {math_task}")
    
    logic_task = generator.get_random_task('logic')
    print(f"  Logic task: {logic_task}")
    
    code_task = generator.get_random_task('code')
    print(f"  Code task: {code_task}")
    
    creative_task = generator.get_random_task('creative')
    print(f"  Creative task: {creative_task}")
    
    # Test batch
    batch = generator.get_task_batch(3, 'math')
    print(f"  Math batch: {len(batch)} tasks")
    
    print("✅ TaskGenerator test passed!")


def test_training():
    """Test quá trình huấn luyện ngắn."""
    print("\n🧪 Testing Training...")
    
    puppets = [MathPuppet(), LogicPuppet(), CodePuppet(), CreativePuppet()]
    puppeteer = Puppeteer(puppets, learning_rate=0.05, exploration_rate=0.5, max_steps=3)
    generator = TaskGenerator()
    
    # Tạo một vài task đơn giản
    simple_tasks = [
        "Tính 2 + 2",
        "Viết hàm hello world",
        "Tạo ý tưởng app"
    ]
    
    print("  Training on 3 simple tasks...")
    puppeteer.train(simple_tasks, num_episodes=5)
    
    stats = puppeteer.get_statistics()
    print(f"  Episodes: {stats['total_episodes']}")
    print(f"  Avg reward: {stats['avg_reward']:.3f}")
    print(f"  Success rate: {stats['success_rate']:.1%}")
    
    print("✅ Training test passed!")


def main():
    """Chạy tất cả tests."""
    print("🚀 Bắt đầu test hệ thống...")
    
    try:
        test_puppets()
        test_puppeteer()
        test_task_generator()
        test_training()
        
        print("\n🎉 Tất cả tests đã PASSED!")
        print("✅ Hệ thống sẵn sàng để chạy demo!")
        
    except Exception as e:
        print(f"\n❌ Test FAILED: {e}")
        import traceback
        traceback.print_exc()
        return False
    
    return True


if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
