"""
Lớp Puppet cơ bản - đại diện cho một tác nhân chuyên biệt trong hệ thống đa tác nhân.
Mỗi Puppet có khả năng xử lý một loại nhiệm vụ cụ thể.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, List, Optional
import random
import time


class Puppet(ABC):
    """
    Lớp cơ sở cho tất cả các tác nhân Puppet.
    Mỗi Puppet có một chuyên môn riêng và chỉ thực hiện khi được Puppeteer gọi.
    """
    
    def __init__(self, name: str, cost_per_token: float = 1.0, base_accuracy: float = 0.8):
        """
        Khởi tạo Puppet.
        
        Args:
            name: Tên của tác nhân
            cost_per_token: Chi phí tính theo token (để tính toán hiệu quả)
            base_accuracy: Độ chính xác cơ bản của tác nhân
        """
        self.name = name
        self.cost_per_token = cost_per_token
        self.base_accuracy = base_accuracy
        self.tokens_used = 0
        self.times_called = 0
        
    @abstractmethod
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """
        Xử lý dữ liệu đầu vào và trả về kết quả.
        
        Args:
            input_data: Dữ liệu cần xử lý
            context: Bối cảnh từ các bước trước đó
            
        Returns:
            Dict chứa kết quả xử lý và metadata
        """
        pass
    
    def get_cost(self) -> float:
        """Tính chi phí dựa trên số token đã sử dụng."""
        return self.tokens_used * self.cost_per_token
    
    def get_efficiency_score(self) -> float:
        """Tính điểm hiệu quả dựa trên độ chính xác và chi phí."""
        if self.tokens_used == 0:
            return 0.0
        return self.base_accuracy / (1 + self.cost_per_token * self.tokens_used / 100)
    
    def reset_stats(self):
        """Reset thống kê cho episode mới."""
        self.tokens_used = 0
        self.times_called = 0
    
    def __str__(self):
        return f"Puppet({self.name}, accuracy={self.base_accuracy:.2f}, cost={self.cost_per_token})"


class MathPuppet(Puppet):
    """Tác nhân chuyên xử lý các bài toán toán học."""
    
    def __init__(self):
        super().__init__("MathPuppet", cost_per_token=0.5, base_accuracy=0.9)
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Xử lý bài toán toán học."""
        self.times_called += 1
        
        # Mô phỏng việc xử lý toán học
        if isinstance(input_data, str) and any(op in input_data for op in ['+', '-', '*', '/', '=']):
            try:
                # Đơn giản hóa: chỉ xử lý các phép tính cơ bản
                result = eval(input_data.replace('=', ''))
                tokens_used = len(input_data.split()) * 2  # Ước tính token
                self.tokens_used += tokens_used
                
                return {
                    'result': result,
                    'confidence': self.base_accuracy + random.uniform(-0.1, 0.1),
                    'tokens_used': tokens_used,
                    'reasoning': f"Đã giải bài toán: {input_data} = {result}"
                }
            except:
                return {
                    'result': None,
                    'confidence': 0.1,
                    'tokens_used': 10,
                    'reasoning': "Không thể giải bài toán này"
                }
        
        return {
            'result': None,
            'confidence': 0.0,
            'tokens_used': 5,
            'reasoning': "Dữ liệu không phải bài toán toán học"
        }


class LogicPuppet(Puppet):
    """Tác nhân chuyên xử lý logic và suy luận."""
    
    def __init__(self):
        super().__init__("LogicPuppet", cost_per_token=0.8, base_accuracy=0.85)
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Xử lý logic và suy luận."""
        self.times_called += 1
        
        # Mô phỏng xử lý logic
        if isinstance(input_data, str):
            tokens_used = len(input_data.split()) * 3
            self.tokens_used += tokens_used
            
            # Đơn giản hóa: kiểm tra các từ khóa logic
            logic_keywords = ['nếu', 'thì', 'và', 'hoặc', 'không', 'tất cả', 'một số']
            has_logic = any(keyword in input_data.lower() for keyword in logic_keywords)
            
            if has_logic:
                confidence = self.base_accuracy + random.uniform(-0.15, 0.15)
                return {
                    'result': f"Kết luận logic: {input_data}",
                    'confidence': max(0.1, min(1.0, confidence)),
                    'tokens_used': tokens_used,
                    'reasoning': "Đã phân tích logic và đưa ra kết luận"
                }
        
        return {
            'result': None,
            'confidence': 0.0,
            'tokens_used': 5,
            'reasoning': "Dữ liệu không chứa logic cần xử lý"
        }


class CodePuppet(Puppet):
    """Tác nhân chuyên viết và phân tích code."""
    
    def __init__(self):
        super().__init__("CodePuppet", cost_per_token=1.2, base_accuracy=0.8)
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Xử lý code và lập trình."""
        self.times_called += 1
        
        if isinstance(input_data, str):
            tokens_used = len(input_data.split()) * 4
            self.tokens_used += tokens_used
            
            # Kiểm tra xem có phải code không
            code_indicators = ['def ', 'class ', 'import ', 'if ', 'for ', 'while ', 'return ']
            is_code = any(indicator in input_data for indicator in code_indicators)
            
            if is_code:
                confidence = self.base_accuracy + random.uniform(-0.2, 0.2)
                return {
                    'result': f"Code đã được phân tích: {input_data[:50]}...",
                    'confidence': max(0.1, min(1.0, confidence)),
                    'tokens_used': tokens_used,
                    'reasoning': "Đã phân tích và cải thiện code"
                }
            else:
                # Tạo code mới
                confidence = self.base_accuracy + random.uniform(-0.15, 0.15)
                return {
                    'result': f"def process_{input_data.lower().replace(' ', '_')}():\n    # Code được tạo tự động\n    pass",
                    'confidence': max(0.1, min(1.0, confidence)),
                    'tokens_used': tokens_used,
                    'reasoning': f"Đã tạo code cho yêu cầu: {input_data}"
                }
        
        return {
            'result': None,
            'confidence': 0.0,
            'tokens_used': 5,
            'reasoning': "Không thể xử lý dữ liệu này"
        }


class CreativePuppet(Puppet):
    """Tác nhân chuyên sáng tạo và viết nội dung."""
    
    def __init__(self):
        super().__init__("CreativePuppet", cost_per_token=1.0, base_accuracy=0.75)
    
    def process(self, input_data: Any, context: Dict[str, Any] = None) -> Dict[str, Any]:
        """Xử lý sáng tạo và viết nội dung."""
        self.times_called += 1
        
        if isinstance(input_data, str):
            tokens_used = len(input_data.split()) * 5
            self.tokens_used += tokens_used
            
            confidence = self.base_accuracy + random.uniform(-0.2, 0.2)
            
            # Tạo nội dung sáng tạo dựa trên input
            creative_output = f"Ý tưởng sáng tạo cho '{input_data}':\n"
            creative_output += f"- Phương án A: {input_data} với góc nhìn mới\n"
            creative_output += f"- Phương án B: Kết hợp {input_data} với yếu tố bất ngờ\n"
            creative_output += f"- Phương án C: {input_data} theo phong cách nghệ thuật"
            
            return {
                'result': creative_output,
                'confidence': max(0.1, min(1.0, confidence)),
                'tokens_used': tokens_used,
                'reasoning': f"Đã tạo ra các ý tưởng sáng tạo cho: {input_data}"
            }
        
        return {
            'result': None,
            'confidence': 0.0,
            'tokens_used': 5,
            'reasoning': "Không thể tạo nội dung sáng tạo từ dữ liệu này"
        }
