---
title: "Bạn đã sẵn sàng chưa?"
source: content/G16-symplectic-geometry/00-front/02-g16-are-you-ready.md
source_hash: "1bbba5c1"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách này dùng từ A2 Đại số tuyến tính nâng cao, G4 Đa tạp, G5 Tôpô đại số và C8 Cơ học cổ điển. Bài có 16 câu hỏi. Hãy làm với bút chì. Phần lớn mọi người cần khoảng 60 phút. Đáp án nằm ở cuối cuốn sách, trong @sec:g16-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 13 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn làm sai một câu, hãy đọc mục mà đáp án của câu đó nêu tên trước khi bạn tới chương của cuốn sách này cần đến nó. Câu 1 và 13 cần cho Chương 1. Câu 2 đến 5, 7, 10, 12 và 15 cần cho Chương 2, và Câu 11 cho Chương 3. Câu 6 và 9 cần cho Chương 5 và 6, và Câu 8 cho Chương 8. Câu 14 cần cho Chương 10 và 11, và Câu 16 cho Chương 4 và 12.

## Dạng thay phiên

1. Cho $\omega$ là dạng thay phiên trên $\mathbb{R}^4$ với $\omega(e_1, e_2) = 1$, $\omega(e_1, e_3) = 1$, $\omega(e_3, e_4) = 2$ và giá trị 0 trên các cặp $e_i, e_j$ khác với $i < j$. Hãy tìm một cơ sở $a_1, b_1, a_2, b_2$ với $\omega(a_i, b_i) = 1$ và giá trị 0 trên mọi cặp khác. Vì sao $\mathbb{R}^3$ không có dạng thay phiên nào không suy biến?

## Đa tạp, dòng và dạng vi phân

2. Hãy tìm dòng của trường $x^2 \frac{\partial}{\partial x}$ trên $\mathbb{R}$. Trường này có đầy đủ không? Hãy nêu một điều kiện cho một đa tạp để mọi trường trên nó đều đầy đủ.
3. Cho $\omega = dq \wedge dp$ trên $\mathbb{R}^2$, và cho $F(r, \theta) = (r \cos\theta, r \sin\theta)$. Hãy tính $F^* \omega$. Hãy tìm một $1$-dạng $\lambda$ với $\omega = -d\lambda$.
4. Cho $Z = \frac12 \left( q \frac{\partial}{\partial q} + p \frac{\partial}{\partial p} \right)$ và $\omega = dq \wedge dp$. Hãy tính $i_Z \omega$ và đạo hàm Lie $\mathcal{L}_Z \omega$. Dòng của $Z$ làm gì với diện tích?
5. $1$-dạng $\frac{q \, dp - p \, dq}{q^2 + p^2}$ trên $\mathbb{R}^2 \setminus \{0\}$ có đóng không? Nó có khớp không? Vì sao một dạng diện tích trên một mặt đóng không bao giờ khớp?
6. Cho $f \colon \mathbb{R}^4 \to \mathbb{R}$ là hàm $f(q_1, p_1, q_2, p_2) = q_1^2 + p_1^2 + 2 q_2^2 + 2 p_2^2$. Những số nào là giá trị chính quy? Với những $c$ nào thì $f^{-1}(c)$ là một đa tạp compact có ít nhất một điểm, và số chiều của nó là bao nhiêu? Ánh xạ $S^3 \to \mathbb{C}P^1$ gửi $(z_1, z_2)$ tới đường thẳng qua điểm này. Các thớ của nó là gì?
7. $2$-dạng $q \, dq \wedge dp$ trên $\mathbb{R}^2$ là đóng. Hãy tìm một nguyên hàm bằng 0 tại mỗi điểm của đường thẳng $p = 0$. Định lý nào cho một nguyên hàm của mỗi $2$-dạng đóng trên một hình cầu?
8. Cho $\theta = dz - p \, dq$ trên $\mathbb{R}^3$. Hãy tính $\theta \wedge d\theta$. Hãy tìm hai trường sinh ra các mặt phẳng $\ker \theta$, và tính móc Lie của chúng. Có mặt nào tiếp xúc với các mặt phẳng này tại mỗi điểm của nó không?
9. Đại số Lie của nhóm $U(n)$ là gì? Nhóm $U(n)$ tác động lên các ma trận Hermite cỡ $n \times n$ bởi $A \mapsto U A U^{-1}$. Với $n = 2$, hãy tìm quỹ đạo và nhóm con ổn định của ma trận có đường chéo $(1, 0)$.

## Cơ học

10. Cho $H(q, p) = \pi (q^2 + p^2)$. Hãy viết các phương trình Hamilton và giải chúng. Chu kỳ là bao nhiêu? Chuyển động có đi theo chiều kim đồng hồ không, khi $q$ hướng sang phải và $p$ hướng lên trên?
11. Móc Poisson là $\{f, g\} = \sum \left( \frac{\partial f}{\partial q_i} \frac{\partial g}{\partial p_i} - \frac{\partial f}{\partial p_i} \frac{\partial g}{\partial q_i} \right)$. Hãy tính $\{L_1, L_2\}$ với $L_1 = q_2 p_3 - q_3 p_2$ và $L_2 = q_3 p_1 - q_1 p_3$. Đẳng thức $\{f, H\} = 0$ nói gì về $f$ trên các nghiệm của $H$?
12. Những ánh xạ nào sau đây giữ nguyên $dq \wedge dp$? Các ánh xạ là $(2q, \frac{p}{2})$, $(p, -q)$, $(2q, 2p)$, và $\left( q^2, \frac{p}{2q} \right)$ trên tập $q > 0$.

## Tôpô

13. Vòng $t \mapsto (2t, 0)$ với $0 \le t \le 1$ trên xuyến $T^2 = \mathbb{R}^2 / \mathbb{Z}^2$ bắt đầu tại lớp của $(0, 0)$. Hãy nâng nó lên $\mathbb{R}^2$ với điểm đầu $(0, 0)$. Vòng này có co được không? Các phần tử của nhóm cơ bản của $T^2$ là gì?
14. Bậc của ánh xạ $z \mapsto z^3$ từ đường tròn vào chính nó là bao nhiêu? Bậc của ánh xạ xuyên tâm đối của $S^2$ là bao nhiêu? Một ánh xạ liên tục $S^2 \to S^2$ bỏ sót một điểm. Bậc của nó là bao nhiêu?
15. Cho $a$ và $b$ trong $H^2(S^2 \times S^2; \mathbb{R})$ là các lớp đến từ hai nhân tử. Hãy tính $(xa + yb)^2$ với $x$ và $y$ thực. Có lớp $c$ nào trong $H^2(S^4; \mathbb{R})$ với $c^2 \ne 0$ không?
16. Đặc trưng Euler của một mặt đóng định hướng được có giống $g$ là bao nhiêu? Hãy chứng minh rằng mỗi ánh xạ liên tục $S^2 \to S^2$ đồng luân với ánh xạ đồng nhất có một điểm bất động. Vì sao chứng minh không dùng được cho $T^2$, và ánh xạ nào cho thấy phát biểu cũng sai?
