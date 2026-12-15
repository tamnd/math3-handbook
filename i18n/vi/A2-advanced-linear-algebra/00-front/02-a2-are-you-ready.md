---
title: Bạn đã sẵn sàng chưa?
source: content/A2-advanced-linear-algebra/00-front/02-a2-are-you-ready.md
source_hash: "d06ba5dd"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này xem xét các kỹ năng mà cuốn sách dùng từ A1 Đại số tuyến tính và F1 Chứng minh. Bài có 15 câu hỏi. Hãy làm với bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 40 phút. Đáp án nằm ở cuối sách, trong @sec:a2-answers, và mỗi đáp án nêu tên mục của A1 hay F1 dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn đến chương của cuốn sách này cần đến nó. Câu 1 đến 8 cần từ Chương 1 trở đi. Câu 9 và 10 cần cho Chương 4 đến 7. Câu 11 và 12 cần cho Chương 8 đến 10 và 13. Câu 13 đến 15 cần cho Chương 1, 2 và 5.

## Hệ phương trình và ma trận

1. Tìm mọi nghiệm của hệ $x_1 + 2x_2 + x_3 = 1$, $2x_1 + 4x_2 + 3x_3 = 4$. Biến nào là biến tự do?
2. Tìm ma trận nghịch đảo của ma trận $\begin{bmatrix} 2 & 1 \\ 5 & 3 \end{bmatrix}$, và kiểm tra đáp số bằng một phép nhân.

## Không gian và số chiều

3. Gọi $W$ là tập các đa thức $p$ có bậc không quá 3 với $p(1) = 0$. Chứng minh rằng $W$ là một không gian con của không gian $\mathcal{P}_3$ các đa thức có bậc không quá 3. Tìm một cơ sở của $W$ và số chiều của nó.
4. Các vectơ $(1, 2, 3)$, $(4, 5, 6)$ và $(7, 8, 9)$ có độc lập tuyến tính không? Nếu không, hãy viết một tổ hợp tuyến tính của chúng bằng không, với các hệ số không đồng thời bằng không.
5. Một ma trận $A$ cỡ $4 \times 6$ có hạng 3. Cho biết số chiều của không gian cột, không gian null và không gian hàng của nó, và số chiều của không gian null của $A^T$.

## Ánh xạ tuyến tính

6. Cho $T(p) = p'$ trên $\mathcal{P}_2$. Viết ma trận của $T$ trong cơ sở $1, x, x^2$. Tìm hạt nhân và ảnh của $T$.
7. Phát biểu định lý hạng và số khuyết. Một ánh xạ tuyến tính $T : \mathbb{R}^5 \to \mathbb{R}^3$ là toàn ánh. Hạt nhân của nó có số chiều bằng bao nhiêu?
8. Cho $B = P^{-1} A P$ với $P$ khả nghịch. Chứng minh rằng $A$ và $B$ có cùng đa thức đặc trưng.

## Trị riêng

9. Tìm các trị riêng và các vectơ riêng của $A = \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}$. Viết $A = PDP^{-1}$ với $D$ là ma trận đường chéo.
10. Chứng minh rằng $\begin{bmatrix} 1 & 1 \\ 0 & 1 \end{bmatrix}$ không chéo hóa được. Sau đó tìm các trị riêng của $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ trên các số phức.

## Tính trực giao

11. Tìm hình chiếu trực giao của $b = (1, 2, 3)$ lên đường thẳng sinh bởi $a = (1, 1, 1)$. Sau đó dùng quá trình Gram-Schmidt để tìm một cơ sở trực chuẩn của mặt phẳng sinh bởi $(1, 1, 0)$ và $(1, 0, 1)$.
12. Phát biểu định lý phổ cho ma trận đối xứng thực. Ma trận $\begin{bmatrix} 2 & 2 \\ 2 & -1 \end{bmatrix}$ có xác định dương không?

## Chứng minh và các số

13. Tìm ước chung lớn nhất $d$ của 84 và 30 bằng thuật toán Euclid, và các số nguyên $u$ và $v$ với $84u + 30v = d$. Sau đó tìm nghịch đảo của 7 theo modulo 11.
14. Trên tập các số nguyên, đặt $a \sim b$ khi 5 chia hết $a - b$. Chứng minh rằng $\sim$ là một quan hệ tương đương, và liệt kê các lớp tương đương của nó.
15. Chứng minh rằng tập các tập con hữu hạn của $\mathbb{N}$ là đếm được. Sau đó nêu tên lập luận chứng tỏ $\mathbb{R}$ không đếm được.
