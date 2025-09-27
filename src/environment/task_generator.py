"""
Tạo các nhiệm vụ mẫu để demo hệ thống đa tác nhân.
"""

from typing import List, Dict, Any
import random


class TaskGenerator:
    """Tạo các nhiệm vụ mẫu cho việc demo và huấn luyện."""
    
    def __init__(self):
        self.math_tasks = [
            "Tính toán: 15 + 27 * 3 = ?",
            "Giải phương trình: 2x + 5 = 13",
            "Tính diện tích hình tròn có bán kính 7cm",
            "Tìm ước chung lớn nhất của 24 và 36",
            "Tính giá trị của biểu thức: (10 + 5) * 3 - 8 / 2"
        ]
        
        self.logic_tasks = [
            "Nếu tất cả chim đều có cánh và con chim này có cánh, thì nó có phải là chim không?",
            "Tất cả sinh viên đều phải học. Anh A là sinh viên. Vậy anh A phải học không?",
            "Nếu trời mưa thì đường ướt. Đường không ướt. Vậy trời có mưa không?",
            "Một số người thích cà phê. Tất cả người thích cà phê đều uống vào buổi sáng. Vậy có người uống cà phê vào buổi sáng không?",
            "Nếu A = B và B = C, thì A = C đúng không?"
        ]
        
        self.code_tasks = [
            "Viết hàm Python để tính giai thừa",
            "Tạo class Student với các thuộc tính name, age, grade",
            "Viết code để đọc file CSV và tính tổng cột số",
            "Tạo decorator để đo thời gian thực thi hàm",
            "Viết hàm quicksort để sắp xếp mảng"
        ]
        
        self.creative_tasks = [
            "Tạo ý tưởng cho một ứng dụng di động mới",
            "Viết câu chuyện ngắn về một robot thông minh",
            "Thiết kế logo cho công ty công nghệ",
            "Tạo kịch bản cho video quảng cáo sản phẩm",
            "Nghĩ ra tên cho một nhà hàng ẩm thực Việt Nam"
        ]
        
        self.complex_tasks = [
            "Phân tích và giải quyết vấn đề tắc đường trong thành phố lớn",
            "Thiết kế hệ thống quản lý thư viện thông minh",
            "Tạo kế hoạch marketing cho sản phẩm mới",
            "Phân tích xu hướng thị trường chứng khoán",
            "Thiết kế chương trình đào tạo nhân viên mới"
        ]
    
    def get_random_task(self, task_type: str = None) -> str:
        """
        Lấy một nhiệm vụ ngẫu nhiên.
        
        Args:
            task_type: Loại nhiệm vụ ('math', 'logic', 'code', 'creative', 'complex')
        
        Returns:
            Nhiệm vụ dạng chuỗi
        """
        if task_type == 'math':
            return random.choice(self.math_tasks)
        elif task_type == 'logic':
            return random.choice(self.logic_tasks)
        elif task_type == 'code':
            return random.choice(self.code_tasks)
        elif task_type == 'creative':
            return random.choice(self.creative_tasks)
        elif task_type == 'complex':
            return random.choice(self.complex_tasks)
        else:
            # Chọn ngẫu nhiên từ tất cả loại
            all_tasks = (self.math_tasks + self.logic_tasks + 
                        self.code_tasks + self.creative_tasks + 
                        self.complex_tasks)
            return random.choice(all_tasks)
    
    def get_task_batch(self, size: int, task_type: str = None) -> List[str]:
        """
        Lấy một batch nhiệm vụ.
        
        Args:
            size: Số lượng nhiệm vụ
            task_type: Loại nhiệm vụ
        
        Returns:
            Danh sách nhiệm vụ
        """
        return [self.get_random_task(task_type) for _ in range(size)]
    
    def get_training_tasks(self, num_math: int = 20, num_logic: int = 20, 
                          num_code: int = 20, num_creative: int = 20, 
                          num_complex: int = 20) -> List[str]:
        """
        Tạo tập nhiệm vụ huấn luyện cân bằng.
        
        Returns:
            Danh sách nhiệm vụ huấn luyện
        """
        tasks = []
        tasks.extend(self.get_task_batch(num_math, 'math'))
        tasks.extend(self.get_task_batch(num_logic, 'logic'))
        tasks.extend(self.get_task_batch(num_code, 'code'))
        tasks.extend(self.get_task_batch(num_creative, 'creative'))
        tasks.extend(self.get_task_batch(num_complex, 'complex'))
        
        random.shuffle(tasks)
        return tasks
    
    def get_evaluation_tasks(self) -> Dict[str, List[str]]:
        """
        Tạo tập nhiệm vụ đánh giá theo từng loại.
        
        Returns:
            Dict chứa nhiệm vụ đánh giá theo loại
        """
        return {
            'math': self.math_tasks[:3],
            'logic': self.logic_tasks[:3],
            'code': self.code_tasks[:3],
            'creative': self.creative_tasks[:3],
            'complex': self.complex_tasks[:3]
        }
