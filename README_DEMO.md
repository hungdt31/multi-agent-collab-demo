# 🤖 Multi-Agent Collaboration via Evolving Orchestration - Demo

Một demo Python minh họa mô hình **"Puppeteer-Puppet"** với học tăng cường REINFORCE, dựa trên nghiên cứu về hệ thống đa tác nhân có khả năng điều phối tiến hóa.

## 📋 Tổng quan

Hệ thống này mô phỏng một mô hình điều phối tập trung và linh hoạt, nơi:

- **🎭 Puppeteer (Người múa rối)**: Bộ điều phối trung tâm sử dụng học tăng cường để quyết định tác nhân nào nên được kích hoạt
- **🎪 Puppets (Con rối)**: Các tác nhân chuyên biệt với khả năng xử lý các loại nhiệm vụ khác nhau
- **🔄 Evolving Orchestration**: Quá trình điều phối tự động cải thiện theo thời gian

## 🏗️ Cấu trúc dự án

```
multi-agent/
├── src/
│   ├── agents/
│   │   └── puppet.py          # Các tác nhân chuyên biệt
│   ├── orchestration/
│   │   └── puppeteer.py       # Bộ điều phối trung tâm
│   ├── environment/
│   │   └── task_generator.py  # Tạo nhiệm vụ mẫu
│   └── utils/
│       └── visualizer.py      # Trực quan hóa kết quả
├── demo.py                    # Script demo chính
├── requirements.txt           # Dependencies
└── README_DEMO.md            # Tài liệu này
```

## 🚀 Cài đặt và chạy

### 1. Cài đặt dependencies

```bash
pip install -r requirements.txt
```

### 2. Chạy demo

```bash
python demo.py
```

### 3. Chọn chế độ demo

Demo cung cấp 3 chế độ:

1. **Huấn luyện và đánh giá tự động**: Hệ thống tự động huấn luyện và đánh giá hiệu suất
2. **Demo tương tác**: Người dùng nhập nhiệm vụ và xem hệ thống xử lý
3. **Cả hai**: Kết hợp cả huấn luyện và demo tương tác

## 🎯 Các tác nhân chuyên biệt

### 1. MathPuppet
- **Chuyên môn**: Xử lý các bài toán toán học
- **Độ chính xác**: 90%
- **Chi phí**: 0.5 cost/token

### 2. LogicPuppet  
- **Chuyên môn**: Logic và suy luận
- **Độ chính xác**: 85%
- **Chi phí**: 0.8 cost/token

### 3. CodePuppet
- **Chuyên môn**: Lập trình và phân tích code
- **Độ chính xác**: 80%
- **Chi phí**: 1.2 cost/token

### 4. CreativePuppet
- **Chuyên môn**: Sáng tạo và viết nội dung
- **Độ chính xác**: 75%
- **Chi phí**: 1.0 cost/token

## 🧠 Thuật toán học tăng cường

Hệ thống sử dụng **REINFORCE** để huấn luyện Puppeteer:

### Hàm thưởng
```
Reward = 0.6 × Quality + 0.3 × Efficiency + 0.1 × Length + Diversity_Bonus
```

Trong đó:
- **Quality**: Độ chính xác trung bình của kết quả
- **Efficiency**: Hiệu quả tính toán (1 / (1 + cost/100))
- **Length**: Khuyến khích độ dài ngắn gọn
- **Diversity_Bonus**: Thưởng cho việc sử dụng đa dạng tác nhân

### Cập nhật Policy
Puppeteer học cách chọn tác nhân tối ưu thông qua:
- **State Features**: 10 đặc trưng mô tả trạng thái hiện tại
- **Policy Network**: Mạng neural đơn giản để tính xác suất chọn tác nhân
- **Gradient Update**: Cập nhật trọng số dựa trên reward

## 📊 Tính năng trực quan hóa

### 1. Đường cong học tập
- Biểu đồ reward theo episode
- Biểu đồ độ dài episode theo thời gian
- Trung bình động để làm mượt

### 2. Thống kê sử dụng tác nhân
- Biểu đồ cột: Tổng số lần sử dụng
- Biểu đồ tròn: Tỷ lệ sử dụng

### 3. Phân tích episode
- Thứ tự sử dụng tác nhân
- Confidence theo bước
- Tokens sử dụng tích lũy
- Hiệu quả theo bước

### 4. Mạng lưới hợp tác
- Đồ thị chuyển tiếp giữa các tác nhân
- Trọng số cạnh thể hiện tần suất chuyển tiếp

## 🎮 Cách sử dụng

### Demo tương tác
1. Chọn chế độ "Demo tương tác"
2. Nhập nhiệm vụ của bạn (ví dụ: "Tính 15 + 27 * 3")
3. Xem hệ thống tự động chọn và sử dụng các tác nhân
4. Gõ `stats` để xem thống kê, `quit` để thoát

### Ví dụ nhiệm vụ
- **Toán học**: "Tính diện tích hình tròn bán kính 7cm"
- **Logic**: "Nếu tất cả chim đều có cánh và con chim này có cánh, thì nó có phải là chim không?"
- **Lập trình**: "Viết hàm Python tính giai thừa"
- **Sáng tạo**: "Tạo ý tưởng cho ứng dụng di động mới"

## 🔬 Kết quả mong đợi

Sau khi huấn luyện, hệ thống sẽ:

1. **Tự động cải thiện**: Reward tăng dần theo thời gian
2. **Tối ưu hóa chi phí**: Sử dụng ít token hơn cho cùng kết quả
3. **Hình thành cấu trúc hợp tác**: Các tác nhân được sử dụng theo patterns hiệu quả
4. **Thích ứng với loại nhiệm vụ**: Chọn tác nhân phù hợp với từng loại task

## 🛠️ Tùy chỉnh

### Thêm tác nhân mới
```python
class CustomPuppet(Puppet):
    def __init__(self):
        super().__init__("CustomPuppet", cost_per_token=1.0, base_accuracy=0.8)
    
    def process(self, input_data, context=None):
        # Implement logic xử lý
        return {'result': output, 'confidence': 0.9, 'tokens_used': 10}
```

### Điều chỉnh tham số
```python
puppeteer = Puppeteer(
    puppets=puppets,
    learning_rate=0.01,      # Tốc độ học
    exploration_rate=0.1,    # Tỷ lệ khám phá
    max_steps=10             # Số bước tối đa
)
```

## 📚 Tài liệu tham khảo

Demo này dựa trên nghiên cứu:
- **Paper**: "Multi-Agent Collaboration via Evolving Orchestration"
- **Ý tưởng chính**: Điều phối động với học tăng cường
- **Thuật toán**: REINFORCE cho policy optimization

## 🤝 Đóng góp

Để mở rộng demo:
1. Thêm tác nhân chuyên biệt mới
2. Cải thiện hàm thưởng
3. Thêm loại nhiệm vụ mới
4. Cải thiện trực quan hóa

## 📄 License

Demo này được tạo ra cho mục đích giáo dục và nghiên cứu.

---

**Lưu ý**: Đây là một demo đơn giản để minh họa các khái niệm. Trong thực tế, hệ thống sẽ phức tạp hơn nhiều với các mô hình LLM thực sự và cơ sở hạ tầng mạnh mẽ hơn.
