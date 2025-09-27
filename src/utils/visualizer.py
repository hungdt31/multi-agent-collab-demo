"""
Các tiện ích để trực quan hóa kết quả và quá trình học của hệ thống.
"""

import matplotlib.pyplot as plt
import numpy as np
from typing import List, Dict, Any
import seaborn as sns
from collections import Counter


class SystemVisualizer:
    """Trực quan hóa kết quả và thống kê của hệ thống đa tác nhân."""
    
    def __init__(self):
        plt.style.use('seaborn-v0_8')
        self.colors = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7']
    
    def plot_learning_curve(self, episode_rewards: List[float], 
                           episode_lengths: List[int], 
                           window_size: int = 20):
        """
        Vẽ biểu đồ đường cong học tập.
        
        Args:
            episode_rewards: Danh sách reward theo episode
            episode_lengths: Danh sách độ dài episode
            window_size: Kích thước cửa sổ trung bình động
        """
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Vẽ reward curve
        episodes = range(1, len(episode_rewards) + 1)
        
        # Đường reward gốc
        ax1.plot(episodes, episode_rewards, alpha=0.3, color='blue', label='Reward mỗi episode')
        
        # Đường trung bình động
        if len(episode_rewards) >= window_size:
            moving_avg = np.convolve(episode_rewards, np.ones(window_size)/window_size, mode='valid')
            ax1.plot(range(window_size, len(episode_rewards) + 1), moving_avg, 
                    color='red', linewidth=2, label=f'Trung bình động ({window_size} episodes)')
        
        ax1.set_xlabel('Episode')
        ax1.set_ylabel('Reward')
        ax1.set_title('Đường Cong Học Tập - Reward')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Vẽ length curve
        ax2.plot(episodes, episode_lengths, alpha=0.3, color='green', label='Độ dài mỗi episode')
        
        if len(episode_lengths) >= window_size:
            moving_avg_length = np.convolve(episode_lengths, np.ones(window_size)/window_size, mode='valid')
            ax2.plot(range(window_size, len(episode_lengths) + 1), moving_avg_length, 
                    color='orange', linewidth=2, label=f'Trung bình động ({window_size} episodes)')
        
        ax2.set_xlabel('Episode')
        ax2.set_ylabel('Độ dài Episode')
        ax2.set_title('Đường Cong Học Tập - Độ dài Episode')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def plot_puppet_usage(self, puppet_usage_stats: Dict[str, int], 
                         episode_logs: List[Dict[str, Any]] = None):
        """
        Vẽ biểu đồ sử dụng các tác nhân.
        
        Args:
            puppet_usage_stats: Thống kê sử dụng tác nhân
            episode_logs: Log chi tiết các episode (tùy chọn)
        """
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Biểu đồ cột sử dụng tổng cộng
        puppets = list(puppet_usage_stats.keys())
        usage_counts = list(puppet_usage_stats.values())
        
        bars = ax1.bar(puppets, usage_counts, color=self.colors[:len(puppets)])
        ax1.set_xlabel('Tác nhân')
        ax1.set_ylabel('Số lần sử dụng')
        ax1.set_title('Tổng số lần sử dụng các tác nhân')
        ax1.tick_params(axis='x', rotation=45)
        
        # Thêm số liệu lên cột
        for bar, count in zip(bars, usage_counts):
            ax1.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 0.1,
                    str(count), ha='center', va='bottom')
        
        # Biểu đồ tròn tỷ lệ sử dụng
        if sum(usage_counts) > 0:
            ax2.pie(usage_counts, labels=puppets, autopct='%1.1f%%', 
                   colors=self.colors[:len(puppets)])
            ax2.set_title('Tỷ lệ sử dụng các tác nhân')
        
        plt.tight_layout()
        plt.show()
    
    def plot_episode_analysis(self, episode_result: Dict[str, Any]):
        """
        Phân tích chi tiết một episode.
        
        Args:
            episode_result: Kết quả của một episode
        """
        episode_log = episode_result['episode_log']
        if not episode_log:
            print("Episode không có log để phân tích.")
            return
        
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 10))
        
        # 1. Thứ tự sử dụng tác nhân
        steps = [log['step'] for log in episode_log]
        puppets = [log['puppet'] for log in episode_log]
        
        ax1.plot(steps, puppets, marker='o', linewidth=2, markersize=8)
        ax1.set_xlabel('Bước')
        ax1.set_ylabel('Tác nhân')
        ax1.set_title('Thứ tự sử dụng tác nhân trong episode')
        ax1.grid(True, alpha=0.3)
        
        # 2. Confidence theo bước
        confidences = [log['result'].get('confidence', 0) for log in episode_log]
        ax2.plot(steps, confidences, marker='s', color='green', linewidth=2, markersize=6)
        ax2.set_xlabel('Bước')
        ax2.set_ylabel('Confidence')
        ax2.set_title('Confidence của kết quả theo bước')
        ax2.grid(True, alpha=0.3)
        ax2.set_ylim(0, 1)
        
        # 3. Tokens sử dụng tích lũy
        tokens_used = [log['result'].get('tokens_used', 0) for log in episode_log]
        cumulative_tokens = np.cumsum(tokens_used)
        ax3.plot(steps, cumulative_tokens, marker='^', color='red', linewidth=2, markersize=6)
        ax3.set_xlabel('Bước')
        ax3.set_ylabel('Tokens tích lũy')
        ax3.set_title('Tokens sử dụng tích lũy')
        ax3.grid(True, alpha=0.3)
        
        # 4. Hiệu quả theo bước (confidence/tokens)
        efficiency = [conf / max(tokens, 1) for conf, tokens in zip(confidences, tokens_used)]
        ax4.plot(steps, efficiency, marker='d', color='purple', linewidth=2, markersize=6)
        ax4.set_xlabel('Bước')
        ax4.set_ylabel('Hiệu quả (Confidence/Tokens)')
        ax4.set_title('Hiệu quả theo bước')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        plt.show()
    
    def plot_collaboration_network(self, episode_logs: List[Dict[str, Any]], 
                                  max_episodes: int = 10):
        """
        Vẽ mạng lưới hợp tác giữa các tác nhân.
        
        Args:
            episode_logs: Log của nhiều episodes
            max_episodes: Số episode tối đa để phân tích
        """
        import networkx as nx
        
        # Tạo đồ thị
        G = nx.DiGraph()
        
        # Thêm các nút (tác nhân)
        all_puppets = set()
        for episode_log in episode_logs[:max_episodes]:
            for log_entry in episode_log.get('episode_log', []):
                all_puppets.add(log_entry['puppet'])
        
        G.add_nodes_from(all_puppets)
        
        # Thêm các cạnh (chuyển tiếp giữa tác nhân)
        transitions = Counter()
        for episode_log in episode_logs[:max_episodes]:
            puppets = [log['puppet'] for log in episode_log.get('episode_log', [])]
            for i in range(len(puppets) - 1):
                transition = (puppets[i], puppets[i + 1])
                transitions[transition] += 1
        
        # Thêm cạnh với trọng số
        for (source, target), weight in transitions.items():
            G.add_edge(source, target, weight=weight)
        
        # Vẽ đồ thị
        plt.figure(figsize=(12, 8))
        pos = nx.spring_layout(G, k=2, iterations=50)
        
        # Vẽ nút
        node_sizes = [G.degree(node) * 300 for node in G.nodes()]
        nx.draw_networkx_nodes(G, pos, node_size=node_sizes, 
                              node_color=self.colors[:len(G.nodes())], alpha=0.7)
        
        # Vẽ cạnh với độ dày theo trọng số
        edges = G.edges()
        weights = [G[u][v]['weight'] for u, v in edges]
        max_weight = max(weights) if weights else 1
        edge_widths = [w / max_weight * 5 for w in weights]
        
        nx.draw_networkx_edges(G, pos, width=edge_widths, alpha=0.6, 
                              edge_color='gray', arrows=True, arrowsize=20)
        
        # Vẽ nhãn
        nx.draw_networkx_labels(G, pos, font_size=12, font_weight='bold')
        
        # Thêm thông tin trọng số
        edge_labels = {(u, v): f"{w}" for u, v, w in G.edges(data='weight')}
        nx.draw_networkx_edge_labels(G, pos, edge_labels, font_size=10)
        
        plt.title('Mạng Lưới Hợp Tác Giữa Các Tác Nhân')
        plt.axis('off')
        plt.tight_layout()
        plt.show()
    
    def print_episode_summary(self, episode_result: Dict[str, Any]):
        """
        In tóm tắt kết quả episode.
        
        Args:
            episode_result: Kết quả của một episode
        """
        print("\n" + "="*60)
        print("TÓM TẮT EPISODE")
        print("="*60)
        
        print(f"Nhiệm vụ: {episode_result['task']}")
        print(f"Reward: {episode_result['reward']:.3f}")
        print(f"Độ dài: {episode_result['length']} bước")
        print(f"Thành công: {'Có' if episode_result['success'] else 'Không'}")
        
        context = episode_result['final_context']
        print(f"Tổng tokens: {context['total_tokens']}")
        print(f"Tổng chi phí: {context['total_cost']:.2f}")
        
        print("\nThứ tự tác nhân được sử dụng:")
        for i, log in enumerate(episode_result['episode_log']):
            result = log['result']
            print(f"  {i+1}. {log['puppet']} - Confidence: {result.get('confidence', 0):.3f}, "
                  f"Tokens: {result.get('tokens_used', 0)}")
        
        print("\nKết quả cuối cùng:")
        if context['results']:
            final_result = context['results'][-1]
            print(f"  Confidence: {final_result.get('confidence', 0):.3f}")
            print(f"  Kết quả: {final_result.get('result', 'N/A')[:100]}...")
        
        print("="*60)
