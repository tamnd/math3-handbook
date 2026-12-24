---
title: Bài tập
source: content/N5-complex-analysis/02-complex-power-series/exercises.md
source_hash: "bbaea82c"
translator: agent
reviewed_by: ""
---

::: exercise exr:cps-radii {level=1}
Tìm bán kính hội tụ của mỗi chuỗi.

1. $\sum_{n \ge 1} \dfrac{(1 + i)^n}{n} z^n$.
2. $\sum_{n \ge 1} \dfrac{n!}{n^n} z^n$.
3. $\sum_{n \ge 0} 2^n z^{3n}$.
4. $\sum_{n \ge 0} \dfrac{z^n}{2^n + i^n}$.
:::

::: exercise exr:cps-values {level=1}
Viết mỗi số dưới dạng $x + iy$, chính xác và với ba chữ số thập phân.

1. $e^{-1 + 3\pi i/4}$ và $e^{i\pi/2} e^{-i\pi/6}$.
2. $\sin(i)$, $\cos(\pi + i)$ và $\sin(\frac{\pi}{2} + i \ln 2)$.
3. $\operatorname{Log}(1 - i)$ và $\operatorname{Log}(-3 - 4i)$.
:::

::: exercise exr:cps-all-values {level=1}
1. Tìm mọi giá trị của $i^i$, và chứng tỏ rằng chúng đều là số thực.
2. Tìm mọi giá trị của $(-1)^{1/3}$, và đánh dấu giá trị chính.
3. Tìm giá trị chính của $(1 + i)^{1 + i}$ với ba chữ số thập phân.
:::

::: exercise exr:cps-modulus-exp {level=2}
1. Chứng tỏ rằng $|e^z| = e^{\operatorname{Re} z}$ và $\overline{e^z} = e^{\bar z}$.
2. Chứng tỏ rằng $|e^{z}| \le e^{|z|}$, với dấu bằng khi và chỉ khi $z \ge 0$ là số thực.
3. Tìm mọi $z$ với $|e^{iz}| > 1$, và mọi $z$ với $|e^{z^2}| = 1$.
:::

::: exercise exr:cps-cos-zeros {level=2}
1. Từ dạng mũ, chứng tỏ rằng $\cos z = 0$ khi và chỉ khi $z = \frac{\pi}{2} + k\pi$, $k \in \mathbb{Z}$.
2. Chứng tỏ rằng $|\cos(x + iy)|^2 = \cos^2 x + \sinh^2 y$.
3. Giải $\cos z = -2$.
:::

::: exercise exr:cps-log-series {level=2}
1. Chứng tỏ rằng $\sum_{n \ge 1} (-1)^{n-1} z^n/n$ có bán kính $1$ và hội tụ trên đường tròn đơn vị trừ tại $z = -1$.
2. Chứng tỏ rằng $\operatorname{Log} \frac{1 + z}{1 - z} = 2 \sum_{k \ge 0} \frac{z^{2k+1}}{2k + 1}$ với $|z| < 1$.
3. Dùng phần 2 với $z = 1/3$ để tính $\ln 2$ với sáu chữ số thập phân. Bạn cần bao nhiêu số hạng?
:::

::: exercise exr:cps-pythagoras {level=2}
1. Dùng các chuỗi @eq:cps-sin-cos và @thm:cauchy-product để chứng tỏ rằng hệ số của $z^{2m}$ trong $\cos^2 z + \sin^2 z$ là $\frac{(-1)^m}{(2m)!} \sum_{j=0}^{2m} (-1)^j \binom{2m}{j}$ với $m \ge 1$.
2. Suy ra $\cos^2 z + \sin^2 z = 1$ với mọi $z \in \mathbb{C}$.
3. Cho một chứng minh thứ hai từ @eq:cps-sin-cos-exp.
:::

::: exercise exr:cps-sqrt-continuity {level=2}
1. Chứng tỏ rằng căn bậc hai chính liên tục trên $\mathbb{C} \setminus (-\infty, 0)$, kể cả tại $0$.
2. Chứng tỏ rằng nó không liên tục tại bất kỳ điểm nào của $(-\infty, 0)$.
3. Chứng tỏ rằng lũy thừa chính $z \mapsto z^{1/2}$ không chỉnh hình tại $0$.
:::

::: exercise exr:cps-exp-compute {level=2 compute=true}
1. Với `examples/N5/series` hoặc chương trình của riêng bạn, tính $e^z$ với $z = 10i$, $100i$, $1000i$, $20 + 20i$ và $-30$ bằng @alg:cps-exp. Ghi lại số lần chia đôi, số số hạng, cận sai số và sai số tương đối thực sự.
2. Cộng chuỗi trực tiếp $\sum z^n/n!$ bằng số dấu phẩy động với $z = 30i$, $100i$ và $-30$, và so sánh.
3. Giải thích vì sao cận tăng như $|z|$.
:::

::: exercise exr:cps-lean {level=2 lean=true}
1. Trong Lean với Mathlib, phát biểu và chứng minh rằng $e^{z + 2\pi i n} = e^z$ với mỗi số nguyên $n$, từ `Complex.exp_periodic` và `Function.Periodic.int_mul`.
2. Tìm phát biểu của `Complex.exp_eq_one_iff`, và so sánh nó với @thm:cps-exp-periodic.
3. Tìm phát biểu của `Complex.log_exp`. Giả thiết nào tương ứng với dải của @prop:cps-exp-strip?
:::

::: lean exr:cps-lean
:::

::: exercise exr:cps-holomorphic-recentering {level=3}
Một chứng minh thứ hai của @thm:cps-holomorphic, từ @thm:cps-recentering.

1. Cho $f(z) = \sum_k b_k (z - b)^k$ với $|z - b| < \rho$. Chứng tỏ rằng $|f(z) - b_0 - b_1(z - b)| \le C |z - b|^2$ với $|z - b| \le \rho/2$, với một hằng số $C$.
2. Suy ra $f$ khả vi phức tại $b$ với $f'(b) = b_1$.
3. Dùng @eq:cps-recentering với $k = 1$ để chứng tỏ rằng $f'(b) = \sum_n n a_n (b - c)^{n-1}$.
:::

::: exercise exr:cps-periods-subgroup {level=3}
Một chứng minh thứ hai cho khẳng định thứ hai của @thm:cps-exp-periodic. Đặt $P = \{ w \in \mathbb{C} : e^{z + w} = e^z \text{ với mọi } z \}$.

1. Chứng tỏ rằng $P = \{ w : e^w = 1 \}$, và $P$ là một nhóm con của $(\mathbb{C}, +)$.
2. Chứng tỏ rằng $|e^w - 1| \ge |w|/2$ với $|w| \le 1/2$, và suy ra $P \cap D(0, 1/2) = \{0\}$.
3. Chứng tỏ rằng $P \subseteq i\mathbb{R}$, và một nhóm con của $i\mathbb{R}$ mà điểm duy nhất của nó trong $D(0, 1/2)$ là $0$ có dạng $i t \mathbb{Z}$ với một $t \ge 0$. Tìm $t$.
:::

::: exercise exr:cps-no-sqrt {level=3}
1. Giả sử $g$ liên tục trên đường tròn đơn vị $|z| = 1$ với $g(z)^2 = z$. Chứng tỏ rằng $h(t) = g(e^{it}) e^{-it/2}$ liên tục trên $[0, 2\pi]$ với giá trị trong $\{1, -1\}$.
2. Suy ra $h$ là hằng, và đi tới một mâu thuẫn từ $h(0)$ và $h(2\pi)$.
3. Chứng tỏ rằng một nhánh $L$ của lôgarit trên một tập mở cho căn bậc hai $e^{L/2}$. Vậy phần 2 cho một chứng minh thứ hai của @prop:cps-no-global-log.
:::

::: exercise exr:cps-recentering-radius {level=3}
1. Tìm chuỗi của $f(z) = 1/(1 - z)$ quanh một điểm $b$ với $|b| < 1$, và chứng tỏ rằng bán kính của nó là $|1 - b|$. Với những $b$ nào thì nó bằng bán kính $1 - |b|$ mà @thm:cps-recentering hứa hẹn?
2. Cho $f(z) = \sum_{n \ge 0} z^{2^n}$, và cho $\eta = e^{2\pi i j/2^m}$. Chứng tỏ rằng $f(t\eta) \to \infty$ khi $t \to 1$ từ bên dưới, và chuỗi của $f$ quanh $b = r\eta$, $0 \le r < 1$, có bán kính $1 - r$.
3. Tìm bán kính của chuỗi của $\operatorname{Log}$ quanh $c$ với $c \in \mathbb{C}^-$, và chứng tỏ rằng chuỗi khác $\operatorname{Log}$ ở phía dưới vết cắt khi $\operatorname{Re} c < 0$.
:::

::: exercise exr:cps-fejer {level=4 source=landau1929}
Ta xây dựng một chuỗi lũy thừa có bán kính $1$ hội tụ trên đường tròn đơn vị, nhưng không hội tụ đều. Đặt $L_n(w) = \sum_{k=1}^{n} w^k / k$ và $V_n(w) = (1 - w^n) L_n(w)$, một đa thức bậc $2n$.

1. Chứng tỏ rằng $\left| \sum_{k=1}^{p} w^k/k \right| \le 2/|1 - w|$ với $|w| = 1$, $w \ne 1$, và mọi $p$. Dùng @ex:cps-boundary.
2. Viết $V_n(w) = \sum_{m=1}^{2n} v_m w^m$. Chứng tỏ rằng với $|w| = 1$, $w \ne 1$, môđun của mỗi tổng riêng $\sum_{m \le p} v_m w^m$ không quá $\min(2 H_n, 4/|1 - w|)$, với $H_n = \sum_{k \le n} 1/k$.
3. Đặt $\varepsilon_j = 1/j^2$, $n_j = \lceil e^{j^2} \rceil$ và $\alpha_j = j^{-1/2}$. Cho $m_1 = 0$, $m_{j+1} = m_j + 2n_j$, và cho $\sum c_m z^m$ là tổng của các $\varepsilon_j z^{m_j} V_{n_j}(z e^{-i \alpha_j})$, với các khoảng bậc rời nhau. Chứng tỏ rằng chuỗi có bán kính $1$ và hội tụ tại mỗi điểm của đường tròn.
4. Chứng tỏ rằng sự hội tụ không đều trên đường tròn, bằng cách tính một tổng riêng tại $z = e^{i \alpha_j}$.
:::

::: exercise exr:cps-exp-unique {level=4 source=steinshakarchi2003}
1. Cho $f$ chỉnh hình trên $\mathbb{C}$ với $f' = f$ và $f(0) = 1$. Chứng tỏ rằng $f(z) = e^z$. Lấy đạo hàm $f(z) e^{-z}$.
2. Chứng tỏ rằng $p_n(z) = \sum_{k=0}^{n} z^k / k!$ thỏa $|e^z - p_n(z)| \le \frac{|z|^{n+1}}{(n+1)!} e^{|z|}$.
3. Chứng tỏ rằng $p_n$ là đa thức duy nhất $p$ có bậc không quá $n$ với $|e^z - p(z)| \le C |z|^{n+1}$ khi $|z|$ nhỏ.
4. Cho $g$ chỉnh hình trên $\mathbb{C}$ với $g(z + w) = g(z) g(w)$ và $g'(0) = a$, và $g$ không đồng nhất bằng $0$. Chứng tỏ rằng $g(z) = e^{az}$.
:::
