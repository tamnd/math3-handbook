---
title: "Lời giải"
source: content/C1-numerical-analysis/03-interpolation/solutions.md
source_hash: "b51f7e51"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:itp-problem
1. $\det V = (1 - 0)(3 - 0)(3 - 1) = 6$.
2. $\ell_1(x) = \frac{(x - 0)(x - 3)}{(1 - 0)(1 - 3)} = -\frac{1}{2} x (x - 3)$, bằng $0$ tại $0$ và $3$, và bằng $1$ tại $1$.
3. Chính đa thức $q$ thuộc $\mathcal{P}_n$ và nhận các giá trị đã cho, và đa thức nội suy là duy nhất.
:::

::: answer chk:itp-barycentric
1. $\ell(x) = x^2 - 1$, $w_0 = -\frac{1}{2}$, $w_1 = \frac{1}{2}$. Mẫu số của dạng thứ hai là $1/(x^2 - 1)$ và tử số là $\bigl( f_1 (x + 1) - f_0 (x - 1) \bigr)/(2(x^2 - 1))$, nên $p(x) = \frac{1}{2} \bigl( f_0 (1 - x) + f_1 (1 + x) \bigr)$, chính là đường thẳng.
2. Khoảng $5n$ phép toán: $n + 1$ hiệu, $n + 1$ phép chia và hai tổng. Một nút mới $x_{n + 1}$ chia mỗi trọng số cũ $w_j$ cho $x_j - x_{n + 1}$ và cần thêm một trọng số mới, tức là $O(n)$ phép toán.
3. Các trọng số có mặt ở tử số và ở mẫu số, nên một thừa số chung triệt tiêu.
:::

::: answer chk:itp-newton
1. $f[1, 2] = -\frac{1}{2}$, $f[2, 4] = -\frac{1}{8}$, nên $f[1, 2, 4] = (-\frac{1}{8} + \frac{1}{2})/3 = \frac{1}{8}$.
2. $f[0, 1] = 1$, $f[1, 2] = 3$, $f[0, 1, 2] = 1$, nên $p(x) = 1 + x + x(x - 1) = 1 + x^2$.
3. Nó bằng $0$: đa thức nội suy chính là $f$, và hệ số của $x^{n}$ trong $f$ bằng $0$.
:::

::: answer chk:itp-error
1. Ở đây $\lvert \ell(x) \rvert = \lvert (x - x_0)(x - x_1) \rvert \le h^2/4$, nên sai số không vượt quá $\lVert f'' \rVert_\infty h^2/8$.
2. Với $n = 2$, $h = \pi/4$ và $\lVert \sin''' \rVert_\infty = 1$, cận là $\frac{1}{3!} \cdot \frac{2! \, h^3}{4} = \frac{h^3}{12} \approx 0.040$.
3. Với $f \in \mathcal{P}_{n + 1}$ có hệ số cao nhất $c$, hiệu $f - p_n$ thuộc $\mathcal{P}_{n + 1}$, triệt tiêu tại các nút và có hệ số cao nhất $c$, nên nó bằng $c \, \ell$. Vì $f^{(n + 1)} = (n + 1)! \, c$, mọi $\xi$ đều thỏa mãn.
:::

::: answer chk:itp-runge
1. $\lambda_n(x) = \sum_j \lvert \ell_j(x) \rvert \ge \bigl\lvert \sum_j \ell_j(x) \bigr\rvert = 1$.
2. Các điểm là $1, 0, -1$ và các trọng số tỉ lệ với $\frac{1}{2}, -1, \frac{1}{2}$. Vậy $p(x) = \Bigl( \frac{f_0}{2(x - 1)} - \frac{f_1}{x} + \frac{f_2}{2(x + 1)} \Bigr) \Big/ \Bigl( \frac{1}{2(x - 1)} - \frac{1}{x} + \frac{1}{2(x + 1)} \Bigr)$.
3. Theo ví dụ Go, $\Lambda_{40} \approx 3.31$, nên thừa số $1 + \Lambda_{40}$ không vượt quá khoảng $4.3$.
:::

::: answer chk:itp-hermite
1. Theo @eq:itp-hermite-error với $f^{(4)} = 24$, ta có $x^4 - p(x) = x^2 (x - 1)^2$, nên $p(x) = 2x^3 - x^2$.
2. Sai số tại $\frac{1}{2}$ là $\frac{1}{16}$. Công thức cho $\frac{24}{4!} \ell(\frac{1}{2})^2 = \frac{1}{16}$, cùng giá trị đó, vì $f^{(4)}$ là hằng số.
3. Có $3(n + 1)$ điều kiện, và $p \in \mathcal{P}_{3n + 2}$.
:::

::: answer chk:itp-splines
1. Đường thẳng $s(x) = x$. Các vế phải $6(d_i - d_{i - 1})$ bằng $0$, nên mọi $M_i = 0$.
2. Có. Tại $x = 1$, cả hai mảnh có giá trị $1$, độ dốc $3$ và đạo hàm cấp hai $6$.
3. Spline tự nhiên có $s''(a) = 0 \ne f''(a)$, nên $s \ne f$.
:::

## Bài tập

::: hint exr:itp-three-forms
Các trọng số của các nút $0, 1, 2, 3$ là $-\frac{1}{6}, \frac{1}{2}, -\frac{1}{2}, \frac{1}{6}$.
:::

::: solution exr:itp-three-forms
1. $a_0 = 1$, và các hàng còn lại cho $a_1 + a_2 + a_3 = -1$, $2a_1 + 4a_2 + 8a_3 = 2$, $3a_1 + 9a_2 + 27a_3 = 3$. Vậy $p(x) = 1 - 5x + 5x^2 - x^3$.
2. Dạng Lagrange: $p(x) = -\frac{1}{6}(x - 1)(x - 2)(x - 3) - \frac{3}{2} x (x - 1)(x - 3) + \frac{2}{3} x (x - 1)(x - 2)$, vì $f_1 = 0$. Dạng Newton: bảng có các tỉ sai phân cấp một $-1, 3, 1$, rồi $2, -1$, rồi $-1$, nên $p(x) = 1 - x + 2x(x - 1) - x(x - 1)(x - 2)$.
3. Cả ba dạng cho $p(1.5) = 1.375$: ví dụ $1 - 1.5 + 1.5 + 0.375$ ở dạng Newton.
:::

::: hint exr:itp-weights-three
$w_j = 1/\prod_{k \ne j} (x_j - x_k)$.
:::

::: solution exr:itp-weights-three
1. $w_0 = 1/((-1)(-3)) = \frac{1}{3}$, $w_1 = 1/((1)(-2)) = -\frac{1}{2}$, $w_2 = 1/((3)(2)) = \frac{1}{6}$.
2. Tại $x = 1$, các số hạng $w_j/(1 - x_j)$ là $\frac{1}{6}, -\frac{1}{2}, -\frac{1}{6}$. Tử số là $\frac{3}{6} - \frac{1}{2} - \frac{3}{6} = -\frac{1}{2}$ và mẫu số là $-\frac{1}{2}$, nên $p(1) = 1$.
3. $p(x) = 1 + bx + cx^2$ với $-b + c = 2$ và $2b + 4c = 2$ cho $p(x) = x^2 - x + 1$, và $p(1) = 1$.
:::

::: hint exr:itp-table-power
Với phần 3, chứng minh $f[j, \dots, j + k] = 2^{j}/k!$ bằng quy nạp theo $k$.
:::

::: solution exr:itp-table-power
1. Các cột là $1, 2, 4, 8$; rồi $1, 2, 4$; rồi $\frac{1}{2}, 1$; rồi $\frac{1}{6}$.
2. $p(1.5) = 1 + 1.5 + \frac{1}{2} \cdot 1.5 \cdot 0.5 + \frac{1}{6} \cdot 1.5 \cdot 0.5 \cdot (-0.5) = 2.8125$, so với $\sqrt{8} = 2.8284$.
3. Với $k = 0$, nó bằng $2^{j}$. Theo @eq:itp-divided-rec, $f[j, \dots, j + k] = \bigl( 2^{j + 1} - 2^{j} \bigr)/((k - 1)! \, k) = 2^{j}/k!$. Lấy $j = 0$.
:::

::: hint exr:itp-lebesgue-small
Với ba điểm, $\lambda_2$ là hàm chẵn, nên xét $[0, 1]$, nơi chỉ $\ell_0$ đổi dấu.
:::

::: solution exr:itp-lebesgue-small
1. $\ell_0 = (b - x)/(b - a)$ và $\ell_1 = (x - a)/(b - a)$ không âm trên $[a, b]$ và có tổng bằng $1$.
2. $\ell_0 = \frac{1}{2} x (x - 1)$, $\ell_1 = 1 - x^2$, $\ell_2 = \frac{1}{2} x (x + 1)$. Trên $[0, 1]$, $\lambda_2(x) = \frac{1}{2} x(1 - x) + 1 - x^2 + \frac{1}{2} x (x + 1) = 1 + x - x^2$. Theo tính đối xứng, $\lambda_2(x) = 1 + \lvert x \rvert - x^2$, với giá trị lớn nhất $\frac{5}{4}$ tại $x = \pm \frac{1}{2}$.
:::

::: hint exr:itp-vandermonde-columns
Sau các phép biến đổi, cột $j \ge 1$ của hàng $i$ chứa $x_i^{j - 1}(x_i - x_0)$.
:::

::: solution exr:itp-vandermonde-columns
Đi từ phải sang trái, cột $j - 1$ vẫn chưa thay đổi khi cột $j$ dùng nó, và các phép biến đổi không làm thay đổi định thức. Hàng $0$ trở thành $(1, 0, \dots, 0)$, nên định thức bằng định thức của các hàng $i = 1, \dots, n$ với các phần tử $x_i^{j - 1}(x_i - x_0)$, $j = 1, \dots, n$. Đưa thừa số $x_i - x_0$ ra khỏi mỗi hàng. Phần còn lại là định thức Vandermonde của $x_1, \dots, x_n$, nên $\det V = \prod_{i \ge 1} (x_i - x_0) \det V(x_1, \dots, x_n)$, và quy nạp cho công thức tích.
:::

::: hint exr:itp-sin-five
$\lvert \sin^{(5)} \rvert = \lvert \cos \rvert \le 1$. So sánh $n! / 4 = 6$ với giá trị lớn nhất của $\lvert t (t - 1)(t - 2)(t - 3)(t - 4) \rvert$ trên $[0, 4]$.
:::

::: solution exr:itp-sin-five
1. Với $n = 4$ và $h = \pi/8$, cận là $\frac{1}{5!} \cdot \frac{4! \, h^5}{4} = \frac{h^5}{20} \approx 4.7 \cdot 10^{-4}$.
2. Giá trị lớn nhất của $\lvert t (t - 1) \cdots (t - 4) \rvert$ trên $[0, 4]$ là khoảng $3.63$, không phải $6$, nên độ lớn thật của $\lvert \ell \rvert$ cho $3.63 h^5/120 \approx 2.8 \cdot 10^{-4}$. Phần chênh lệch còn lại đến từ $\lvert \cos \xi \rvert < 1$.
:::

::: hint exr:itp-powers
Đa thức nội suy của một đa thức bậc không quá $n$ chính là đa thức đó.
:::

::: solution exr:itp-powers
1. Đa thức nội suy của $x^{m}$, $m \le n$, là $x^{m}$, và hệ số của $x^{n}$ trong nó bằng $1$ khi $m = n$ và bằng $0$ khi $m < n$.
2. Vì $\ell(x) = x^{n + 1} - (x_0 + \dots + x_n) x^{n} + \dots$, đa thức $q = x^{n + 1} - \ell$ thuộc $\mathcal{P}_n$ với $q(x_i) = x_i^{n + 1}$. Vậy $q$ là đa thức nội suy, và hệ số của $x^{n}$ trong nó là $x_0 + \dots + x_n$.
:::

::: hint exr:itp-cheb-first
$T_{n + 1}$ có hệ số cao nhất $2^{n}$, và $T_{n + 1}'(\cos \theta) = (n + 1) \sin((n + 1)\theta)/\sin \theta$.
:::

::: solution exr:itp-cheb-first
1. $T_{n + 1}(\cos \theta) = \cos (n + 1) \theta$ triệt tiêu tại $n + 1$ điểm phân biệt $x_j$, và hệ số cao nhất của nó là $2^{n}$, nên $\ell = 2^{-n} T_{n + 1}$, và $\lvert T_{n + 1} \rvert \le 1$ trên $[-1, 1]$.
2. $\ell'(x_j) = 2^{-n} (n + 1) \sin((n + 1)\theta_j)/\sin \theta_j$ và $\sin((2j + 1)\pi/2) = (-1)^{j}$. Vậy $w_j = 1/\ell'(x_j) = \frac{2^{n}}{n + 1} (-1)^{j} \sin \theta_j$.
:::

::: hint exr:itp-spline-three
Theo tính đối xứng, $s(x) = s(2 - x)$; ẩn duy nhất là $M_1$.
:::

::: solution exr:itp-spline-three
1. Ở đây $h = 1$, $d_0 = 1$, $d_1 = -1$, và @eq:itp-spline-system trở thành $4 M_1 = -12$, nên $M_1 = -3$. Theo @eq:itp-spline-piece, $s(x) = \frac{1}{2}(3x - x^3)$ trên $[0, 1]$ và $s(x) = s(2 - x)$ trên $[1, 2]$.
2. $s'' = -3x$ trên $[0, 1]$, nên $\int_0^2 s''^2 = 2 \int_0^1 9 x^2 \, dx = 6$. Đa thức bậc hai là $2x - x^2$ với đạo hàm cấp hai bằng $-2$, và $\int_0^2 4 \, dx = 8 > 6$.
:::

::: hint exr:itp-hermite-recip
Bảng trên $0, 0, 1, 1$ bắt đầu bằng $f[0, 0] = -1$, $f[0, 1] = -\frac{1}{2}$, $f[1, 1] = -\frac{1}{4}$.
:::

::: solution exr:itp-hermite-recip
1. Cột tiếp theo là $\frac{1}{2}, \frac{1}{4}$ và phần tử cuối là $-\frac{1}{4}$, nên $p(x) = 1 - x + \frac{1}{2} x^2 - \frac{1}{4} x^2 (x - 1)$.
2. $p(\frac{1}{2}) = \frac{21}{32}$ và $f(\frac{1}{2}) = \frac{2}{3}$, nên sai số là $\frac{1}{96}$. Với $f^{(4)}(x) = 24 (1 + x)^{-5}$ và $\ell(\frac{1}{2})^2 = \frac{1}{16}$, @eq:itp-hermite-error cho $(1 + \xi)^{-5}/16$, nằm giữa $\frac{1}{512}$ và $\frac{1}{16}$.
3. $(1 + \xi)^{-5} = \frac{1}{6}$, nên $\xi = 6^{1/5} - 1 \approx 0.431$.
:::

::: hint exr:itp-abs-rate
Với $n$ chẵn, điểm $0$ là một nút, nên lấy mẫu dày trong hai khoảng kề $0$. Khớp một đường thẳng cho $\log$ sai số theo $\log n$.
:::

::: solution exr:itp-abs-rate
1. Các tích $n \lVert f - p_n \rVert_\infty$ là $0.59688$, $0.59692$, $0.59693$ với $n = 100, 200, 500$ và $0.59693$ với $n = 1000$. Vậy $\alpha = 1$ và $C \approx 0.597$.
2. Sai số lớn nhất trong các khoảng kề $0$, tại khoảng $0.4$ độ dài khoảng. Xa $0$, hàm là giải tích, và sai số ở đó nhỏ hơn nhiều. Điểm gãy tại $0$ giới hạn tốc độ ở $1/n$.
:::

::: hint exr:itp-holladay-clamped
Làm theo chứng minh của @thm:itp-holladay. Lần này thừa số nào của số hạng biên triệt tiêu?
:::

::: solution exr:itp-holladay-clamped
Đặt $e = g - s$. Như trong chứng minh của @thm:itp-holladay, chỉ cần chứng minh $\int_a^b s'' e'' = 0$. Tích phân từng phần cho $\bigl[ s'' e' \bigr]_a^b - \sum_i c_i \bigl( e(x_{i + 1}) - e(x_i) \bigr)$. Lúc này $e'(a) = e'(b) = 0$ vì $g$ và $s$ có cùng độ dốc ở hai đầu, và $e(x_i) = 0$. Dấu bằng buộc $e'' = 0$, nên $e$ là hàm tuyến tính và triệt tiêu tại các nút; do đó $e = 0$.
:::

::: hint exr:itp-lebesgue-lower
Lấy $h = 1$. Khi đó $\lvert \ell'(x_j) \rvert = j! \, (n - j)!$, và $\lvert \ell(\frac{1}{2}) \rvert = (2n)!/(2 \cdot 4^{n} \, n!)$.
:::

::: solution exr:itp-lebesgue-lower
Hằng số $\Lambda_n$ không đổi qua phép biến đổi $x \mapsto a + hx$, nên lấy $h = 1$. Trước hết $\lvert \ell(\frac{1}{2}) \rvert = \frac{1}{2} \prod_{k = 1}^{n} \frac{2k - 1}{2} = (2n)!/(2 \cdot 4^{n} \, n!)$. Theo @eq:itp-lj-from-ell, $\lvert \ell_j(\frac{1}{2}) \rvert = \lvert \ell(\frac{1}{2}) \rvert / (\lvert \frac{1}{2} - j \rvert \, j! \, (n - j)!)$, và $\lvert \frac{1}{2} - j \rvert \le n$. Lấy tổng với $\sum_j \frac{1}{j! (n - j)!} = \frac{2^{n}}{n!}$ ta được
$$ \Lambda_n \ge \lambda_n(\tfrac{1}{2}) \ge \binom{2n}{n} \frac{2^{n}}{2n \cdot 4^{n}} \ge \frac{2^{n}}{2n (2n + 1)} \ge \frac{2^{n}}{8 n^2} . $$
:::

::: hint exr:itp-derivative-node
Viết $f(x) - p_n(x) = f[x_0, \dots, x_n, x] \, \ell(x)$ với $x$ không phải là nút, chia cho $x - x_k$ và cho $x \to x_k$.
:::

::: solution exr:itp-derivative-node
Vì $f(x_k) = p_n(x_k)$, ta có $f'(x_k) - p_n'(x_k) = \lim_{x \to x_k} (f(x) - p_n(x))/(x - x_k)$. Theo chứng minh của @thm:itp-error, $f(x) - p_n(x) = g(x) \, \ell(x)$ với $g(x) = f^{(n + 1)}(\xi_x)/(n + 1)!$ cho một $\xi_x \in [a, b]$ nào đó. Ngoài ra $\ell(x)/(x - x_k) \to \ell'(x_k) \ne 0$. Vậy $g(x)$ có một giới hạn $L$, và $L$ nằm giữa giá trị nhỏ nhất và giá trị lớn nhất của $f^{(n + 1)}/(n + 1)!$ trên $[a, b]$. Theo định lý giá trị trung gian, $L = f^{(n + 1)}(\xi)/(n + 1)!$ với một $\xi \in [a, b]$ nào đó.
:::

::: hint exr:itp-clamped-system
Các hàng đầu mút có $2h_0 > h_0$ và $2h_{n - 1} > h_{n - 1}$. Với phần 2, dùng tính duy nhất.
:::

::: solution exr:itp-clamped-system
1. Ở hàng đầu tiên, phần tử đường chéo $2h_0$ lớn hơn $h_0$, ở hàng cuối, $2h_{n - 1}$ lớn hơn $h_{n - 1}$, và các hàng bên trong là các hàng của @prop:itp-spline-system. Lập luận với $\lvert M_i \rvert$ lớn nhất trong chứng minh đó cho thấy ma trận khả nghịch, nên các $M_i$ và spline tồn tại và duy nhất.
2. Một đa thức bậc ba $f$ thuộc $C^2$, là một đa thức bậc ba trên mỗi mảnh, nhận các giá trị $y_i$ và có độ dốc $\alpha, \beta$ ở hai đầu. Vậy nó là một spline có ràng buộc đầu mút cho dữ liệu, và theo phần 1, nó là $s$.
:::
