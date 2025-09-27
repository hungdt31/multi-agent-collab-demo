"""
Lớp Puppeteer - Bộ điều phối trung tâm sử dụng học tăng cường để quyết định
tác nhân nào nên được kích hoạt ở mỗi bước.
"""

import numpy as np
import random
from typing import List, Dict, Any, Optional, Tuple
from collections import defaultdict
import json
import time

from ..agents.puppet import Puppet


class Puppeteer:
    """
    Bộ điều phối trung tâm sử dụng học tăng cường để quyết định
    thứ tự kích hoạt các tác nhân Puppet.
    """
    
    def __init__(self, puppets: List[Puppet], learning_rate: float = 0.01, 
                 exploration_rate: float = 0.1, max_steps: int = 10):
        """
        Khởi tạo Puppeteer.
        
        Args:
            puppets: Danh sách các tác nhân Puppet có sẵn
            learning_rate: Tốc độ học
            exploration_rate: Tỷ lệ khám phá (epsilon)
            max_steps: Số bước tối đa trong một episode
        """
        self.puppets = {puppet.name: puppet for puppet in puppets}
        self.puppet_names = list(self.puppets.keys())
        self.learning_rate = learning_rate
        self.exploration_rate = exploration_rate
        self.max_steps = max_steps
        
        # Policy network đơn giản (trong thực tế sẽ phức tạp hơn)
        self.policy_weights = np.random.normal(0, 0.1, (len(self.puppet_names), 10))
        self.value_weights = np.random.normal(0, 0.1, 10)
        
        # Thống kê học tập
        self.episode_rewards = []
        self.episode_lengths = []
        self.puppet_usage_stats = defaultdict(int)
        self.learning_history = []
        
    def get_state_features(self, current_task: str, context: Dict[str, Any], 
                          step: int) -> np.ndarray:
        """
        Chuyển đổi trạng thái hiện tại thành vector đặc trưng.
        
        Args:
            current_task: Nhiệm vụ hiện tại
            context: Bối cảnh từ các bước trước
            step: Số bước hiện tại
            
        Returns:
            Vector đặc trưng 10 chiều
        """
        features = np.zeros(10)
        
        # Đặc trưng 1-2: Độ dài và phức tạp của task
        features[0] = len(current_task.split()) / 50.0  # Normalize
        features[1] = min(1.0, len(current_task) / 200.0)
        
        # Đặc trưng 3-4: Số bước đã thực hiện và tỷ lệ hoàn thành
        features[2] = step / self.max_steps
        features[3] = len(context.get('results', [])) / 5.0
        
        # Đặc trưng 5-6: Chất lượng kết quả trung bình
        if context.get('results'):
            avg_confidence = np.mean([r.get('confidence', 0) for r in context['results']])
            features[4] = avg_confidence
            features[5] = len([r for r in context['results'] if r.get('confidence', 0) > 0.7]) / 5.0
        else:
            features[4] = 0.0
            features[5] = 0.0
        
        # Đặc trưng 7-8: Chi phí tích lũy
        total_tokens = sum(r.get('tokens_used', 0) for r in context.get('results', []))
        features[6] = min(1.0, total_tokens / 1000.0)
        features[7] = len(context.get('used_puppets', [])) / len(self.puppets)
        
        # Đặc trưng 9-10: Loại task (heuristic đơn giản)
        if any(word in current_task.lower() for word in ['toán', 'tính', 'số', '+', '-', '*', '/']):
            features[8] = 1.0  # Math task
        elif any(word in current_task.lower() for word in ['code', 'lập trình', 'programming']):
            features[9] = 1.0  # Code task
        
        return features
    
    def select_puppet(self, current_task: str, context: Dict[str, Any], 
                     step: int, training: bool = True) -> str:
        """
        Chọn tác nhân tiếp theo dựa trên policy hiện tại.
        
        Args:
            current_task: Nhiệm vụ hiện tại
            context: Bối cảnh từ các bước trước
            step: Số bước hiện tại
            training: Có đang trong chế độ training không
            
        Returns:
            Tên tác nhân được chọn
        """
        state_features = self.get_state_features(current_task, context, step)
        
        # Tính xác suất cho mỗi tác nhân
        logits = np.dot(self.policy_weights, state_features)
        probabilities = self._softmax(logits)
        
        # Exploration vs Exploitation
        if training and random.random() < self.exploration_rate:
            # Exploration: chọn ngẫu nhiên
            selected_puppet = random.choice(self.puppet_names)
        else:
            # Exploitation: chọn theo policy
            selected_puppet = np.random.choice(self.puppet_names, p=probabilities)
        
        return selected_puppet
    
    def _softmax(self, x: np.ndarray) -> np.ndarray:
        """Áp dụng softmax để chuyển logits thành xác suất."""
        exp_x = np.exp(x - np.max(x))  # Tránh overflow
        return exp_x / np.sum(exp_x)
    
    def execute_episode(self, task: str, training: bool = True) -> Dict[str, Any]:
        """
        Thực hiện một episode hoàn chỉnh.
        
        Args:
            task: Nhiệm vụ cần giải quyết
            training: Có đang training không
            
        Returns:
            Kết quả episode
        """
        context = {
            'results': [],
            'used_puppets': [],
            'total_tokens': 0,
            'total_cost': 0.0
        }
        
        episode_log = []
        
        for step in range(self.max_steps):
            # Chọn tác nhân
            selected_puppet_name = self.select_puppet(task, context, step, training)
            selected_puppet = self.puppets[selected_puppet_name]
            
            # Thực hiện hành động
            result = selected_puppet.process(task, context)
            
            # Cập nhật context
            context['results'].append(result)
            context['used_puppets'].append(selected_puppet_name)
            context['total_tokens'] += result.get('tokens_used', 0)
            context['total_cost'] += selected_puppet.get_cost()
            
            # Ghi log
            episode_log.append({
                'step': step,
                'puppet': selected_puppet_name,
                'result': result,
                'context': context.copy()
            })
            
            # Cập nhật thống kê
            self.puppet_usage_stats[selected_puppet_name] += 1
            
            # Kiểm tra điều kiện dừng sớm
            if self._should_stop_early(context, step):
                break
        
        # Tính reward
        reward = self._calculate_reward(context, task)
        
        episode_result = {
            'task': task,
            'episode_log': episode_log,
            'final_context': context,
            'reward': reward,
            'length': len(episode_log),
            'success': self._evaluate_success(context, task)
        }
        
        if training:
            self.episode_rewards.append(reward)
            self.episode_lengths.append(len(episode_log))
            self.learning_history.append(episode_result)
        
        return episode_result
    
    def _should_stop_early(self, context: Dict[str, Any], step: int) -> bool:
        """Quyết định có nên dừng episode sớm không."""
        # Dừng nếu đã có kết quả tốt
        if context['results']:
            recent_confidence = context['results'][-1].get('confidence', 0)
            if recent_confidence > 0.9:
                return True
        
        # Dừng nếu chi phí quá cao
        if context['total_cost'] > 50.0:
            return True
        
        return False
    
    def _calculate_reward(self, context: Dict[str, Any], task: str) -> float:
        """
        Tính reward cho episode.
        Cân bằng giữa chất lượng giải pháp và hiệu quả tính toán.
        """
        if not context['results']:
            return -10.0  # Penalty cho episode không có kết quả
        
        # Thành phần chất lượng (0-1)
        quality_score = 0.0
        if context['results']:
            avg_confidence = np.mean([r.get('confidence', 0) for r in context['results']])
            quality_score = avg_confidence
        
        # Thành phần hiệu quả (0-1, càng cao càng tốt)
        efficiency_score = 1.0 / (1.0 + context['total_cost'] / 100.0)
        
        # Thành phần độ dài (khuyến khích ngắn gọn)
        length_penalty = 1.0 / (1.0 + len(context['results']) / 5.0)
        
        # Kết hợp các thành phần
        reward = 0.6 * quality_score + 0.3 * efficiency_score + 0.1 * length_penalty
        
        # Bonus cho việc sử dụng đa dạng tác nhân
        diversity_bonus = len(set(context['used_puppets'])) / len(self.puppets) * 0.1
        reward += diversity_bonus
        
        return reward
    
    def _evaluate_success(self, context: Dict[str, Any], task: str) -> bool:
        """Đánh giá xem episode có thành công không."""
        if not context['results']:
            return False
        
        # Thành công nếu có ít nhất một kết quả với confidence cao
        max_confidence = max(r.get('confidence', 0) for r in context['results'])
        return max_confidence > 0.8
    
    def update_policy(self, episode_result: Dict[str, Any]):
        """
        Cập nhật policy sử dụng REINFORCE.
        
        Args:
            episode_result: Kết quả của episode vừa thực hiện
        """
        if not episode_result['episode_log']:
            return
        
        reward = episode_result['reward']
        episode_log = episode_result['episode_log']
        
        # REINFORCE update cho mỗi bước
        for log_entry in episode_log:
            step = log_entry['step']
            puppet_name = log_entry['puppet']
            context = log_entry['context']
            
            # Lấy state features
            state_features = self.get_state_features(
                episode_result['task'], 
                context, 
                step
            )
            
            # Tính policy gradient
            logits = np.dot(self.policy_weights, state_features)
            probabilities = self._softmax(logits)
            
            # Gradient cho tác nhân được chọn
            puppet_idx = self.puppet_names.index(puppet_name)
            gradient = np.zeros_like(self.policy_weights)
            gradient[puppet_idx] = state_features * (1 - probabilities[puppet_idx])
            
            # Gradient cho các tác nhân khác
            for i, name in enumerate(self.puppet_names):
                if i != puppet_idx:
                    gradient[i] = -state_features * probabilities[i]
            
            # Cập nhật weights
            self.policy_weights += self.learning_rate * reward * gradient
    
    def train(self, tasks: List[str], num_episodes: int = 100):
        """
        Huấn luyện Puppeteer trên tập tasks.
        
        Args:
            tasks: Danh sách các nhiệm vụ để huấn luyện
            num_episodes: Số episode huấn luyện
        """
        print(f"Bắt đầu huấn luyện Puppeteer với {num_episodes} episodes...")
        
        for episode in range(num_episodes):
            # Chọn task ngẫu nhiên
            task = random.choice(tasks)
            
            # Thực hiện episode
            episode_result = self.execute_episode(task, training=True)
            
            # Cập nhật policy
            self.update_policy(episode_result)
            
            # Giảm exploration rate theo thời gian
            self.exploration_rate = max(0.01, 0.1 * (0.99 ** episode))
            
            # In tiến độ
            if (episode + 1) % 20 == 0:
                avg_reward = np.mean(self.episode_rewards[-20:])
                avg_length = np.mean(self.episode_lengths[-20:])
                success_rate = np.mean([self._evaluate_success(ep['final_context'], ep['task']) 
                                      for ep in self.learning_history[-20:]])
                
                print(f"Episode {episode + 1}: Reward={avg_reward:.3f}, "
                      f"Length={avg_length:.1f}, Success={success_rate:.2f}")
        
        print("Hoàn thành huấn luyện!")
    
    def get_statistics(self) -> Dict[str, Any]:
        """Lấy thống kê về quá trình học."""
        if not self.episode_rewards:
            return {}
        
        return {
            'total_episodes': len(self.episode_rewards),
            'avg_reward': np.mean(self.episode_rewards),
            'avg_length': np.mean(self.episode_lengths),
            'success_rate': np.mean([self._evaluate_success(ep['final_context'], ep['task']) 
                                   for ep in self.learning_history]),
            'puppet_usage': dict(self.puppet_usage_stats),
            'recent_performance': {
                'last_10_rewards': self.episode_rewards[-10:],
                'last_10_lengths': self.episode_lengths[-10:]
            }
        }
    
    def reset_stats(self):
        """Reset thống kê cho episode mới."""
        for puppet in self.puppets.values():
            puppet.reset_stats()
        self.puppet_usage_stats.clear()
