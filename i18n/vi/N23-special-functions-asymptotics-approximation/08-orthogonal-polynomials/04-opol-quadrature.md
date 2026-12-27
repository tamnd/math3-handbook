---
title: "Cầu phương Gauss"
source: content/N23-special-functions-asymptotics-approximation/08-orthogonal-polynomials/04-opol-quadrature.md
source_hash: "8e0ad2b8"
translator: agent
reviewed_by: ""
---

## Quy tắc

Một quy tắc có $n$ nút thay một tích phân bằng một tổng hữu hạn, $\int f \, d\mu \approx \sum_{k=1}^n w_k f(x_k)$. Quy tắc này có $2n$ số tự do, là các nút và các trọng số. Vậy ta hy vọng rằng quy tắc có thể chính xác với $2n$ lũy thừa $1, x, \dots, x^{2n-1}$. Phép chia trong @sec:opol-opening cho thấy rằng điều đó làm được, và rằng các nút là các không điểm của $p_n$. Hàm Christoffel cho các trọng số.

::: theorem thm:opol-gauss (Quy tắc Gauss) {lean="none: Mathlib không có cầu phương Gauss"}
Cho $n \ge 1$, gọi $x_1 < \dots < x_n$ là các không điểm của $p_n$, và đặt $w_k = \lambda_n(x_k) > 0$.

1. Với mỗi đa thức $f$ bậc không vượt quá $2n - 1$
$$ \int f \, d\mu = \sum_{k=1}^n w_k \, f(x_k) . $$ {#eq:opol-gauss}
2. Không quy tắc nào với $n$ nút thực và các trọng số thực chính xác với mọi đa thức bậc không vượt quá $2n$. Ở đây các trọng số được phép âm.
3. Nếu một quy tắc với $n$ nút thực phân biệt chính xác với mọi đa thức bậc không vượt quá $2n - 1$ thì đó là quy tắc của phần 1.
:::

::: proof
*Phần 1.* Gọi $\ell_k$ là đa thức bậc $n - 1$ có $\ell_k(x_k) = 1$ và $\ell_k(x_j) = 0$ với $j \ne k$. Đặt $\omega_k = \int \ell_k \, d\mu$. Ta chia $f$ cho $p_n$. Khi đó $f = p_n \, g + r$, trong đó $g$ và $r$ là các đa thức bậc nhỏ hơn $n$. Vậy $\int p_n \, g \, d\mu = 0$ và $r = \sum_k r(x_k) \, \ell_k$, và
$$ \int f \, d\mu = \int r \, d\mu = \sum_{k=1}^n \omega_k \, r(x_k) = \sum_{k=1}^n \omega_k \, f(x_k) . $$
Còn phải tìm $\omega_k$. Đặt $f(t) = K_n(x_k, t) \, \ell_k(t)$. Bậc của đa thức này không vượt quá $2n - 2$. Theo @eq:opol-reproducing, tích phân của $f$ là $\ell_k(x_k) = 1$. Theo quy tắc, tích phân đó là $\omega_k \, K_n(x_k, x_k)$. Vậy $\omega_k = 1/K_n(x_k, x_k) = \lambda_n(x_k)$.

*Phần 2.* Gọi $y_1, \dots, y_n$ là các nút và đặt $f(x) = (x - y_1)^2 \cdots (x - y_n)^2$. Quy tắc cho giá trị 0. Tích phân dương, vì $f \ge 0$ chỉ triệt tiêu tại hữu hạn điểm của giá.

*Phần 3.* Gọi $y_k$ là các nút, $v_k$ là các trọng số, và đặt $q(x) = (x - y_1) \cdots (x - y_n)$. Với mỗi đa thức $g$ bậc nhỏ hơn $n$, ta có $\int q \, g \, d\mu = \sum v_k \, q(y_k) \, g(y_k) = 0$. Vậy $q$ trực giao với mọi đa thức bậc thấp hơn, và $q = p_n/\kappa_n$ như trong chứng minh tính duy nhất của @thm:opol-recurrence. Do đó các nút là các không điểm của $p_n$, và các đa thức $\ell_k$ cho $v_k = \omega_k$.
:::

Đây là **quy tắc Gauss của một độ đo** $\mu$ với $n$ nút. Với $f = 1$ ta thấy rằng các trọng số có tổng bằng $\mu(\mathbb{R})$. Từ @eq:opol-cd-diagonal, với $n - 1$ thay cho $n$, ta được công thức thứ hai cho các trọng số:
$$ w_k = \frac{1}{a_n \, p_n'(x_k) \, p_{n-1}(x_k)} . $$ {#eq:opol-weights}

Mọi trọng số đều dương. Điều này quan trọng trong thực hành. Nếu các giá trị $f(x_k)$ có sai số cỡ $\delta$ thì tổng có sai số không vượt quá $\delta \, \mu(\mathbb{R})$. Ta cũng thấy vì sao hàm Christoffel của hàm trọng Legendre gần với khoảng cách giữa các không điểm. Trong một quy tắc tốt cho $\int_{-1}^1 f \, dx$, mỗi nút đại diện cho một khoảng nhỏ quanh nút đó, và trọng số của nút xấp xỉ độ dài của khoảng này.

::: example ex:opol-five-nodes (Năm nút)
Với hàm trọng Legendre và $n = 5$, các nút và các trọng số là

| $k$ | $x_k$ | $w_k$ |
|---|---|---|
| 1, 5 | $\mp 0.906179845939$ | $0.236926885056$ |
| 2, 4 | $\mp 0.538469310106$ | $0.478628670499$ |
| 3 | $0$ | $0.568888888889$ |

Các trọng số có tổng bằng 2. Với $f(x) = e^x$, quy tắc cho sai số $8.2 \cdot 10^{-10}$. Thêm hai nút so với @sec:opol-opening làm cho sai số nhỏ đi khoảng 80000 lần.
:::

Một quy tắc Gauss gắn với một độ đo, và ta có thể tận dụng điều này. Nếu hàm dưới dấu tích phân có một thừa số khó xử lý và dương thì ta đưa thừa số này vào độ đo.

::: example ex:opol-singular (Một thừa số kỳ dị)
Đặt $I = \int_{-1}^1 \frac{\cos x}{\sqrt{1 - x^2}} \, dx = \pi J_0(1) = 2.40393943$. Hàm dưới dấu tích phân không bị chặn ở gần $\pm 1$. Quy tắc Legendre với 20 nút cho $2.3581$, nên chưa đúng đến hai chữ số sau dấu thập phân. Bây giờ ta lấy độ đo $\frac{dx}{\sqrt{1 - x^2}}$ và $f(x) = \cos x$. Các nút là các không điểm $\cos \frac{(2k-1)\pi}{2n}$ của $T_n$, và mọi trọng số đều bằng $\frac\pi n$ (@exr:opol-chebyshev-weights). Với $n = 3$, quy tắc cho
$$ \frac\pi3 \Big( 1 + 2\cos \frac{\sqrt3}{2} \Big) = 2.40407099 . $$
Bây giờ ba nút cho sai số $1.3 \cdot 10^{-4}$.
:::

## Sai số

Đối với một hàm trơn, có một công thức chính xác chứa một điểm chưa biết. Chứng minh so sánh $f$ với một đa thức có cùng các giá trị và cùng các đạo hàm tại các nút.

::: theorem thm:opol-gauss-error (Sai số của quy tắc Gauss) {lean="none: Mathlib không có cầu phương Gauss"}
Giả sử giá của $\mu$ chứa trong một khoảng bị chặn $[a, b]$, và $f \colon [a, b] \to \mathbb{R}$ có đạo hàm liên tục đến cấp $2n$. Khi đó tồn tại $\xi \in [a, b]$ sao cho
$$ \int f \, d\mu - \sum_{k=1}^n w_k \, f(x_k) = \frac{f^{(2n)}(\xi)}{(2n)! \; \kappa_n^2} . $$ {#eq:opol-gauss-error}
:::

::: proof
*Đa thức nội suy.* Có một đa thức $h$ bậc không vượt quá $2n - 1$ sao cho $h(x_k) = f(x_k)$ và $h'(x_k) = f'(x_k)$ với $k = 1, \dots, n$. Thật vậy, ta xét ánh xạ tuyến tính đưa mỗi đa thức $h$ bậc không vượt quá $2n - 1$ đến $2n$ số $h(x_k)$, $h'(x_k)$ của đa thức đó. Nếu mọi số này bằng 0 thì $h$ có $n$ không điểm kép, nên $h = 0$. Ánh xạ này là đơn ánh giữa hai không gian có số chiều $2n$, nên là toàn ánh.

*Số hạng dư.* Đặt $\pi_n = p_n/\kappa_n = (x - x_1) \cdots (x - x_n)$, và gọi $m$ và $M$ là giá trị nhỏ nhất và giá trị lớn nhất của $f^{(2n)}$ trên $[a, b]$. Ta chỉ ra rằng
$$ \frac{m}{(2n)!} \, \pi_n(x)^2 \le f(x) - h(x) \le \frac{M}{(2n)!} \, \pi_n(x)^2 \qquad (a \le x \le b) . $$ {#eq:opol-hermite-remainder}
Tại một nút, mọi số hạng đều bằng 0. Cho $x$ là một điểm khác, và chọn số $c$ sao cho $F = f - h - c \, \pi_n^2$ triệt tiêu tại $x$. Khi đó $F$ có $n + 1$ không điểm phân biệt. Theo định lý Rolle (@thm:rolle), $F'$ có $n$ không điểm nằm giữa các không điểm đó. Ngoài ra $F'(x_k) = 0$ tại $n$ nút. Vậy $F'$ có ít nhất $2n$ không điểm phân biệt trong $[a, b]$. Ta dùng định lý Rolle thêm $2n - 1$ lần nữa: $F^{(2n)}$ có một không điểm $\eta \in [a, b]$. Nhưng $F^{(2n)} = f^{(2n)} - c \, (2n)!$. Vậy $c = f^{(2n)}(\eta)/(2n)!$, và số này nằm giữa $\frac{m}{(2n)!}$ và $\frac{M}{(2n)!}$.

*Tích phân.* Quy tắc chính xác với $h$, nên $\int h \, d\mu = \sum w_k \, h(x_k) = \sum w_k \, f(x_k)$. Ngoài ra $\int \pi_n^2 \, d\mu = \kappa_n^{-2}$. Ta lấy tích phân của @eq:opol-hermite-remainder. Vế trái của @eq:opol-gauss-error, nhân với $(2n)! \, \kappa_n^2$, nằm giữa $m$ và $M$. Theo định lý giá trị trung gian (@thm:intermediate-value), đó là một giá trị của $f^{(2n)}$.
:::

::: example ex:opol-error-bound (Cận khi có năm nút)
Với hàm trọng Legendre, $\kappa_n = \sqrt{n + \frac12} \; \frac{(2n)!}{2^n n!^2}$. Khi $n = 5$, công thức này cho $\kappa_5^2 = 341.09$. Mọi đạo hàm của $f(x) = e^x$ nằm giữa $e^{-1}$ và $e$ trên $[-1, 1]$. Vậy tích phân trừ đi giá trị của quy tắc nằm giữa
$$ \frac{e^{-1}}{10! \; \kappa_5^2} = 2.97 \cdot 10^{-10} \qquad \text{và} \qquad \frac{e}{10! \; \kappa_5^2} = 2.20 \cdot 10^{-9} . $$
Giá trị đúng của hiệu này là $8.25 \cdot 10^{-10}$. Với $n = 3$, cũng công thức này cho các cận $2.34 \cdot 10^{-5}$ và $1.73 \cdot 10^{-4}$, và giá trị đúng là $6.55 \cdot 10^{-5}$.
:::

::: corollary cor:opol-gauss-convergence (Sự hội tụ) {lean="none: dựa trên thm:opol-gauss"}
Giả sử giá của $\mu$ chứa trong một khoảng bị chặn $[a, b]$, và $f \colon [a, b] \to \mathbb{C}$ liên tục. Khi đó các giá trị của quy tắc Gauss với $n$ nút hội tụ đến $\int f \, d\mu$ khi $n \to \infty$.
:::

::: proof
Chỉ cần xét hàm thực $f$. Cho $\varepsilon > 0$. Theo định lý Weierstrass (@thm:weierstrass-approximation), có một đa thức $p$ sao cho $|f - p| \le \varepsilon$ trên $[a, b]$. Lấy $n$ sao cho $2n - 1 \ge \deg p$. Khi đó quy tắc chính xác với $p$. Mọi nút nằm trong $[a, b]$. Các trọng số dương và có tổng $\mu(\mathbb{R})$, nên
$$ \Big| \int f \, d\mu - \sum_{k=1}^n w_k f(x_k) \Big| \le \int |f - p| \, d\mu + \sum_{k=1}^n w_k \, |p(x_k) - f(x_k)| \le 2 \varepsilon \, \mu(\mathbb{R}) . $$
:::

Chứng minh này cần các trọng số dương. Các quy tắc với $n$ nút cách đều và các trọng số $\int \ell_k \, dx$ có những trọng số âm khi $n$ lớn, và chúng không hội tụ đối với mọi hàm liên tục. Giả thiết rằng khoảng bị chặn cũng quan trọng. Trong @sec:opol-favard ta sẽ thấy hai độ đo khác nhau trên $(0, \infty)$ có cùng các quy tắc Gauss. Vậy các quy tắc này không thể hội tụ đến cả hai tích phân.

::: check chk:opol-quadrature
1. Vì sao quy tắc Gauss với $n$ nút tính chính xác tích phân của $p_j \, p_k$ khi $j, k \le n - 1$?
2. Có phải với mọi hàm $f$, quy tắc Gauss với $n + 1$ nút đều tốt hơn quy tắc với $n$ nút hay không? Hãy nêu một lý do hoặc một ví dụ.
3. Giả sử $f^{(2n)} > 0$ trên $[a, b]$. Giá trị của quy tắc quá nhỏ hay quá lớn?
:::
