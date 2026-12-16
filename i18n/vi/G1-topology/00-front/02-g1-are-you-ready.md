---
title: Bạn đã sẵn sàng chưa?
source: content/G1-topology/00-front/02-g1-are-you-ready.md
source_hash: "60b877a6"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ N3 Giải tích thực và F3 Lý thuyết tập hợp. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 50 phút. Đáp án nằm ở cuối sách, trong @sec:g1-answers, và mỗi đáp án nêu tên mục của N3 hay F3 dạy kỹ năng đó. Trong các câu hỏi, $\mathbb{R}$ và $\mathbb{R}^2$ mang các mêtric thông thường của chúng.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 6 cần từ Chương 1 trở đi. Câu 7 đến 10 cần cho Chương 4 và 5, và Câu 11 và 12 cần cho Chương 11. Câu 13 đến 15 cần cho Chương 5, 6, 8 và 9.

## Tập mở và tập đóng

1. Trong các tập $[0, 1)$, $(0, 1)$, $\mathbb{Z}$, $\mathbb{Q}$ và $\{1/n : n \ge 1\} \cup \{0\}$, tập nào mở trong $\mathbb{R}$, và tập nào đóng? Sau đó chứng minh rằng trong một không gian mêtric, một hợp của các tập mở là mở và giao của hai tập mở là mở.
2. Cho $A = \{(x, y) : x^2 + y^2 < 1\} \cup \{(2, 0)\}$ trong $\mathbb{R}^2$. Tìm bao đóng, phần trong và biên của $A$. Điểm nào của $A$ là điểm cô lập?
3. Chứng minh rằng một tập con $F$ của một không gian mêtric là đóng khi và chỉ khi giới hạn của mỗi dãy hội tụ gồm các điểm của $F$ nằm trong $F$.
4. Trong không gian con $[0, 2]$ của $\mathbb{R}$, tập $[0, 1)$ có mở không? Nó có mở trong $\mathbb{R}$ không? Hãy phát biểu các tập mở của một không gian con $Y$ của một không gian mêtric $X$ đến từ các tập mở của $X$ như thế nào.

## Tính liên tục

5. Chứng minh rằng một ánh xạ $f \colon X \to Y$ giữa các không gian mêtric là liên tục khi và chỉ khi $f^{-1}(V)$ mở trong $X$ với mỗi tập mở $V$ của $Y$. Sau đó cho $g \colon [0, 2\pi) \to \mathbb{R}^2$ với $g(t) = (\cos t, \sin t)$. Chứng tỏ rằng $g$ là một song ánh liên tục lên đường tròn đơn vị, và ánh xạ ngược của nó không liên tục tại điểm $(1, 0)$.
6. Trên $\mathbb{R}^2$ cho $d_1(p, q) = |p_1 - q_1| + |p_2 - q_2|$ và $d_\infty(p, q) = \max(|p_1 - q_1|, |p_2 - q_2|)$. Chứng minh rằng $d_\infty \le d_1 \le 2 d_\infty$, và suy ra hai mêtric có cùng các tập mở.

## Tính compact và tính liên thông

7. Trong các tập $[0, 1] \cap \mathbb{Q}$, đường tròn đơn vị của $\mathbb{R}^2$, $\{1/n : n \ge 1\} \cup \{0\}$ và $[0, \infty)$, tập nào compact? Hãy cho một phủ mở của $(0, 1]$ không có phủ con hữu hạn.
8. Chứng minh rằng một ánh xạ liên tục $f \colon K \to \mathbb{R}$ trên một không gian mêtric compact $K$ đạt một giá trị lớn nhất.
9. Chứng minh rằng $\mathbb{R} \setminus \{0\}$ không liên thông. Dùng sự kiện $[0, 1]$ liên thông để chứng minh định lý giá trị trung gian cho một ánh xạ liên tục $f \colon [0, 1] \to \mathbb{R}$.
10. Cho $S = \{(x, \sin(1/x)) : 0 < x \le 1\}$ và cho $T = S \cup (\{0\} \times [-1, 1])$. $T$ có liên thông không? $T$ có liên thông đường không? Bạn có thể dẫn các kết quả của N3.

## Tính đầy đủ và định lý Baire

11. Trong các không gian $(0, 1)$, $[0, 1]$, $\mathbb{Q}$ và $\mathbb{Z}$, không gian nào đầy đủ? Tìm một phép đồng phôi từ $(0, 1)$ lên $\mathbb{R}$. Nó cho thấy điều gì về tính đầy đủ?
12. Phát biểu định lý phạm trù Baire cho các không gian mêtric đầy đủ. Dùng nó để chứng minh rằng $\mathbb{Q}$ với mêtric thông thường không đầy đủ. (Viết $\mathbb{Q}$ thành hợp của đếm được các tập đóng có phần trong rỗng.)

## Số thứ tự, bản số và tiên đề chọn

13. Trong các số thứ tự $5$, $\omega$, $\omega + 3$, $\omega \cdot 2$ và $\omega_1$, số nào là số thứ tự kế tiếp, và số nào là số thứ tự giới hạn? Cho $\alpha_0, \alpha_1, \alpha_2, \dots$ là các số thứ tự đếm được. Chứng minh rằng cận trên đúng của chúng nhỏ hơn $\omega_1$, và chỉ ra chỗ chứng minh dùng tiên đề chọn.
14. Một họ $\mathcal{A}$ các tập con của một tập $X$ có tính chất giao hữu hạn khi mỗi giao của hữu hạn phần tử của $\mathcal{A}$ là khác rỗng. Phát biểu bổ đề Zorn. Dùng nó để chứng minh rằng mỗi họ có tính chất giao hữu hạn đều nằm trong một họ tối đại có tính chất giao hữu hạn.
15. Cho $\mathfrak{c} = 2^{\aleph_0}$. Tìm bản số của $\mathbb{R}$, của $\mathbb{R}^2$, của tập mọi tập con của $\mathbb{R}$, và của tập các ánh xạ liên tục từ $\mathbb{R}$ vào $\mathbb{R}$. Bản số nào lớn hơn $\mathfrak{c}$?
