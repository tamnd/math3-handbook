---
title: Tóm tắt
source: content/P6-stochastic-calculus/03-ito-formula/summary.md
source_hash: "c7cc3091"
translator: agent
reviewed_by: ""
---

- Quy tắc dây chuyền không còn đúng dọc theo một quỹ đạo Brown: với $f \in C^2$, $f(B_t) = f(B_0) + \int_0^t f'(B_s) \, dB_s + \frac12 \int_0^t f''(B_s) \, ds$, vì tổng các bình phương số gia bằng thời gian đã trôi qua (@eq:itof-one, @ex:itof-exp).
- Quy tắc tích Itô: $X_t Y_t = X_0 Y_0 + \int_0^t X \, dY + \int_0^t Y \, dX + \langle X, Y \rangle_t$ với các semimartingale liên tục (@thm:itof-product).
- Công thức Itô: với các semimartingale liên tục $X = (X^1, \dots, X^d)$ nhận giá trị trong một tập mở $U$ và $f \in C^2(U)$, $f(X_t) = f(X_0) + \sum_i \int_0^t \partial_i f(X) \, dX^i + \frac12 \sum_{i, j} \int_0^t \partial_{ij} f(X) \, d\langle X^i, X^j \rangle$ (@thm:itof-ito). Chứng minh xử lý các đa thức trước, bằng quy tắc tích, rồi xấp xỉ $f$ cùng với các đạo hàm của nó bằng đa thức (@lem:itof-approx). Với chuyển động Brown trong $\mathbb{R}^d$, bảng là $dB^i \, dB^j = \delta_{ij} \, dt$ (@eq:itof-brownian).
- Với $f \in C^{1,2}$, công thức có thêm số hạng $\int_0^t \partial_t f(s, X_s) \, ds$ (@cor:itof-time). Quá trình $f(t, B_t)$ là một martingale địa phương liên tục khi và chỉ khi $\partial_t f + \frac12 \Delta f = 0$ (@prop:itof-heat), và $h(B)$ là một martingale địa phương liên tục khi $h$ điều hòa (@prop:itof-harmonic). Các đa thức không-thời gian $B_t$, $B_t^2 - t$, $B_t^3 - 3t B_t$ và $B_t^4 - 6t B_t^2 + 3t^2$ là các martingale (@ex:itof-space-time).
- Hàm mũ ngẫu nhiên $\mathcal{E}(X) = \exp(X - X_0 - \frac12 \langle X \rangle)$ là nghiệm duy nhất của $Z = 1 + \int Z \, dX$. Với một martingale địa phương liên tục, nó là một martingale địa phương dương và một siêu martingale, và là một martingale đúng khi trung bình của nó giữ nguyên bằng $1$ (@thm:itof-exponential). $\mathcal{E}(\theta B)$ là một martingale (@prop:itof-exp-bm), dù với $\theta = 1$ trung vị của nó tại $t = 4$ là $e^{-2} = 0.1353$.
- Các điểm là tập cực đối với chuyển động Brown trong $\mathbb{R}^d$, $d \ge 2$, và công thức cho hình vành khăn cho biết quỹ đạo thoát ra ở mặt cầu nào (@prop:itof-polar). Từ khoảng cách $1$ trong $\mathbb{R}^3$, quỹ đạo tới mặt cầu bán kính $1/2$ trước mặt cầu bán kính $4$ với xác suất $3/7 = 0.4286$ (@ex:itof-annulus).
- Quá trình Bessel $R = \lvert B \rvert$ thỏa mãn $dR = dW + \frac{d - 1}{2R} \, dt$, và quá trình Bessel bình phương $Z = R^2$ thỏa mãn $dZ = 2 \sqrt Z \, dW + d \, dt$ (@def:itof-bessel). Nghịch đảo của khoảng cách $1/\lvert B \rvert$ trong $\mathbb{R}^3$ là một martingale địa phương ngặt (@prop:itof-inverse-strict).
- Các trung bình được tính từ công thức Itô bằng một hệ thức truy hồi theo thời gian: $\mathbb{E} B_t^{2k} = (2k - 1)!! \, t^k$, nên $\mathbb{E} B_t^4 = 3t^2$ và $\mathbb{E} B_t^6 = 15 t^3$, $\mathbb{E} e^{\theta B_t} = e^{\theta^2 t/2}$, và $\mathbb{E} (\int_0^1 B \, dB)^2 = 1/2$ (@prop:itof-moments, @eq:itof-moment-recursion). Với $200000$ lần rút, $\mathbb{E} e^{B_1} = 1.6487$ được ước lượng là $1.6456$ (@ex:itof-sample-moments).

## Ký hiệu

| Ký hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $C^{1,2}$ | các hàm $f(t, x)$ có một đạo hàm liên tục theo $t$ và hai theo $x$ | @sec:itof-time |
| $\mathcal{E}(X)$ | hàm mũ ngẫu nhiên $\exp(X - X_0 - \frac12 \langle X \rangle)$ của một semimartingale liên tục $X$ | @sec:itof-exponential |
| $R_t$ | quá trình Bessel $\lvert B_t \rvert$ của một chuyển động Brown $B$ trong $\mathbb{R}^d$ | @sec:itof-bessel |
