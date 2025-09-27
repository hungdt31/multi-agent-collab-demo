#!/usr/bin/env python3
"""
Demo hệ thống Multi-Agent Collaboration via Evolving Orchestration
Mô phỏng mô hình Puppeteer-Puppet với học tăng cường REINFORCE

Tác giả: Demo Implementation
Dựa trên: "Multi-Agent Collaboration via Evolving Orchestration" paper
"""

import sys
import os
import time
import random
from typing import List, Dict, Any

# Thêm src vào path
sys.path.append(os.path.join(os.path.dirname(__file__), 'src'))

from src.agents.puppet import MathPuppet, LogicPuppet, CodePuppet, CreativePuppet
from src.orchestration.puppeteer import Puppeteer
from src.environment.task_generator import TaskGenerator
from src.utils.visualizer import SystemVisualizer


def print_banner():
    """In banner chào mừng."""
    print("="*80)
    print("🤖 HỆ THỐNG ĐA TÁC NHÂN VỚI ĐIỀU PHỐI TIẾN HÓA")
    print("   Multi-Agent Collaboration via Evolving Orchestration")
    print("="*80)
    print("Mô phỏng mô hình Puppeteer-Puppet với học tăng cường REINFORCE")
    print("="*80)


def create_puppets() -> List:
    """Tạo các tác nhân Puppet chuyên biệt."""
    print("🔧 Đang khởi tạo các tác nhân chuyên biệt...")
    
    puppets = [
        MathPuppet(),      # Chuyên toán học
        LogicPuppet(),     # Chuyên logic và suy luận  
        CodePuppet(),      # Chuyên lập trình
        CreativePuppet()   # Chuyên sáng tạo
    ]
    
    for puppet in puppets:
        print(f"  ✅ {puppet.name}: {puppet.base_accuracy:.1%} accuracy, {puppet.cost_per_token} cost/token")
    
    return puppets


def create_puppeteer(puppets: List) -> Puppeteer:
    """Tạo bộ điều phối Puppeteer."""
    print("\n🎭 Đang khởi tạo Puppeteer (bộ điều phối trung tâm)...")
    
    puppeteer = Puppeteer(
        puppets=puppets,
        learning_rate=0.01,
        exploration_rate=0.2,
        max_steps=8
    )
    
    print(f"  ✅ Puppeteer đã sẵn sàng với {len(puppets)} tác nhân")
    print(f"  📊 Tham số: LR={puppeteer.learning_rate}, Exploration={puppeteer.exploration_rate}")
    
    return puppeteer


def run_training_demo(puppeteer: Puppeteer, task_generator: TaskGenerator):
    """Chạy demo huấn luyện."""
    print("\n" + "="*60)
    print("🎓 BẮT ĐẦU HUẤN LUYỆN")
    print("="*60)
    
    # Tạo tập nhiệm vụ huấn luyện
    training_tasks = task_generator.get_training_tasks(
        num_math=15, num_logic=15, num_code=15, 
        num_creative=15, num_complex=15
    )
    
    print(f"📚 Đã tạo {len(training_tasks)} nhiệm vụ huấn luyện")
    print("🚀 Bắt đầu huấn luyện...")
    
    # Huấn luyện
    start_time = time.time()
    puppeteer.train(training_tasks, num_episodes=50)
    training_time = time.time() - start_time
    
    print(f"⏱️  Thời gian huấn luyện: {training_time:.1f} giây")
    
    # Hiển thị thống kê
    stats = puppeteer.get_statistics()
    print(f"\n📈 THỐNG KÊ SAU HUẤN LUYỆN:")
    print(f"  • Tổng episodes: {stats['total_episodes']}")
    print(f"  • Reward trung bình: {stats['avg_reward']:.3f}")
    print(f"  • Độ dài trung bình: {stats['avg_length']:.1f} bước")
    print(f"  • Tỷ lệ thành công: {stats['success_rate']:.1%}")
    
    print(f"\n🎯 SỬ DỤNG TÁC NHÂN:")
    for puppet, count in stats['puppet_usage'].items():
        percentage = count / sum(stats['puppet_usage'].values()) * 100
        print(f"  • {puppet}: {count} lần ({percentage:.1f}%)")


def run_evaluation_demo(puppeteer: Puppeteer, task_generator: TaskGenerator):
    """Chạy demo đánh giá."""
    print("\n" + "="*60)
    print("🧪 ĐÁNH GIÁ HIỆU SUẤT")
    print("="*60)
    
    # Tạo tập nhiệm vụ đánh giá
    eval_tasks = task_generator.get_evaluation_tasks()
    
    print("🔍 Đang đánh giá trên các loại nhiệm vụ khác nhau...")
    
    results_by_type = {}
    
    for task_type, tasks in eval_tasks.items():
        print(f"\n📋 Đánh giá nhiệm vụ {task_type.upper()}:")
        
        type_results = []
        for i, task in enumerate(tasks, 1):
            print(f"  {i}. {task}")
            
            # Thực hiện episode (không training)
            episode_result = puppeteer.execute_episode(task, training=False)
            type_results.append(episode_result)
            
            # Hiển thị kết quả ngắn gọn
            success = "✅" if episode_result['success'] else "❌"
            reward = episode_result['reward']
            length = episode_result['length']
            print(f"     {success} Reward: {reward:.3f}, Độ dài: {length} bước")
        
        # Thống kê cho loại nhiệm vụ này
        avg_reward = sum(r['reward'] for r in type_results) / len(type_results)
        success_rate = sum(r['success'] for r in type_results) / len(type_results)
        avg_length = sum(r['length'] for r in type_results) / len(type_results)
        
        print(f"  📊 Kết quả {task_type}: Reward={avg_reward:.3f}, "
              f"Success={success_rate:.1%}, Length={avg_length:.1f}")
        
        results_by_type[task_type] = {
            'avg_reward': avg_reward,
            'success_rate': success_rate,
            'avg_length': avg_length,
            'episodes': type_results
        }
    
    return results_by_type


def run_interactive_demo(puppeteer: Puppeteer):
    """Chạy demo tương tác với người dùng."""
    print("\n" + "="*60)
    print("🎮 DEMO TƯƠNG TÁC")
    print("="*60)
    print("Nhập nhiệm vụ của bạn và xem hệ thống xử lý!")
    print("Gõ 'quit' để thoát, 'stats' để xem thống kê")
    
    while True:
        try:
            user_input = input("\n💬 Nhiệm vụ của bạn: ").strip()
            
            if user_input.lower() == 'quit':
                break
            elif user_input.lower() == 'stats':
                stats = puppeteer.get_statistics()
                print(f"\n📊 Thống kê hiện tại:")
                print(f"  • Episodes: {stats['total_episodes']}")
                print(f"  • Reward TB: {stats['avg_reward']:.3f}")
                print(f"  • Success rate: {stats['success_rate']:.1%}")
                continue
            elif not user_input:
                continue
            
            print(f"\n🤖 Đang xử lý: '{user_input}'")
            print("⏳ Puppeteer đang quyết định thứ tự tác nhân...")
            
            # Thực hiện episode
            episode_result = puppeteer.execute_episode(user_input, training=False)
            
            # Hiển thị kết quả
            print(f"\n📋 KẾT QUẢ:")
            print(f"  🎯 Reward: {episode_result['reward']:.3f}")
            print(f"  📏 Độ dài: {episode_result['length']} bước")
            print(f"  {'✅' if episode_result['success'] else '❌'} Thành công: {episode_result['success']}")
            
            print(f"\n🔄 QUÁ TRÌNH XỬ LÝ:")
            for i, log in enumerate(episode_result['episode_log'], 1):
                result = log['result']
                print(f"  {i}. {log['puppet']} → Confidence: {result.get('confidence', 0):.2f}")
                if result.get('reasoning'):
                    print(f"     💭 {result['reasoning']}")
            
            if episode_result['final_context']['results']:
                final_result = episode_result['final_context']['results'][-1]
                print(f"\n🎉 KẾT QUẢ CUỐI CÙNG:")
                print(f"  {final_result.get('result', 'N/A')}")
            
        except KeyboardInterrupt:
            print("\n\n👋 Tạm biệt!")
            break
        except Exception as e:
            print(f"❌ Lỗi: {e}")


def main():
    """Hàm main chính."""
    print_banner()
    
    # Khởi tạo các thành phần
    puppets = create_puppets()
    puppeteer = create_puppeteer(puppets)
    task_generator = TaskGenerator()
    visualizer = SystemVisualizer()
    
    print("\n🎯 Chọn chế độ demo:")
    print("1. Huấn luyện và đánh giá tự động")
    print("2. Demo tương tác với người dùng")
    print("3. Cả hai")
    
    try:
        choice = input("\nLựa chọn của bạn (1-3): ").strip()
        
        if choice == '1':
            # Chỉ huấn luyện và đánh giá
            run_training_demo(puppeteer, task_generator)
            results = run_evaluation_demo(puppeteer, task_generator)
            
            # Hiển thị biểu đồ
            print("\n📊 Đang tạo biểu đồ...")
            stats = puppeteer.get_statistics()
            visualizer.plot_learning_curve(stats['recent_performance']['last_10_rewards'], 
                                         stats['recent_performance']['last_10_lengths'])
            visualizer.plot_puppet_usage(stats['puppet_usage'])
            
        elif choice == '2':
            # Chỉ demo tương tác
            run_interactive_demo(puppeteer)
            
        elif choice == '3':
            # Cả hai
            run_training_demo(puppeteer, task_generator)
            run_evaluation_demo(puppeteer, task_generator)
            run_interactive_demo(puppeteer)
            
        else:
            print("❌ Lựa chọn không hợp lệ!")
            return
        
        print("\n🎉 Demo hoàn thành! Cảm ơn bạn đã sử dụng hệ thống.")
        
    except KeyboardInterrupt:
        print("\n\n👋 Tạm biệt!")
    except Exception as e:
        print(f"\n❌ Lỗi không mong muốn: {e}")
        import traceback
        traceback.print_exc()


if __name__ == "__main__":
    main()
