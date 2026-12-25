---
title: "Bạn đã sẵn sàng chưa?"
source: content/N12-spectral-theory/00-front/02-n12-are-you-ready.md
source_hash: "d6053bba"
translator: agent
reviewed_by: ""
---

Bài kiểm tra này kiểm tra các kỹ năng mà cuốn sách dùng từ N8 Giải tích Fourier, và từ N6 và N7 trong bao đóng của cuốn sách. Bài có 15 câu hỏi. Hãy làm bằng bút chì, không dùng máy tính. Phần lớn mọi người cần khoảng 60 phút. Đáp án ở cuối sách, trong @sec:n12-answers, và mỗi đáp án nêu tên mục dạy kỹ năng đó.

Nếu bạn làm đúng từ 12 câu trở lên, hãy bắt đầu với Chương 1. Nếu bạn sai một câu, hãy đọc mục được nêu trong đáp án của câu đó, trước khi bạn đến chương cần kỹ năng đó trong cuốn sách này. Các câu 2, 4, 5, 7 và 13 cần từ Chương 1 trở đi, và các câu 6 và 15 cần từ Chương 2 trở đi. Các câu 1, 3, 8, 11 và 12 cần cho Chương 3, và các câu 10 và 14 cần cho Chương 4. Câu 9 cần cho Chương 9, vết trong câu 10 cần cho Chương 11, và cận phân tán trong câu 14 cần cho Chương 12.

## Độ đo và tích phân

1. Cho $\nu$ là độ đo trên $[0, 1]$ có hàm phân phối là hàm Cantor, và cho $\mu = \delta_{1/2} + \lambda + \nu$, với $\lambda$ là độ đo Lebesgue trên $[0, 1]$. Viết phân tích Lebesgue của $\mu$ đối với $\lambda$. Phần nào có một mật độ, và mật độ đó là gì?
2. Cho $g$ là một hàm thực đo được trên $\mathbb{R}$, và cho $f \in L^2(\mathbb{R})$. Chứng minh rằng $\int |e^{itg(x)} - 1|^2 \, |f(x)|^2 \, dx \to 0$ khi $t \to 0$. Bạn dùng định lý nào, và hàm nào là hàm trội?
3. Trên $C([0, 1])$ cho $\Lambda(\varphi) = \sum_{n \ge 1} 2^{-n}\varphi(1/n)$. Chứng minh rằng $\Lambda$ là một phiếm hàm tuyến tính dương. Độ đo $\mu$ nào cho $\Lambda(\varphi) = \int \varphi \, d\mu$, và $\mu([0, 1])$ bằng bao nhiêu?

## Giải tích hàm

4. Cho $D$ là tập các $a \in \ell^2$ với $\sum n^2|a_n|^2 < \infty$, và cho $Ta = (n a_n)$ trên $D$. Chứng minh rằng đồ thị của $T$ đóng trong $\ell^2 \times \ell^2$, và $T$ không bị chặn. Vì sao điều này không mâu thuẫn với định lý đồ thị đóng?
5. Trên $L^2(0, 1)$ cho $(Mf)(x) = xf(x)$. Tìm phổ của $M$, và chứng minh rằng $M$ không có trị riêng nào. Với $\lambda \in (0, 1)$, tìm các vectơ đơn vị $f_k$ với $\lVert (M - \lambda)f_k \rVert \to 0$.
6. Cho $T$ là một toán tử tự liên hợp bị chặn trên một không gian Hilbert, và cho $z = a + ib$ với $b \ne 0$. Chứng minh rằng $\lVert (T - z)x \rVert \ge |b|\,\lVert x \rVert$ với mọi $x$. Điều này cho gì về chuẩn của $(z - T)^{-1}$?
7. Trên $L^2(0, 1)$ cho $(Vf)(x) = \int_0^x f(y) \, dy$. Chứng minh rằng $V^n$ là toán tử tích phân với nhân $(x - y)^{n-1}/(n - 1)!$ khi $y < x$ và 0 khi $y > x$, và $\lVert V^n \rVert \le 1/(n - 1)!$. Tìm bán kính phổ và phổ của $V$. Số 0 có phải là một trị riêng không?
8. Trên $L^2(0, 1)$ cho $(Kf)(x) = \int_0^1 \min(x, y) f(y) \, dy$. Tìm các trị riêng và các hàm riêng chuẩn hóa của $K$.
9. Dùng hàm $f = 1$ trong thương Rayleigh của $K$ ở câu 8 để tìm một cận dưới cho trị riêng lớn nhất của $K$. So sánh nó với giá trị chính xác.
10. Với $K$ của câu 8, tính $\int_0^1\!\int_0^1 \min(x, y)^2 \, dx \, dy$ và $\int_0^1 \min(x, x) \, dx$. Chúng là những tổng nào của các trị riêng của $K$?
11. Cho $T$ là một toán tử tự liên hợp bị chặn với $\sigma(T) = [0, 1] \cup \{2\}$. Tìm $\lVert T^2 - 2T \rVert$. Chứng minh rằng có một hàm liên tục $g$ trên $\sigma(T)$ sao cho $g(T)$ là một phép chiếu, khác 0 và khác ánh xạ đồng nhất, giao hoán với $T$.
12. Với $M$ của câu 5 và một hàm liên tục $f$ trên $[0, 1]$, $f(M)$ là toán tử nào? Tìm $\sqrt{M}$ và $(M + 1)^{-1}$.

## Giải tích Fourier

13. Dùng biến đổi $\hat{f}(\xi) = \int f(x)\,e^{-2\pi i x\xi}\,dx$. Với $f$ trong không gian Schwartz của $\mathbb{R}$, chứng minh rằng $-f''$ có biến đổi $4\pi^2\xi^2\hat{f}$ và $\lVert f' \rVert_2^2 = \langle f, -f'' \rangle$. Với những $f \in L^2(\mathbb{R})$ nào thì $\xi^2\hat{f}$ thuộc $L^2(\mathbb{R})$?
14. Cho $u$ là nghiệm của $iu_t + u_{xx} = 0$ trên $\mathbb{R}$ với $u(\cdot, 0) = f$ trong không gian Schwartz. Viết $\hat{u}(\xi, t)$ theo $\hat{f}$, và chứng minh rằng $\lVert u(\cdot, t) \rVert_2 = \lVert f \rVert_2$ với mọi $t$. N8 cho cận nào cho $|u(x, t)|$ theo $\lVert f \rVert_1$?
15. Cho $h_0(x) = e^{-\pi x^2}$. Chứng minh rằng $h_0$ là biến đổi của chính nó, và $-h_0'' + 4\pi^2x^2h_0 = 2\pi h_0$.
