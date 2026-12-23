---
title: "Bạn đã sẵn sàng chưa?"
source: content/G12-lie-groups/00-front/02-g12-are-you-ready.md
source_hash: "810daee0"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ G4 Đa tạp, G5 Tôpô đại số, A9 Đại số Lie, N6 Độ đo và N7 Giải tích hàm. Bài có 16 câu hỏi. Hãy làm với một cây bút chì và không dùng máy tính. Phần lớn mọi người cần khoảng 70 phút. Đáp án ở cuối sách, trong @sec:g12-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 13 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục mà đáp án của nó nêu tên trước khi bạn đến chương của cuốn sách này cần nó. Các câu 1, 2 và 5 cùng dạng Killing trong câu 9 cần cho Chương 1, và câu 3 cho Chương 2. Các câu 4 và 8 cần cho Chương 3, và các câu 6 và 7 cùng các mặt trong câu 5 cho Chương 4. Các câu 13 và 14 cần cho Chương 5, tích tensor trong câu 9 cho Chương 6, và các câu 15 và 16 cho Chương 7. Các câu 10 và 11 cần cho Chương 8, và câu 12 cho Chương 9.

## Đa tạp và nhóm Lie

1. Mô tả các ma trận của đại số Lie của $SU(2)$, và tìm số chiều của nó. Chứng minh bằng một phép tính rằng $XY - YX$ nằm trong nó khi $X$ và $Y$ nằm trong nó. Số chiều của $SU(3)$ là bao nhiêu?
2. Cho $H = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix}$ và $N = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$. Tính $e^{sH}e^{tN}$ và $e^{sH + tN}$ với $s \ne 0$. Chúng có bằng nhau khi $s = t = 1$ không? Móc nào giải thích câu trả lời?
3. Tìm mọi đồng cấu trơn $F \colon U(1) \to U(1)$. Với mỗi đồng cấu, tìm số điểm của $F^{-1}(z)$ và bậc của $F$.
4. Nhóm $SU(3)$ tác động lên mặt cầu đơn vị $S^5$ của $\mathbb{C}^3$. Nhóm con nào giữ cố định $e_3$? Chứng minh rằng tác động là bắc cầu. Định lý về các không gian thuần nhất nói gì, và nó nói gì về các số chiều?
5. Trên $\mathbb{R}^3$ đặt $X = \partial_x - \frac{y}{2} \, \partial_z$, $Y = \partial_y + \frac{x}{2} \, \partial_z$ và $Z = \partial_z$. Tính $[X, Y]$ và $[X, Z]$. Có mặt nào qua gốc tọa độ tiếp xúc với $X$ và $Y$ tại mỗi điểm của nó không? Có mặt nào như vậy cho $X$ và $Z$ không?

## Nhóm cơ bản và phủ

6. Tìm các nhóm cơ bản của $S^1 \times S^3$ và của $\mathbb{R}P^3$, và phủ phổ dụng của mỗi không gian. Mỗi không gian trong hai không gian này có bao nhiêu phủ liên thông hai tờ, sai khác đẳng cấu?
7. Cho $p \colon S^3 \to \mathbb{R}P^3$ là phủ đồng nhất $x$ với $-x$. Có một ánh xạ liên tục $f \colon \mathbb{R}P^3 \to S^3$ nào mà $p \circ f$ là ánh xạ đồng nhất không? Có phải mỗi ánh xạ liên tục $S^2 \to \mathbb{R}P^3$ đều nâng được lên $S^3$ không?
8. Cho $f \colon S^1 \times S^1 \to S^1$ là ánh xạ $f(z, w) = z^2w^3$. Nó cảm sinh đồng cấu nào trên các nhóm cơ bản? Đồng cấu này có phải là toàn ánh không, và hạt nhân của nó là gì?

## Đại số Lie nửa đơn

9. Cho $h, e, f$ là cơ sở thông thường của $\mathfrak{sl}(2, \mathbb{C})$, với $[h, e] = 2e$, $[h, f] = -2f$ và $[e, f] = h$. Tính $\kappa(h, h)$ và $\kappa(e, f)$ với dạng Killing $\kappa$. Dạng $\kappa$ có dấu gì trên các bội thực của $ih$, và có dấu gì trên các bội thực của $e - f$? Tích tensor của các môđun bất khả quy có số chiều 2 và 3 tách ra thế nào?
10. Cho $\mathfrak{h}$ là đại số các ma trận đường chéo $\operatorname{diag}(a_1, a_2, a_3)$ có vết 0. Tìm các nghiệm của $\mathfrak{sl}(3, \mathbb{C})$ đối với $\mathfrak{h}$ và các không gian nghiệm của chúng. Phần tử nào của $\mathfrak{h}$ là đối nghiệm của $\alpha = a_1 - a_2$? Nghiệm $a_2 - a_3$ có giá trị nào trên phần tử đó?
11. Phép phản xạ $s_\alpha$ của nghiệm $\alpha = a_1 - a_2$ trong câu 10 tác động thế nào lên $\operatorname{diag}(a_1, a_2, a_3)$? Các phép phản xạ của mọi nghiệm sinh ra nhóm nào? Các nghiệm cắt mặt phẳng thực $a_1 + a_2 + a_3 = 0$ thành bao nhiêu buồng, và bao nhiêu phần tử của nhóm đưa một buồng đã cho đến một buồng khác đã cho?
12. Trọng cao nhất $\lambda$ của một môđun bất khả quy của $\mathfrak{sl}(3, \mathbb{C})$ có các giá trị $p$ và $q$ trên các đối nghiệm của $a_1 - a_2$ và $a_2 - a_3$. Tìm số chiều của môđun bằng công thức Weyl. Tính nó với $(p, q) = (1, 0)$, $(1, 1)$ và $(3, 0)$. Môđun thứ hai là môđun nào?

## Độ đo và toán tử compact

13. Với một tập Borel $A \subset (0, \infty)$ đặt $\mu(A) = \int_A dx/x$. Chứng minh rằng $\mu(cA) = \mu(A)$ với mỗi $c > 0$. Giá trị $\mu([a, b])$ là gì? Một độ đo như vậy có tên là gì?
14. Cho $f$ và $g$ là các hàm liên tục có giá compact trên $(0, \infty)$. Chứng minh rằng
$$ \int_0^\infty \int_0^\infty f(xy) \, g(y) \, \frac{dx}{x} \, \frac{dy}{y} = \int_0^\infty f(x) \, \frac{dx}{x} \int_0^\infty g(y) \, \frac{dy}{y} , $$
và thứ tự của hai tích phân ở vế trái không quan trọng. Bạn dùng định lý nào?
15. Trên $L^2(0, 2\pi)$ đặt $(Kf)(s) = \frac{1}{2\pi}\int_0^{2\pi} (1 + 2\cos(s - t)) f(t) \, dt$. Vì sao $K$ compact và tự liên hợp? Tìm mọi trị riêng của nó và số chiều của các không gian riêng ứng với các trị riêng khác 0.
16. Cho $T$ là một toán tử compact tự liên hợp trên một không gian Hilbert và cho $E$ là không gian riêng của nó ứng với một trị riêng $\lambda \ne 0$. Vì sao $E$ hữu hạn chiều? Cho $S$ là một toán tử bị chặn với $ST = TS$. Chứng minh rằng $S(E) \subseteq E$.
