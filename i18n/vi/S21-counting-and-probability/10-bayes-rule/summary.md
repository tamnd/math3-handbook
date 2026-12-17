---
title: "Tóm tắt"
source: content/S21-counting-and-probability/10-bayes-rule/summary.md
source_hash: "16af92e4"
translator: agent
reviewed_by: ""
---

1. Một xét nghiệm y khoa có độ nhạy $P(T \mid I)$ và độ đặc hiệu $P(T^{c} \mid I^{c})$. Tỉ lệ nền $P(I)$ thuộc về nhóm người mà ta xét nghiệm, không thuộc về xét nghiệm.
2. Một bảng 10 000 người trả lời câu hỏi “một kết quả dương tính có nghĩa là gì?” bằng các số tự nhiên. Điền bảng theo thứ tự: tỉ lệ nền, rồi độ nhạy, rồi độ đặc hiệu. Sau đó đọc cột của các kết quả dương tính.
3. Công thức Bayes: $P(A \mid B) = \dfrac{P(B \mid A) \, P(A)}{P(B \mid A) \, P(A) + P(B \mid A^{c}) \, P(A^{c})}$. Tử số là một đường đi của cây, và mẫu số là tổng của tất cả các đường đi đến $B$.
4. Với một bệnh hiếm, phần lớn các kết quả dương tính có thể là dương tính giả, kể cả với một xét nghiệm tốt. Nhầm $P(T \mid I)$ với $P(I \mid T)$ là sai lầm quên tỉ lệ nền.
5. Với một phân hoạch $A_1, \dots, A_k$, $P(A_j \mid B)$ là đường đi qua $A_j$ chia cho tổng của tất cả các đường đi đến $B$.
6. Trong trò chơi ba cánh cửa, một người dẫn chương trình biết ô tô ở đâu và luôn mở một cửa có dê làm cho việc đổi cửa thắng với xác suất $\frac{2}{3}$. Đáp số phụ thuộc vào cách bằng chứng được tạo ra.
7. Xác suất hậu nghiệm của một bước là xác suất tiên nghiệm của bước tiếp theo, khi các kết quả là độc lập đối với mỗi người có bệnh và đối với mỗi người khỏe mạnh.
8. Tỉ số cược của $A$ là $\frac{P(A)}{1 - P(A)}$. Tỉ số cược sau một kết quả bằng tỉ số khả năng nhân với tỉ số cược trước kết quả đó.

## Ký hiệu

Chương này không đưa ra ký hiệu mới.
