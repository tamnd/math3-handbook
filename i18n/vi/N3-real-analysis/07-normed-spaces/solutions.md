---
title: Lời giải
source: content/N3-real-analysis/07-normed-spaces/solutions.md
source_hash: "68dc1660"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:nsp-normed
1. Hàm $x - x^2$ không nhỏ hơn $0$ trên $[0, 1]$, với giá trị lớn nhất $\tfrac14$ tại $x = \tfrac12$. Vậy $\lVert f \rVert_\infty = \tfrac14$ và $\lVert f \rVert_1 = \tfrac12 - \tfrac13 = \tfrac16$.
2. Hàm thứ nhất không phải là một chuẩn, vì $\lVert (0, 1) \rVert = 0$. Hàm thứ hai là một chuẩn: nó bằng $0$ chỉ khi $x_1 = x_2 = 0$, nó thuần nhất, và bất đẳng thức tam giác đúng với từng số hạng.
3. Các dãy $x^{(n)} = (1, \tfrac12, \dots, \tfrac1n, 0, 0, \dots)$ nằm trong $c_{00}$, và $\lVert x^{(n)} - x \rVert_\infty = \tfrac{1}{n+1}$ với $x = (1/k)$. Vậy $x^{(n)} \to x$ trong $\ell^\infty$, và $x$ không nằm trong $c_{00}$. Theo @thm:mtop-closure-limits, $x$ nằm trong bao đóng của $c_{00}$, nên $c_{00}$ không đóng.
:::

::: answer chk:nsp-uniform
1. Với $x > 0$, đạo hàm $(1 - n x^2)/(1 + n x^2)^2$ triệt tiêu tại $x = 1/\sqrt n$, và $f_n$ là hàm lẻ. Vậy $\lVert f_n \rVert_\infty = f_n(1/\sqrt n) = 1/(2\sqrt n) \to 0$, và $f_n \to 0$ đều trên $\mathbb{R}$.
2. Dãy hội tụ đều tới $\gamma(t) = (t, 0)$, vì $d_2(\gamma_n(t), \gamma(t)) = |\sin nt|/n \le 1/n$.
3. Không. Với $m \ne n$, cái bướu $f_n$ có giá trị $1$ tại $n + \tfrac12$, nơi $f_m$ bằng $0$. Vậy $\sup |f_n - f_m| = 1$.
:::

::: answer chk:nsp-banach
1. Có. Nếu $f_n(0) = 0$ và $f_n \to f$ đều thì $f(0) = 0$. Vậy tập này là một không gian con đóng của không gian Banach $C[0, 1]$. Tập thứ hai không phải là một không gian con: nó không chứa $0$.
2. Trên $[-1, 1]$, $|x^k/k^2| \le 1/k^2 = M_k$, và $\sum M_k$ hội tụ. Cận phần dư cho $\lVert f - s_{10} \rVert_\infty \le \sum_{k > 10} 1/k^2 < \int_{10}^\infty dx/x^2 = \tfrac{1}{10}$. Phần dư bằng $\pi^2/6 - \sum_{k \le 10} 1/k^2 \approx 0.0952$, đạt được tại $x = 1$.
3. Có. Các chuẩn $\lVert x_k \rVert_1 = 2^{-k}$ có tổng hữu hạn, và $\ell^1$ đầy đủ. Tổng riêng $s_n = (\tfrac12, \dots, 2^{-n}, 0, \dots)$ có khoảng cách $\sum_{k > n} 2^{-k} = 2^{-n}$ tới $(2^{-k})$. Vậy tổng là dãy $(\tfrac12, \tfrac14, \tfrac18, \dots)$.
:::

::: answer chk:nsp-limits
1. Trong $C[0, 1]$, $\lVert x^n/n \rVert_\infty = 1/n \to 0$. Trong $C^1[0, 1]$, dãy không hội tụ. Một giới hạn $h$ đối với $\lVert \cdot \rVert_{C^1}$ cũng là một giới hạn đều, nên $h = 0$. Nhưng $\lVert x^n/n \rVert_{C^1} \ge \lVert x^{n-1} \rVert_\infty = 1$.
2. Tại $x = 1$ giá trị bằng $0$, và với $x < 1$ thì $n x^n \to 0$. Vậy giới hạn là $0$. Đạo hàm triệt tiêu tại $x = n/(n + 1)$, và $\lVert f_n \rVert_\infty = \big( n/(n + 1) \big)^{n+1} \to 1/e$. Sự hội tụ không đều. Tuy vậy, $\int_0^1 f_n = n/\big( (n + 1)(n + 2) \big) \to 0$. Hội tụ đều là đủ cho giới hạn của các tích phân, nhưng không cần thiết.
3. Lưới là $0, \tfrac12, 1$, với các giá trị $0, \tfrac14, 0$. Vậy $m = \tfrac14$. Cả hai ô đều cho $(0 + \tfrac14 + \tfrac12)/2 = \tfrac38$, nên $M = \tfrac38$. Giá trị đúng là $\tfrac14$, và $M - m = \tfrac18 \le Lh/2 = \tfrac14$.
:::

::: answer chk:nsp-operators
1. Các tổng hàng là $3$ và $4$, nên chuẩn bằng $4$. Vectơ $(1, 1)$ cho $|3 + 1| = 4$ ở hàng thứ hai.
2. Với chuẩn sup, ánh xạ không bị chặn: $f_n(x) = \sin(nx)$ có $\lVert f_n \rVert_\infty \le 1$ và $f_n'(0) = n$. Với $\lVert \cdot \rVert_{C^1}$, ánh xạ bị chặn, vì $|f'(0)| \le \lVert f' \rVert_\infty \le \lVert f \rVert_{C^1}$.
3. Ở đây $T1 = x/2$ và $Tx = x \int_0^1 y^2 \, dy = x/3$. Vậy $T^k 1 = (x/2)(1/3)^{k-1}$ với $k \ge 1$. Theo @sec:nsp-operators, $\lVert T \rVert = \tfrac12$, nên $\lVert T^k \rVert \le 2^{-k}$. Chuỗi $\sum_k T^k$ hội tụ tuyệt đối trong không gian Banach $L(C[0, 1])$, nên nó hội tụ theo @thm:nsp-absolute-series.
:::

::: answer chk:nsp-finite-dim
1. Các hằng số tốt nhất là $a = \tfrac13$ và $b = 1$. Vectơ $(1, 1, 1)$ cho dấu bằng ở vế trái, và $(1, 0, 0)$ cho dấu bằng ở vế phải.
2. Có. Không gian này có cơ sở $1, x, x^2$, nên nó hữu hạn chiều, và @cor:nsp-finite-dim áp dụng được.
3. Lấy $x = e_1 = (1, 0, 0, \dots)$. Với $y \in Y$, số hạng đầu của $x - y$ bằng $1$, nên $\lVert x - y \rVert_\infty \ge 1$.
:::

## Bài tập

::: solution exr:nsp-norms-practice
1. Với $f(x) = x^3 - x$: $|f|$ có giá trị lớn nhất $2/(3\sqrt3) \approx 0.385$ tại $x = 1/\sqrt3$, và $\lVert f \rVert_1 = \int_0^1 (x - x^3) \, dx = \tfrac14$. Đạo hàm $3x^2 - 1$ có sup bằng $2$, nên $\lVert f \rVert_{C^1} = 2 + 2/(3\sqrt3)$. Với $f(x) = \sin(\pi x)$: $\lVert f \rVert_\infty = 1$, $\lVert f \rVert_1 = 2/\pi$, và $\lVert f \rVert_{C^1} = 1 + \pi$.
2. $\lVert x \rVert_1 = 1$, $\lVert x \rVert_2 = (\sum 4^{-k})^{1/2} = 1/\sqrt3$ và $\lVert x \rVert_\infty = \tfrac12$.
3. Dãy nằm trong $\ell^1$ khi $p > 1$, trong $\ell^2$ khi $p > \tfrac12$, trong $\ell^\infty$ khi $p \ge 0$ và trong $c_0$ khi $p > 0$.
:::

::: solution exr:nsp-uniform-or-not
1. Giới hạn là $0$. Trên $[0, 1]$, $\sup |x/n| = 1/n$, và sự hội tụ là đều. Trên $\mathbb{R}$, sup là vô hạn, và sự hội tụ không đều.
2. Giới hạn là $0$. Giá trị tại $x = 1/n$ bằng $\tfrac12$, nên sự hội tụ không đều trên $[0, 1]$. Trên $[1, 2]$, $f_n(x) \le nx/(n^2 x^2) \le 1/n$, và sự hội tụ là đều.
3. Giới hạn là $|x|$, và $0 \le f_n(x) - |x| \le 1/n$ như trong chứng minh của @prop:nsp-derivative-limit. Sự hội tụ là đều.
4. Giới hạn là đường tròn $(\cos t, \sin t)$, và khoảng cách bằng $1/n$ tại mỗi $t$. Sự hội tụ là đều.
:::

::: solution exr:nsp-matrix-norms
1. Các tổng hàng là $3$ và $4$, nên $\lVert A \rVert = 4$.
2. Với $\lVert x \rVert_1 \le 1$, $\lVert Ax \rVert_1 \le \sum_i \sum_j |a_{ij}| |x_j| = \sum_j |x_j| \sum_i |a_{ij}|$, và số này không vượt quá tổng cột lớn nhất. Vectơ đơn vị $e_j$ của một cột có tổng lớn nhất cho dấu bằng. Ở đây các tổng cột là $3$ và $4$, nên $\lVert A \rVert = 4$.
3. Ma trận $A^2$ có các hàng $(3, -5)$ và $(5, 8)$. Tổng hàng lớn nhất và tổng cột lớn nhất của nó đều bằng $13$, và $13 \le 16 = \lVert A \rVert^2$.
:::

::: solution exr:nsp-integral-operator-norm
1. Với $f = 1$, $Tf(x) = \int_a^b k(x, y) \, dy$, nên $\lVert T1 \rVert_\infty$ bằng cận của @sec:nsp-operators. Cận này không vượt quá $\lVert T \rVert$, và $\lVert T \rVert$ không vượt quá cận này.
2. Ở đây $\int_0^1 |x - y| \, dy = \tfrac12 (x^2 + (1 - x)^2)$, có giá trị lớn nhất $\tfrac12$ tại $x = 0$ và $x = 1$. Hàm $f = -1$ cho $Tf(0) = \int_0^1 y \, dy = \tfrac12$. Vậy $\lVert T \rVert = \tfrac12$.
3. Hàm $f_\varepsilon$ liên tục với $|f_\varepsilon| \le 1$. Vì $k^2/(|k| + \varepsilon) = |k| - \varepsilon |k|/(|k| + \varepsilon) \ge |k| - \varepsilon$,
$$ Tf_\varepsilon(x_0) = \int_a^b \frac{k(x_0, y)^2}{|k(x_0, y)| + \varepsilon} \, dy \ge \int_a^b |k(x_0, y)| \, dy - \varepsilon (b - a) . $$
Vậy $\lVert T \rVert$ không nhỏ hơn cận trừ đi $\varepsilon (b - a)$, với mỗi $\varepsilon > 0$.
:::

::: solution exr:nsp-c0-closed
1. Tổng và bội của các dãy dần tới $0$ cũng dần tới $0$, nên $c_0$ là một không gian con. Cho $x^{(n)} \in c_0$ dần tới $x$ trong $\ell^\infty$, và cho $\varepsilon > 0$. Lấy $n$ với $\lVert x^{(n)} - x \rVert_\infty < \varepsilon/2$, và $K$ với $|x^{(n)}_k| < \varepsilon/2$ khi $k \ge K$. Khi đó $|x_k| < \varepsilon$ khi $k \ge K$, nên $x \in c_0$. Theo @thm:cmpl-closed-subspace và @thm:nsp-ck-banach, $c_0$ là một không gian Banach.
2. Cho $x \in c_0$, và cho $x^{(n)}$ giữ lại $n$ số hạng đầu của $x$ và thay các số hạng còn lại bằng $0$. Khi đó $\lVert x - x^{(n)} \rVert_\infty = \sup_{k > n} |x_k| \to 0$.
3. Theo phần 1 và phần 2, bao đóng của $c_{00}$ nằm trong $c_0$ và chứa $c_0$. Với $x \in c_0$, $|1 - x_k| \to 1$, nên $\lVert (1, 1, \dots) - x \rVert_\infty \ge 1$. Dãy $0$ cho khoảng cách $1$, nên khoảng cách bằng $1$.
:::

::: solution exr:nsp-dini-fails
1. $K$ không compact: $x^n$ trên $[0, 1)$ giảm tới giới hạn liên tục $0$, với sup bằng $1$.
2. Các $f_n$ không liên tục: trên $[0, 1]$, đặt $f_n = 1$ trên $(0, 1/n)$ và bằng $0$ ở những chỗ khác. Dãy giảm tới $0$, và mỗi $f_n$ có sup bằng $1$.
3. Không đơn điệu: trên $[0, 1]$, cho $f_n$ là hàm lều cao $1$ trên $[0, 2/n]$ với đỉnh tại $1/n$. Khi đó $f_n(0) = 0$, và $f_n(x) = 0$ khi $n > 2/x$. Vậy $f_n \to 0$ theo từng điểm, và mỗi $f_n$ có sup bằng $1$.
4. Giới hạn không liên tục: $x^n$ trên $[0, 1]$ giảm, và giới hạn của nó có bước nhảy tại $1$. Một giới hạn đều sẽ liên tục theo @thm:nsp-uniform-limit.
:::

::: solution exr:nsp-polynomials-incomplete
1. Các đa thức $p_n$ hội tụ đều tới $e^x$ trên $[0, 1]$, nên chúng tạo thành một dãy Cauchy. Nếu $p_n \to p$ trong $P$ thì $p = e^x$ trên $[0, 1]$. Khi đó $p^{(k)} = e^x$ trên $(0, 1)$ với mọi $k$, nhưng đạo hàm cấp $\deg p + 1$ của $p$ bằng $0$.
2. Các đa thức bậc không quá $n$ tạo thành một không gian con có số chiều $n + 1$, với cơ sở $1, x, \dots, x^n$. Nó đóng theo @cor:nsp-finite-dim.
3. Ánh xạ là tuyến tính. Các đa thức $x^n$ có chuẩn sup bằng $1$ trên $[0, 1]$, và có giá trị $2^n$ tại $2$. Vậy không có hằng số $M$ nào cho $|p(2)| \le M \lVert p \rVert_\infty$.
:::

::: solution exr:nsp-power-series-uniform
1. Trên $[-1, 1]$, $|x^n/n^2| \le 1/n^2$, nên @prop:nsp-m-test áp dụng được, và tổng là liên tục.
2. Trên $[-r, r]$, $|x^{n-1}/n| \le r^{n-1}$, và $\sum r^{n-1}$ hội tụ. Áp dụng @prop:nsp-m-test.
3. Trên $[-r, r]$, các tổng riêng của chuỗi ở phần 1 có đạo hàm liên tục, và các đạo hàm này hội tụ đều theo phần 2. Theo @thm:uniform-limit-derivative, $f$ khả vi trên $[-r, r]$ với đạo hàm đã nêu. Mỗi $x \in (-1, 1)$ nằm trong một $[-r, r]$ nào đó.
:::

::: solution exr:nsp-volterra
1. Bằng quy nạp: $|V^0 f| \le \lVert f \rVert_\infty$, và nếu $|V^k f(t)| \le \lVert f \rVert_\infty t^k/k!$ thì $|V^{k+1} f(x)| \le \int_0^x \lVert f \rVert_\infty t^k/k! \, dt = \lVert f \rVert_\infty x^{k+1}/(k + 1)!$. Lấy sup theo $x \in [0, 1]$.
2. Hằng số $1$ cho $V1 = x$, nên $\lVert V \rVert = 1$ và $\lVert \lambda V \rVert = |\lambda|$. Tuy vậy $\sum_k \lVert \lambda^k V^k \rVert \le \sum_k |\lambda|^k/k! = e^{|\lambda|}$. Không gian $L(C[0, 1])$ đầy đủ theo @thm:nsp-bounded-continuous, nên chuỗi hội tụ theo @thm:nsp-absolute-series.
3. Đặt $S_n = \sum_{k \le n} \lambda^k V^k$. Khi đó $(I - \lambda V) S_n = S_n (I - \lambda V) = I - \lambda^{n+1} V^{n+1}$, và $\lVert \lambda^{n+1} V^{n+1} \rVert \le |\lambda|^{n+1}/(n + 1)! \to 0$. Phép hợp với một ánh xạ bị chặn cố định là liên tục trên $L(C[0, 1])$, nhờ cận $\lVert ST \rVert \le \lVert S \rVert \, \lVert T \rVert$. Vậy $(I - \lambda V) S = S (I - \lambda V) = I$. Nếu $f - \lambda V f = g$ thì $f = S(I - \lambda V) f = Sg$. Ngược lại, $(I - \lambda V) S g = g$.
4. Ở đây $V^k 1 = x^k/k!$, nên $f = \sum_k \lambda^k x^k/k! = e^{\lambda x}$. Kiểm tra: $e^{\lambda x} - \lambda \int_0^x e^{\lambda t} \, dt = 1$.
:::

::: solution exr:nsp-lean
Các biến khai báo các không gian định chuẩn thực $E$, $F$ và $G$.

```lean
variable {E F G : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]
  [NormedAddCommGroup F] [NormedSpace ℝ F] [NormedAddCommGroup G] [NormedSpace ℝ G]

example (T : E →L[ℝ] F) (x : E) : ‖T x‖ ≤ ‖T‖ * ‖x‖ :=
  T.le_opNorm x

example (T : E →L[ℝ] F) {M : ℝ} (hM : 0 ≤ M) (h : ∀ x, ‖T x‖ ≤ M * ‖x‖) : ‖T‖ ≤ M :=
  T.opNorm_le_bound hM h

example (S : F →L[ℝ] G) (T : E →L[ℝ] F) : ‖S.comp T‖ ≤ ‖S‖ * ‖T‖ :=
  S.opNorm_comp_le T

example [CompleteSpace E] (x : ℕ → E) (h : Summable fun k => ‖x k‖) : Summable x :=
  h.of_norm
```
:::

::: solution exr:nsp-certified-sup-compute
1. Gói `examples/N3/supnorm` làm việc này. Các phép thử của nó chạy lưới với $n = 1, 2, 5, 20$ và $10$, $100$ và $1000$ ô. Chúng kiểm tra rằng giá trị lớn nhất chính xác nằm trong $[m, M]$ và $M - m \le Lh/2$.
2. Với $n = 20$, giá trị lớn nhất là $0.017947\dots$ và $L = 41$. Một độ chênh $10^{-6}$ cần $20.5$ triệu giá trị trên lưới, còn phiên bản thích nghi dùng $54441$. Với $n = 1$ và $\tau = 10^{-3}$, các số đếm là $1500$ và $209$. Phiên bản thích nghi chỉ chia các ô gần đỉnh, nơi cận gần với giá trị tốt nhất.
3. Hàm $s_n - f$ có hằng số Lipschitz $\sum_{k \le n} 1/k + \pi/2$. Chương trình tìm được $0.3949341$, $0.1813230$ và $0.0951663$ với $n = 2, 5, 10$, dùng $73$, $161$ và $293$ giá trị. Các số này bằng các phần dư $t_n$, như @ex:nsp-cosine-series dự đoán.
:::

::: solution exr:nsp-absolute-series
1. Chọn $n_1$ theo điều kiện Cauchy với $\varepsilon = \tfrac12$, rồi chọn mỗi $n_{j+1} > n_j$ với $\varepsilon = 2^{-(j+1)}$.
2. Theo phần 1, $\lVert x_{n_{j+1}} - x_{n_j} \rVert < 2^{-j}$, nên chuỗi hội tụ tuyệt đối, và theo giả thiết nó hội tụ. Các tổng riêng của nó là $x_{n_{j+1}} - x_{n_1}$, nên $(x_{n_j})$ hội tụ.
3. Một dãy Cauchy có một dãy con hội tụ thì hội tụ tới cùng giới hạn đó, theo @prop:cmpl-cauchy-bounded.
4. Trong $\ell^1$, cho $\sum \lVert x^{(j)} \rVert_1 = S$ hữu hạn. Với mỗi $k$, $\sum_j |x^{(j)}_k| \le S$, nên tổng $y_k = \sum_j x^{(j)}_k$ tồn tại. Với mỗi $K$, $\sum_{k \le K} |y_k - \sum_{j \le n} x^{(j)}_k| \le \sum_{j > n} \lVert x^{(j)} \rVert_1$. Cho $K \to \infty$: khi đó $y \in \ell^1$, và các tổng riêng dần tới $y$.
:::

::: solution exr:nsp-norms-induction
1. Trên $Y$, các tọa độ cho chuẩn $\lVert \cdot \rVert_1$ trong số chiều $n - 1$. Theo giả thiết, nó tương đương với $\lVert \cdot \rVert$ trên $Y$, nên $Y$ đầy đủ vì $\mathbb{R}^{n-1}$ đầy đủ. Một không gian con đầy đủ thì đóng, theo @thm:cmpl-closed-subspace.
2. Nếu $\delta = 0$ thì các điểm của $Y$ đến gần $e_n$ tùy ý, và $e_n$ nằm trong tập đóng $Y$, điều này sai. Với $c \ne 0$, $\lVert y + c e_n \rVert = |c| \, \lVert e_n - (-y/c) \rVert \ge |c| \delta$.
3. Đặt $x = y + c e_n$. Theo phần 2, $|c| \le \lVert x \rVert/\delta$, nên $\lVert y \rVert \le \lVert x \rVert + |c| \, \lVert e_n \rVert \le (1 + \lVert e_n \rVert/\delta) \lVert x \rVert$. Giả thiết cho $a' > 0$ với $\lVert y \rVert \ge a' \lVert y \rVert_1$. Vậy $\lVert x \rVert_1 = \lVert y \rVert_1 + |c| \le \big( (1 + \lVert e_n \rVert/\delta)/a' + 1/\delta \big) \lVert x \rVert$.
:::

::: solution exr:nsp-dual-c0
1. Chuỗi hội tụ tuyệt đối, với $|\varphi_a(x)| \le \sum |a_k| |x_k| \le \lVert a \rVert_1 \lVert x \rVert_\infty$. Với cận còn lại, dãy $s$ gồm các dấu của $a_1, \dots, a_n$, tiếp theo là các số không, có $\lVert s \rVert_\infty \le 1$ và $\varphi_a(s) = \sum_{k \le n} |a_k|$.
2. Với cùng dãy $s$ đó, $\varphi(s) = \sum_{k \le n} \pm a_k = \sum_{k \le n} |a_k| \le \lVert \varphi \rVert$. Cho $n \to \infty$: khi đó $a \in \ell^1$ và $\lVert a \rVert_1 \le \lVert \varphi \rVert$.
3. Hai ánh xạ $\varphi$ và $\varphi_a$ bằng nhau trên mỗi $e_k$, nên bằng nhau trên $c_{00}$ nhờ tính tuyến tính. Cả hai đều liên tục, và $c_{00}$ trù mật trong $c_0$ theo @exr:nsp-c0-closed. Vậy chúng bằng nhau trên $c_0$.
:::

::: solution exr:nsp-riesz-best
1. Cho $d$ là khoảng cách, và lấy $y_n \in Y$ với $\lVert v - y_n \rVert \to d$. Các $y_n$ bị chặn, và các hình cầu đóng của $Y$ là compact theo @cor:nsp-finite-dim. Một dãy con hội tụ tới một $y_0 \in Y$ nào đó, và $\lVert v - y_0 \rVert = d$. Khi đó chứng minh của bổ đề Riesz với $\lVert v - y_0 \rVert = d$ cho $\lVert x - y \rVert \ge 1$.
2. Tập $Y$ là nghịch ảnh của $\{ 0 \}$ qua một ánh xạ liên tục, nên nó đóng. Với $y \in Y$, $|\varphi(x)| = |\varphi(x - y)| \le \lVert \varphi \rVert \, \lVert x - y \rVert$, nên khoảng cách không nhỏ hơn $|\varphi(x)|/\lVert \varphi \rVert$. Ngược lại, lấy $z$ với $\lVert z \rVert \le 1$ và $\varphi(z) > \lVert \varphi \rVert - \varepsilon$. Khi đó $y = x - (\varphi(x)/\varphi(z)) z$ nằm trong $Y$, và $\lVert x - y \rVert \le |\varphi(x)|/(\lVert \varphi \rVert - \varepsilon)$.
3. Theo @exr:nsp-dual-c0, $\lVert \varphi \rVert = \sum 2^{-k} = 1$. Cho $x \in c_0$ với $\lVert x \rVert_\infty = 1$. Khi đó $|x_k| < 1$ với $k$ lớn, nên $|\varphi(x)| \le \sum 2^{-k} |x_k| < 1$. Theo phần 2, khoảng cách từ $x$ tới $Y$ nhỏ hơn $1$.
:::

::: solution exr:nsp-power-series-trace
1. Cho $\varepsilon > 0$, và lấy $N$ với $|f_n(x) - f_m(x)| < \varepsilon$ khi $m, n \ge N$ và $x \in (a, b)$. Tại $x = a$, hàm $f_n - f_m$ là giới hạn của các giá trị của nó tại các điểm của $(a, b)$, nên $|f_n(a) - f_m(a)| \le \varepsilon$. Điều tương tự xảy ra tại $b$.
2. Các tổng riêng là các đa thức, nên phần 1 chỉ ra rằng chúng là Cauchy đều trên $[-1, 1]$. Theo @prop:nsp-uniformly-cauchy, chúng hội tụ đều trên $[-1, 1]$. Nói riêng, chuỗi hội tụ tại $1$ và tại $-1$.
3. Chuỗi $\sum 1/n$ phân kỳ, nên theo phần 2, chuỗi $\sum x^n/n$ không thể hội tụ đều trên $(-1, 1)$. Phần 1 trên $[0, 1]$ chỉ ra điều tương tự cho $[0, 1)$. Với $\sum (-1)^n x^n/n$ và $0 \le x \le 1$, các số hạng giảm về độ lớn, và @thm:alternating-series-test chặn phần dư sau $n$ số hạng bởi $x^{n+1}/(n + 1) \le 1/(n + 1)$.
:::

::: solution exr:nsp-parallelogram
1. Khai triển $\langle x \pm y, x \pm y \rangle$ và cộng hai kết quả.
2. Trong $\ell^1$, $\lVert e_1 + e_2 \rVert^2 + \lVert e_1 - e_2 \rVert^2 = 8$ và $2 \lVert e_1 \rVert^2 + 2 \lVert e_2 \rVert^2 = 4$. Trong $\ell^\infty$, vế trái bằng $2$ và vế phải bằng $4$. Trong $C[0, 1]$, lấy $f$ và $g$ có chuẩn sup bằng $1$, với $f = 0$ trên $[\tfrac12, 1]$ và $g = 0$ trên $[0, \tfrac12]$. Khi đó $\lVert f \pm g \rVert_\infty = 1$, và hai vế bằng $2$ và $4$.
3. Dạng này cho $\tfrac14 \lVert 2x \rVert^2 = \lVert x \rVert^2$. Nó đối xứng vì $\lVert x - y \rVert = \lVert y - x \rVert$.
4. Luật cho $(x + y, z)$ cho $\lVert x + z + y \rVert^2 + \lVert x - z + y \rVert^2 = 2 \lVert x + y \rVert^2 + 2 \lVert z \rVert^2$. Luật cho $(x - y, z)$ cho cùng đẳng thức với $-y$ thay cho $y$. Trừ đẳng thức thứ hai khỏi đẳng thức thứ nhất. Vế trái trở thành $4 \langle x + z, y \rangle + 4 \langle x - z, y \rangle$, và vế phải trở thành $8 \langle x, y \rangle$. Với $z = x$, điều này cho $\langle 2x, y \rangle = 2 \langle x, y \rangle$, vì $\langle 0, y \rangle = 0$. Bây giờ đặt $u = x + z$ và $u' = x - z$. Khi đó $\langle u, y \rangle + \langle u', y \rangle = 2 \langle (u + u')/2, y \rangle = \langle u + u', y \rangle$.
5. Tính cộng tính cho khẳng định với các số nguyên dương, và $\langle -x, y \rangle = -\langle x, y \rangle$ theo định nghĩa. Với $c = p/q$, $q \langle c x, y \rangle = \langle p x, y \rangle = p \langle x, y \rangle$. Cả hai vế của $\langle cx, y \rangle = c \langle x, y \rangle$ đều liên tục theo $c$, vì chuẩn liên tục. Các số hữu tỉ trù mật trong $\mathbb{R}$, nên khẳng định đúng với $c$ thực.
:::

::: solution exr:nsp-riesz-compact
1. Tập $N$ là nghịch ảnh của $\{ 0 \}$ qua ánh xạ tuyến tính liên tục $I - T$, nên nó là một không gian con đóng.
2. Nếu $x \in N$ và $\lVert x \rVert \le 1$ thì $x = Tx$ nằm trong ảnh của hình cầu đơn vị. Vậy hình cầu đơn vị đóng của $N$ là một tập con đóng của một tập compact, và nó compact.
3. Theo @cor:nsp-compact-ball áp dụng cho không gian định chuẩn $N$, không gian $N$ hữu hạn chiều.
4. Ánh xạ đồng nhất gửi hình cầu đơn vị vào chính nó. Hình cầu đơn vị đóng chỉ compact trong trường hợp hữu hạn chiều, theo @cor:nsp-compact-ball.
:::
