---
title: Bạn đã sẵn sàng chưa?
source: content/N7-functional-analysis/00-front/02-n7-are-you-ready.md
source_hash: "9f11887c"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ N6 Độ đo và A2 Đại số tuyến tính nâng cao, và từ N3 Giải tích thực và G1 Tôpô, hai cuốn nằm trong bao đóng các kiến thức cần có của chúng. Bài có 15 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 45 phút. Đáp án nằm ở cuối sách, trong @sec:n7-answers, và mỗi đáp án nêu tên mục của N6, A2, A1, N3 hoặc G1 dạy kỹ năng đó.

Nếu bạn làm đúng 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1 đến 3 cần đến từ Chương 1 trở đi, và Câu 4 từ Chương 2 trở đi. Câu 5, 9, 10 và 11 cần cho Chương 3 và 4, và Câu 13 cho Chương 5. Câu 14 và 15 cần cho Chương 7, và Câu 6, 7, 8 và 12 cho Chương 8 đến 10.

## Độ đo và tích phân

1. Cho $f(x) = x$ trên $[0, 1]$. Tìm $\|f\|_1$, $\|f\|_2$ và $\|f\|_\infty$.
2. Chứng minh rằng $f(x) = 1/x$ trên $[1, \infty)$ thuộc $L^2$ và không thuộc $L^1$.
3. Viết bất đẳng thức Hölder với $p = q = 2$ cho $f(x) = x$ và $g(x) = 1 - x$ trên $[0, 1]$. Tính cả hai vế.
4. Tìm hàm $a + bx$ gần $x^2$ nhất trong $L^2[0, 1]$. Kiểm tra rằng hiệu trực giao với $1$ và với $x$.
5. Phiếm hàm $\Lambda f = f(0) + \int_0^1 f(x) \, dx$ là dương và tuyến tính trên $C[0, 1]$. Tìm độ đo $\mu$ với $\Lambda f = \int f \, d\mu$. Chuẩn của $\Lambda$ ứng với chuẩn sup bằng bao nhiêu?

## Đại số tuyến tính

6. Cho $A$ là ma trận có các hàng $(1, i)$ và $(2, 1 + i)$. Tìm ma trận liên hợp $A^*$ của nó. Kiểm tra rằng $\langle Ae_2, e_1 \rangle = \langle e_2, A^* e_1 \rangle$ với tích trong của A2.
7. Cho $A$ là ma trận có các hàng $(0, 2)$ và $(1/2, 0)$. Tìm các trị riêng, bán kính phổ, và chuẩn toán tử của nó ứng với chuẩn Euclid trên $\mathbb{R}^2$. Tính $\|A^k\|^{1/k}$ và tìm giới hạn của nó khi $k \to \infty$.
8. Tìm các trị riêng của ma trận có các hàng $(2, 1, 0)$, $(1, 2, 1)$ và $(0, 1, 2)$. Chứng minh rằng thương Rayleigh của nó bằng $2$ tại mọi vectơ khác không có $x_2 = 0$. Dùng định lý Courant và Fischer để tìm trị riêng ở giữa từ sự kiện này.
9. Cho $e_1, e_2, e_3$ là cơ sở chính tắc của $\mathbb{R}^3$. Hãy cho một cơ sở của không gian song đối ngẫu của $\mathbb{R}^3$, và nói nó liên hệ thế nào với cơ sở đối ngẫu.

## Giải tích thực

10. Cho $(Tf)(x) = \int_0^1 xy f(y) \, dy$ trên $C[0, 1]$ với chuẩn sup. Tìm chuẩn của $T$, và một hàm tại đó chuẩn này đạt được.
11. Cho $A$ là ma trận $2 \times 2$ có mọi phần tử bằng $1/4$. Chứng minh rằng $\|A\| = 1/2$ ứng với chuẩn Euclid và $A^2 = A/2$. Tính tổng chuỗi Neumann của $(I - A)^{-1}$, và so sánh $\|(I - A)^{-1}\|$ với cận $1/(1 - \|A\|)$.
12. Chứng minh rằng các hàm $x^n$ trên $[0, 1]$, với $n = 1, 2, 3, \ldots$, tạo thành một họ bị chặn nhưng không đồng liên tục. Tính đồng liên tục bị vi phạm tại điểm nào?
13. Hãy cho một tập con đóng của $[0, 1]$ không đâu trù mật và có vô hạn điểm. Vì sao nó không đâu trù mật?

## Tôpô

14. Giải thích vì sao $[0, 1]^{[0, 1]}$, với tôpô tích, là compact. Với $t \in [0, 1)$, cho $f_n(t)$ là chữ số nhị phân thứ $n$ của $t$, lấy từ khai triển không kết thúc bằng toàn chữ số 1, và đặt $f_n(1) = 0$. Chứng minh rằng không có dãy con nào của $(f_n)$ hội tụ. Vì sao điều này chứng minh rằng không gian đó không khả mêtric?
15. Giải thích vì sao $[0, 1]^{\mathbb{N}}$, với tôpô tích, là compact. Chứng minh rằng một dãy điểm của $[0, 1]^{\mathbb{N}}$ hội tụ đúng khi mỗi tọa độ hội tụ. Rồi giải thích một lập luận đường chéo tìm ra một dãy con hội tụ của mỗi dãy như thế nào.
