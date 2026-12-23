---
title: Lời giải
source: content/N7-functional-analysis/06-lp-duals-reflexivity/solutions.md
source_hash: "e9069c34"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:refl-examples
1. Cho $f = \mathbf{1}_{[0, 1/2]}$. Khi đó $\lVert f \rVert_p = 2^{-1/p}$ và $|f|^{p - 1} \operatorname{sgn} f = f$. Vậy $u_f = 2^{(p - 1)/p} f = 2^{1/q} \mathbf{1}_{[0, 1/2]}$.
2. Ở đây $q = \frac43$, và $\lVert \varphi_g \rVert = \lVert g \rVert_{4/3} = \big( \int_0^1 t^{8/3} \, dt \big)^{3/4} = (\frac{3}{11})^{3/4}$. Chuẩn này đạt được tại $u_g \in L^4$, hàm chuẩn hóa của $g$ xem như một vectơ của $L^{4/3}$. Vì $q - 1 = \frac13$, hàm đó là $u_g = t^{2/3} / (\frac{3}{11})^{1/4}$.
3. Một hàm với $\int |f|^p \, d\mu < \infty$ có $f(a) = 0$, nên $L^p(\mu) = \{ 0 \}$. Đối ngẫu của nó là $\{ 0 \}$, và $L^q(\mu) = \{ 0 \}$ cũng vậy. Vậy $g \mapsto \varphi_g$ là một phép đẳng cự, và không có mâu thuẫn nào.
:::

::: answer chk:refl-lp-dual
1. $\varphi = \varphi_g$ với $g = 1$ trên $[0, \frac12]$ và $g = -2$ trên $(\frac12, 1]$. Với $q = \frac32$, $\lVert \varphi \rVert = \lVert g \rVert_{3/2} = \big( \frac12 + \frac12 \cdot 2^{3/2} \big)^{2/3} = \big( \frac{1 + 2 \sqrt2}{2} \big)^{2/3}$.
2. Chứng minh dùng các sự kiện: $\mathbf{1}_A \in L^p$ với mỗi $A$, sự hội tụ đều của các $s_k$ kéo theo hội tụ trong $L^p$, $\int_{E_n} |g|^q \le n^q \mu(E_n)$ hữu hạn, và định lý Radon-Nikodym áp dụng được.
3. Với $A = [0, x]$, $F(x) = \nu(A) = \int_0^{1/2} \min(t, x) \, dt$. Giá trị này bằng $\frac{x}{2} - \frac{x^2}{2}$ khi $x \le \frac12$, và bằng $\frac18$ khi $x \ge \frac12$. Vậy $g(s) = \frac12 - s$ trên $[0, \frac12]$ và $g = 0$ trên $(\frac12, 1]$. Với $q = \frac32$, $\lVert \varphi \rVert = \big( \int_0^{1/2} (\frac12 - s)^{3/2} \, ds \big)^{2/3} = \big( \frac25 \cdot 2^{-5/2} \big)^{2/3} = \frac{1}{2 \cdot 5^{2/3}} \approx 0.171$.
:::

::: answer chk:refl-l1-dual
1. $a_n(t) = \frac{1}{2n} \to 0$, nên $\Lambda(t) = 0$. $a_n(\mathbf{1}_{[0, 1/2]}) = 1$ với $n \ge 2$, nên $\Lambda = 1$. $\mathbf{1}_{\mathbb{Q} \cap [0, 1]} = 0$ hầu khắp nơi, nên $\Lambda = 0$.
2. Đối ngẫu của $\ell^p$ là $\ell^q$ khi $1 < p < \infty$, và đối ngẫu của $\ell^1$ là $\ell^\infty$, như trong @thm:bop-dual-ellp và @thm:bop-dual-ell1. Độ đo đếm trên $\mathbb{N}$ là $\sigma$-hữu hạn.
3. Với $n \ge 1/c$, $a_n(f) = a_n(g)$. Vậy $a(f) - a(g)$ chỉ có hữu hạn số hạng $\ne 0$, và $\limsup$ cùng $\liminf$ của nó đều bằng $0$. Theo @thm:hahn-banach-limit-exists, $L(a(f) - a(g)) = 0$.
:::

::: answer chk:refl-reflexive
1. Không. $c_{00}$ không đầy đủ, mà một không gian phản xạ thì đầy đủ. Trực tiếp: $c_{00}^*$ là $\ell^1$, và $c_{00}^{**}$ là $\ell^\infty$, như với $c_0$. Dãy $\mathbf{1}$ không nằm trong $J(c_{00})$.
2. $b = e_1 + e_2$, vì $\sum_k a_k b_k = a_1 + a_2$. Có: $b \in c_0$, và nó là $J(e_1 + e_2)$.
3. Không. Đối ngẫu $c^*$ đẳng cự với $\ell^1$ theo @exr:bop-dual-c, và nó khả li. Vậy bổ đề không áp dụng được. Không gian $c$ không phản xạ theo @chk:refl-properties.
:::

::: answer chk:refl-milman-pettis
1. $x = s_n = e_1 + \dots + e_n$. Khi đó $\lVert s_n \rVert_\infty = 1 = \lVert \Phi \rVert$ và $\varphi_{e_i}(s_n) = 1 = \Phi(\varphi_{e_i})$ với $i \le n$.
2. $\delta_X(1) = 0$. Với $x = (1, 0)$ và $y = (\frac12, \frac12)$, $\lVert x \rVert_1 = \lVert y \rVert_1 = 1$, $\lVert x - y \rVert_1 = 1$ và $\lVert \frac12 (x + y) \rVert_1 = 1$.
3. Chứng minh dùng việc $J(X)$ đóng trong $X^{**}$, điều này đúng vì $X$ đầy đủ và $J$ bảo toàn chuẩn. Các vectơ $J x_0$ đến gần $\Phi$ trong khoảng $2 \varepsilon$ với mỗi $\varepsilon$, nên $\Phi$ nằm trong bao đóng của $J(X)$.
:::

::: answer chk:refl-properties
1. Không. Không gian $c_0$ là một không gian con đóng của $c$, và nó không phản xạ. Theo @thm:refl-subspace, $c$ không phản xạ.
2. Không. Các vectơ $(0, y)$ tạo thành một không gian con đóng đẳng cự với $\ell^1$.
3. Theo định lý toán tử ngược bị chặn, $\hat T(x + \ker T) = T x$ là một đẳng cấu từ $X / \ker T$ lên $Y$. Hạt nhân đóng, nên $X / \ker T$ phản xạ theo @cor:refl-quotient, và $Y$ phản xạ theo @prop:refl-isomorphic.
:::

::: answer chk:refl-attain
1. $\lVert \varphi_b \rVert = \lVert b \rVert_2 = \sqrt2$, và chuẩn đạt được tại $u = b / \sqrt2$. Chứng minh của @prop:refl-no-nearest cho $z = x_0 - \frac{\varphi_b(x_0)}{\varphi_b(u)} u = e_1 - \frac12 (e_1 + e_2) = (\frac12, -\frac12, 0, \ldots)$, ở khoảng cách $\frac{1}{\sqrt2}$.
2. Có. $|\int_0^1 t f(t) \, dt| \le \int_0^1 t \, dt \, \lVert f \rVert_\infty = \frac12 \lVert f \rVert_\infty$, và $f = 1$ cho $\frac12$.
3. $\varphi(t) = \frac18 - \frac38 = -\frac14$, nên khoảng cách là $\frac14$ theo @eq:refl-kernel-distance. Khoảng cách này không đạt được, vì $\varphi$ không đạt chuẩn của nó.
:::

## Bài tập

::: solution exr:refl-norming-x
$\lVert f \rVert_3 = (\int_0^1 t^3)^{1/3} = 4^{-1/3}$, nên $u_f = t^2 / \lVert f \rVert_3^2 = 4^{2/3} t^2$. Khi đó $\lVert u_f \rVert_{3/2}^{3/2} = 4 \int_0^1 t^3 = 1$ và $\int_0^1 t \cdot 4^{2/3} t^2 = 4^{2/3}/4 = 4^{-1/3}$. Trong $L^{3/2}$ số mũ là $\frac32 - 1 = \frac12$, nên hàm chuẩn hóa của $u_f$ là $|u_f|^{1/2} / \lVert u_f \rVert_{3/2}^{1/2} = 4^{1/3} t = f / \lVert f \rVert_3$.
:::

::: solution exr:refl-c-attain
1. $|\psi(x)| \le \sum_k 2^{-k} |x_k| \le \lVert x \rVert_\infty$, và $\mathbf{1} \in c \subseteq \ell^\infty$ cho $\psi(\mathbf{1}) = 1$.
2. Trên cả hai không gian, $\lVert \psi \rVert = 1$ và $\psi(e_1) = \frac12$, nên khoảng cách là $\frac12$ theo @eq:refl-kernel-distance. Cho $z \in \ker \psi$ với $\lVert e_1 - z \rVert_\infty = \frac12$. Khi đó $u = 2 (e_1 - z)$ có $\lVert u \rVert_\infty = 1$ và $\psi(u) = 1$, và điều này buộc $u_k = 1$ với mọi $k$. Vậy $z = e_1 - \frac12 \mathbf{1} = (\frac12, -\frac12, -\frac12, \ldots)$. Trong $c$ đây là điểm gần nhất duy nhất. Trong $c_0$ không có điểm nào, vì $\mathbf{1} \notin c_0$.
3. Định lý James nói rằng một không gian không phản xạ có một phiếm hàm bị chặn nào đó không đạt chuẩn của nó. Định lý không nói rằng mọi phiếm hàm đều không đạt chuẩn. Phần 4 cho một phiếm hàm như vậy trên $c$.
4. $|\chi(x)| \le \lVert x \rVert_\infty + |\lim x| \le 2 \lVert x \rVert_\infty$. Cho $x^{(n)}$ bằng $1$ khi $k \le n$ và bằng $-1$ khi $k > n$. Khi đó $\chi(x^{(n)}) = (1 - 2^{-n}) - 2^{-n} + 1 = 2 - 2^{1 - n} \to 2$. Nếu $\lVert x \rVert_\infty \le 1$ và $\chi(x) = 2$ thì $\psi(x) = 1$ và $\lim x = -1$. Nhưng $\psi(x) = 1$ buộc $x_k = 1$ với mọi $k$.
:::

::: solution exr:refl-finite-dim
Cho $e_1, \dots, e_n$ là một cơ sở của $X$. Mọi phiếm hàm tuyến tính trên $X$ đều bị chặn (@cor:nsp-finite-dim), nên $X^*$ là đối ngẫu đại số, với cơ sở đối ngẫu $e_1^*, \dots, e_n^*$. Vậy $\dim X^* = n$, và tương tự $\dim X^{**} = n$. Ánh xạ $J$ tuyến tính và bảo toàn chuẩn (@prop:hahn-bidual-isometry), nên nó là đơn ánh. Một ánh xạ tuyến tính đơn ánh giữa hai không gian có cùng số chiều hữu hạn là toàn ánh.
:::

::: solution exr:refl-l1-not-attained
1. $\lVert \varphi \rVert = \lVert t \rVert_\infty = 1$ theo @prop:refl-holder-norm. Giả sử $\lVert f \rVert_1 \le 1$ và $\varphi(f) = 1$. Khi đó $\int (1 - t) |f| = \int |f| - \int t |f| \le 1 - \varphi(f) = 0$. Vậy $f = 0$ hầu khắp nơi, và $\varphi(f) = 0$, mâu thuẫn.
2. $\lVert \varphi \rVert = \lVert t \rVert_q = (q + 1)^{-1/q}$. Theo @prop:refl-holder-norm, giá trị lớn nhất đạt tại hàm chuẩn hóa của $g(t) = t$ xem như một vectơ của $L^q$, $f = t^{q - 1} / \lVert t \rVert_q^{q - 1} = (q + 1)^{(q - 1)/q} t^{q - 1}$.
:::

::: solution exr:refl-functional-norms
Trên $L^1$: $\lVert w \rVert_\infty = 1$, và chuẩn không đạt được, như trong @exr:refl-l1-not-attained, vì $|w| < 1$ trên $(0, 1)$. Trên $L^2$: $\lVert w \rVert_2 = 1/\sqrt2$, đạt được tại $\sqrt2 \cos(\pi t)$. Trên $L^\infty$: $\lVert w \rVert_1 = \int_0^1 |\cos(\pi t)| \, dt = 2/\pi$, đạt được tại $\operatorname{sgn} w$, hàm này bằng $1$ trên $[0, \frac12)$ và bằng $-1$ trên $(\frac12, 1]$. Trên $C[0, 1]$: chuẩn lại là $2/\pi$, theo phần 2 của @exr:bop-riesz-1909. Chuẩn này không đạt được: $\int f w = \int |w|$ với $|f| \le 1$ buộc $f = \operatorname{sgn} w$ tại những chỗ $w \ne 0$, và hàm này nhảy tại $\frac12$. Vậy $\varphi$ đạt chuẩn của nó trên $L^2$ và trên $L^\infty$.
:::

::: solution exr:refl-half-line
1. Ở đây $\varphi = \varphi_g$ với $g(t) = e^{-t}$, và độ đo Lebesgue trên $(0, \infty)$ là $\sigma$-hữu hạn. Theo @prop:refl-holder-norm, $\lVert \varphi \rVert = \lVert g \rVert_q = \big( \int_0^\infty e^{-q t} \, dt \big)^{1/q} = q^{-1/q}$. Chuẩn đạt được tại $u_g = e^{-(q - 1) t} / \lVert g \rVert_q^{q - 1} = q^{(q - 1)/q} e^{-(q - 1) t}$.
2. Trên $L^1$ chuẩn là $\lVert g \rVert_\infty = 1$. Chuẩn này không đạt được: $\varphi(f) = 1$ với $\lVert f \rVert_1 \le 1$ cho $\int (1 - e^{-t}) |f| \le 0$, nên $f = 0$. Trên $L^\infty$ chuẩn là $\lVert g \rVert_1 = 1$, đạt được tại $f = 1$.
:::

::: solution exr:refl-bidual-c
1. Ánh xạ $a \mapsto f_a$ là một đẳng cấu đẳng cự từ $\ell^1(\mathbb{N}_0)$ lên $c^*$. Theo @thm:bop-dual-ell1, trên tập chỉ số $\mathbb{N}_0$, mỗi phiếm hàm trên $\ell^1(\mathbb{N}_0)$ có dạng $a \mapsto \sum_{k \ge 0} a_k b_k$ với đúng một $b \in \ell^\infty(\mathbb{N}_0)$, với chuẩn $\lVert b \rVert_\infty$. Hợp hai ánh xạ này cho khẳng định.
2. $(J x)(f_a) = f_a(x) = a_0 \lim x + \sum_{k \ge 1} a_k x_k$. Vậy $b_0 = \lim x$ và $b_k = x_k$ với $k \ge 1$.
3. Theo phần 2, mỗi $J x$ có $b_k = x_k \to \lim x = b_0$. Ngược lại, nếu $b_k \to b_0$ thì $x = (b_1, b_2, \ldots) \in c$ có $J x = b$. Dãy $b = (0, 1, 1, \ldots)$ có $b_k \to 1 \ne 0$, nên nó nằm ngoài $J(c)$. Nó cho phiếm hàm $f_a \mapsto \sum_{k \ge 1} a_k$. Vậy $c$ không phản xạ.
4. Mỗi $a \in \ell^1$ tác động lên $c_0$ bởi $z \mapsto \sum_{k \ge 1} a_k z_k$. Khi đó $(T^* a)(x) = a_1 \lim x + \sum_{k \ge 1} a_{k + 1} (x_k - \lim x)$, nên $T^* a = f_{a'}$ với $a'_0 = a_1 - \sum_{k \ge 2} a_k$ và $a'_k = a_{k + 1}$ với $k \ge 1$. Với $b \in \ell^\infty(\mathbb{N}_0)$,
$$ (T^{**} b)(a) = \sum_{k \ge 0} a'_k b_k = a_1 b_0 + \sum_{k \ge 2} a_k (b_{k - 1} - b_0) . $$
Vậy $T^{**} b = (b_0, b_1 - b_0, b_2 - b_0, \ldots)$, chính là công thức của $T$ với $b_0$ thay cho $\lim x$. Nó là toàn ánh lên $\ell^\infty$, với nghịch đảo $z \mapsto (z_1, z_2 + z_1, z_3 + z_1, \ldots)$. Theo phần 3, $b \in J(c)$ đúng khi $b_k \to b_0$, tức là khi $T^{**} b \in c_0$. Vậy $T^{**}$ ánh xạ $J(c)$ lên $c_0$, và phần còn lại của $c^{**}$ lên $\ell^\infty \setminus c_0$. Tập này khác rỗng, nên $J(c) \ne c^{**}$.
5. Cho $\beta \in J(c)$, tức là $\beta_k \to \beta_0$. Khi đó $\lVert b - \beta \rVert_\infty \ge \max \big( |\beta_0|, \lim_k |1 - \beta_k| \big) = \max(|\beta_0|, |1 - \beta_0|) \ge \frac12$, và $\beta = \frac12 \mathbf{1}$ cho $\frac12$. Theo phần 4, $T^{**} b = (0, 1, 1, \ldots)$. Mỗi $z \in c_0$ có $\lVert T^{**} b - z \rVert_\infty \ge \lim_k |1 - z_k| = 1$, và $z = 0$ cho $1$. Cùng lập luận đó cho khoảng cách $1$ từ $\mathbf{1}$ tới $c_0$. Vì $T^{**}$ ánh xạ $J(c)$ lên $c_0$ nên $1 = \operatorname{dist}(T^{**} b, c_0) \le \lVert T^{**} \rVert \operatorname{dist}(b, J(c)) = \frac12 \lVert T^{**} \rVert$. Vậy $T^{**}$ nhân đôi khoảng cách này, và $\lVert T^{**} \rVert \ge 2$.
:::

::: solution exr:refl-l1-dual
1. Mỗi $\mathbf{1}_A$ nằm trong $L^1$, và $\nu$ cộng tính vì $\varphi$ tuyến tính. Với các $A_k$ rời nhau có hợp là $A$ và $B_n = A_1 \cup \dots \cup A_n$, $\lVert \mathbf{1}_A - \mathbf{1}_{B_n} \rVert_1 = m(A \setminus B_n) \to 0$, nên $\nu(B_n) \to \nu(A)$. Nếu $m(A) = 0$ thì $\mathbf{1}_A = 0$ trong $L^1$ và $\nu(A) = 0$. Định lý Radon-Nikodym (@thm:radn-radon-nikodym) cho $g$.
2. Cho $c > \lVert \varphi \rVert$, và giả sử $B = \{ |g| > c \}$ có $m(B) > 0$. Hàm $f = m(B)^{-1} \mathbf{1}_B \operatorname{sgn} g$ có $\lVert f \rVert_1 = 1$. Phần 1 và tính tuyến tính cho $\varphi(f) = m(B)^{-1} \int_B |g| > c$, điều không thể xảy ra.
3. Theo phần 1 và tính tuyến tính, $\varphi(s) = \int s g$ với mỗi hàm đơn giản $s$. Cả $\varphi$ và $\varphi_g$ đều bị chặn, theo phần 2 và bất đẳng thức Hölder, và các hàm đơn giản trù mật trong $L^1$ (@thm:lsp-dense). Vậy $\varphi = \varphi_g$. Phần 2 cho $\lVert g \rVert_\infty \le \lVert \varphi \rVert$, và bất đẳng thức Hölder cho $\lVert \varphi \rVert \le \lVert g \rVert_\infty$.
4. Một hàm Borel $f$ với $\int |f| \, d\mu = \sum_t |f(t)| < \infty$ chỉ $\ne 0$ tại đếm được điểm. Vậy tổng hội tụ tuyệt đối, và $|\varphi(f)| \le \sum_t |f(t)| = \lVert f \rVert_1$. Tập duy nhất có $\mu$-độ đo không là $\varnothing$, nên $L^\infty(\mu)$ là không gian các hàm Borel bị chặn. Nếu $\varphi = \varphi_g$ thì $g(t) = \varphi_g(\mathbf{1}_{\{t\}}) = \varphi(\mathbf{1}_{\{t\}}) = \mathbf{1}_N(t)$ với mỗi $t$. Vậy $g = \mathbf{1}_N$, không phải là một hàm Borel, mâu thuẫn.
:::

::: solution exr:refl-subspace
1. Phép thu hẹp $f \mapsto f|_M$ là tuyến tính từ $X^*$ vào $M^*$, với $\lVert f|_M \rVert \le \lVert f \rVert$. Vậy $|\tilde\Phi(f)| \le \lVert \Phi \rVert \lVert f \rVert$. Vì $X$ phản xạ nên $\tilde\Phi = J x$.
2. Nếu $x \notin M$ thì $\operatorname{dist}(x, M) > 0$ vì $M$ đóng, và @prop:hahn-distance cho $f \in M^0$ với $f(x) > 0$. Nhưng $f|_M = 0$, nên $f(x) = \tilde\Phi(f) = \Phi(0) = 0$.
3. Cho $h \in M^*$, và cho $f \in X^*$ là một mở rộng của $h$ (@thm:hahn-norming). Khi đó $\Phi(h) = \Phi(f|_M) = \tilde\Phi(f) = f(x) = h(x)$, vì $x \in M$. Vậy $\Phi = J_M x$.
:::

::: solution exr:refl-ell1-explicit
1. Bất đẳng thức tam giác và $\lVert \varphi_x \rVert = \lVert x \rVert_1$ cho chiều $\le$. Cho $\eta > 0$. Chọn $n$ với $\sum_{k > n} |x_k| < \eta$, và $b$ với $\lVert b \rVert_\infty \le 1$ và $\Psi(b) > \lVert \Psi \rVert - \eta$. Đặt $b'_k = \operatorname{sgn} x_k$ khi $k \le n$ và $b'_k = b_k$ khi $k > n$. Khi đó $\lVert b' \rVert_\infty \le 1$, và $b' - b$ có hữu hạn số hạng $\ne 0$, nên $\Psi(b') = \Psi(b)$. Ngoài ra $\varphi_x(b') \ge \sum_{k \le n} |x_k| - \sum_{k > n} |x_k| \ge \lVert x \rVert_1 - 2 \eta$. Vậy $\Phi(b') \ge \lVert x \rVert_1 + \lVert \Psi \rVert - 3 \eta$.
2. Với $y \in \ell^1$, $\Phi - J y = \varphi_{x - y} + \Psi$ là phân tích của $\Phi - J y$. Theo phần 1, $\lVert \Phi - J y \rVert = \lVert x - y \rVert_1 + \lVert \Psi \rVert$. Đại lượng này ít nhất là $\lVert \Psi \rVert$, với dấu bằng đúng khi $y = x$.
3. $\Phi(e_k) = 0$ theo @thm:hahn-banach-limit-exists, vì $e_k \to 0$. Vậy $x = 0$ và $\Psi = \Phi$. Vì $|\Phi(b)| \le \lVert b \rVert_\infty$ và $\Phi(\mathbf{1}) = 1$ nên $\lVert \Phi - J x \rVert = \lVert \Phi \rVert = 1$, và theo phần 2 khoảng cách từ $\Phi$ tới $J(\ell^1)$ là $1$. Vậy $\Phi \notin J(\ell^1)$, và $\ell^1$ không phản xạ.
4. $\lambda(A) = \sum_{k \in A} x_k + \Psi(\mathbf{1}_A)$. Số hạng thứ nhất cộng tính đếm được, vì $x \in \ell^1$. Vậy $\lambda$ cộng tính đếm được đúng khi $\lambda_\Psi(A) = \Psi(\mathbf{1}_A)$ cộng tính đếm được. Nếu $\Psi = 0$ thì đúng như vậy. Cho $\Psi \ne 0$. Các dãy chỉ nhận hữu hạn giá trị trù mật trong $\ell^\infty$, nên $\lambda_\Psi(A) \ne 0$ với một $A$ nào đó. Nhưng $\lambda_\Psi(\{ k \}) = \Psi(e_k) = 0$ với mỗi $k$. Nếu $\lambda_\Psi$ cộng tính đếm được thì $\lambda_\Psi(A) = \sum_{k \in A} \lambda_\Psi(\{ k \}) = 0$.
:::

::: solution exr:refl-compute
1. Với $K = 720$ góc, `Modulus` cho $0.00524$, $0.04354$, $0.16694$ với $p = 3$ và $0.00098$, $0.01601$, $0.09072$ với $p = 4$. Với $p = 4$, các giá trị tại $\varepsilon = \frac12$ và $\varepsilon = 1$ là các số của @chk:bsp-convexity và @ex:bsp-delta-numbers. Công thức cho cùng các số đó với sai số trong phạm vi $2 \cdot 10^{-5}$. Khi $p \ge 2$, cận từ chứng minh của @prop:bsp-clarkson chính là môđun của mặt phẳng.
2. Với $p = \frac32$ chương trình cho $0.01588$, $0.06712$, $0.17378$, và cận với $q = 3$ là $0.00524$, $0.04353$, $0.16694$. Môđun lớn hơn, và cận không chặt khi $p < 2$.
3. Chương trình cho $\delta_X(1) \approx 0.0132$, $0.00131$ và $0.000131$. Môđun dần tới $0$ khi $p \to 1$, xấp xỉ như $0.13 (p - 1)$. Với $\ell^1$ trong mặt phẳng, $\delta_X(1) = 0$ theo @chk:refl-milman-pettis.
:::

::: solution exr:refl-lean
Trong Mathlib, `NormedSpace.inclusionInDoubleDualLi` là phép nhúng chính tắc dưới dạng một phép đẳng cự tuyến tính. Chứng minh rằng nó bảo toàn chuẩn dùng `exists_dual_vector''`, một phiếm hàm đạt chuẩn như trong @thm:hahn-norming. Một phép đẳng cự tuyến tính là đơn ánh.

```lean
import Mathlib.Analysis.Normed.Module.DoubleDual

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

example (x : E) : ‖NormedSpace.inclusionInDoubleDual ℝ E x‖ = ‖x‖ :=
  (NormedSpace.inclusionInDoubleDualLi (E := E) ℝ).norm_map x

example : Function.Injective (NormedSpace.inclusionInDoubleDual ℝ E) :=
  (NormedSpace.inclusionInDoubleDualLi (E := E) ℝ).injective
```

Mã này đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:refl-hexagon
1. Cạnh từ $(1, 0)$ tới $(\frac12, \frac{\sqrt3}{2})$ là vectơ $(-\frac12, \frac{\sqrt3}{2})$, vốn là một đỉnh của lục giác. Vậy chuẩn của nó bằng $1$, và các cạnh khác suy ra nhờ tính đối xứng.
2. Với $\varepsilon \le 1$ đặt $x = (1, 0)$ và $y = x + \varepsilon (-\frac12, \frac{\sqrt3}{2})$. Cả hai nằm trên một cạnh, và trung điểm của chúng cũng vậy. Vậy $\lVert \frac12 (x + y) \rVert_H = 1$ và $\delta_X(\varepsilon) = 0$. Cho $\varepsilon > 1$. Các cặp $(x, y)$ của hình cầu đơn vị với $\lVert x - y \rVert_H \ge \varepsilon$ tạo thành một tập compact, nên infimum đạt được. Nếu nó bằng $0$ thì $\lVert x + y \rVert_H = 2$, và một phiếm hàm đạt chuẩn $f$ của $\frac12 (x + y)$ có $f(x) = f(y) = 1$. Vậy đoạn thẳng từ $x$ tới $y$ nằm trên đường thẳng $f = 1$ và trên biên của lục giác, do đó nằm trong một cạnh. Khi đó $\lVert x - y \rVert_H \le 1$, mâu thuẫn.
3. Chuẩn $\lVert v \rVert_H$ là tích trong lớn nhất của $v$ với sáu vectơ có độ dài $\frac{2}{\sqrt3}$ tại các góc $30^\circ, 90^\circ, \dots, 330^\circ$, tức các pháp tuyến hướng ra ngoài của các cạnh. Với $x - y = (\frac32, \frac{\sqrt3}{2})$ giá trị lớn nhất đạt tại $30^\circ$, và bằng $2$. Với $\frac12 (x + y) = (\frac14, -\frac{\sqrt3}{4})$ nó bằng $\frac12$. Vậy $\delta_X(2) \le \frac12$. Trong một không gian lồi ngặt, $\lVert x \rVert, \lVert y \rVert \le 1$ và $\lVert x - y \rVert = 2$ buộc $y = -x$, nên trung điểm là $0$, và $\delta_X(2) = 1$. Lục giác không lồi ngặt.
4. Không gian này phản xạ, vì số chiều của nó hữu hạn (@exr:refl-finite-dim). Nó không lồi đều, theo phần 2.
:::

::: solution exr:refl-product
1. Đặt $h_{(f, g)}(x, y) = f(x) + g(y)$. Khi đó $|h_{(f, g)}(x, y)| \le \max(\lVert f \rVert, \lVert g \rVert) (\lVert x \rVert + \lVert y \rVert)$. Các vectơ $(x, 0)$ và $(0, y)$ cho thấy $\lVert h_{(f, g)} \rVert \ge \lVert f \rVert$ và $\ge \lVert g \rVert$. Mỗi $h \in (X \times Y)^*$ là $h_{(f, g)}$ với $f(x) = h(x, 0)$ và $g(y) = h(0, y)$.
2. Cho $\Phi \in (X \times Y)^{**}$. Theo phần 1, $f \mapsto \Phi(h_{(f, 0)})$ là một phiếm hàm bị chặn trên $X^*$, nên nó bằng $J x$ với một $x \in X$ nào đó. Tương tự, $g \mapsto \Phi(h_{(0, g)})$ bằng $J y$. Khi đó $\Phi(h_{(f, g)}) = f(x) + g(y) = h_{(f, g)}(x, y)$, nên $\Phi$ là ảnh của $(x, y)$ qua phép nhúng chính tắc.
3. $L^2[0, 1]$ và $\ell^3$ phản xạ (@prop:refl-ellp), nên tích của chúng phản xạ theo phần 2. Trong $\ell^2 \times c_0$ các vectơ $(0, y)$ tạo thành một không gian con đóng đẳng cự với $c_0$. Theo @thm:refl-not-reflexive, @prop:refl-isomorphic và @thm:refl-subspace, $\ell^2 \times c_0$ không phản xạ.
:::

::: solution exr:refl-kernel-l1
Theo @exr:refl-l1-not-attained, $\lVert \varphi \rVert = 1$, và $\varphi$ không đạt chuẩn của nó. Vì $\varphi(x_0) = \frac12$, @eq:refl-kernel-distance cho khoảng cách $\frac12$, và theo @prop:refl-no-nearest không điểm nào của $\ker \varphi$ đạt khoảng cách đó. Đặt $u_n = n \mathbf{1}_{[1 - 1/n, 1]}$, với $\lVert u_n \rVert_1 = 1$ và $\varphi(u_n) = 1 - \frac{1}{2n}$. Như trong chứng minh của @prop:refl-no-nearest, $f_n = x_0 - c_n u_n$ với $c_n = \varphi(x_0) / \varphi(u_n) = \frac{n}{2n - 1}$ nằm trong $\ker \varphi$, và $\lVert x_0 - f_n \rVert_1 = c_n \to \frac12$.
:::

::: solution exr:refl-lp-dual-convex
1. $\varphi \big( \frac12 (f_n + f_m) \big) \to 1$ khi $n, m \to \infty$, và $\lVert \frac12 (f_n + f_m) \rVert_p \ge \varphi \big( \frac12 (f_n + f_m) \big)$. Nếu $\lVert f_n - f_m \rVert_p \ge \varepsilon$ với một cặp $n, m$ lớn nào đó thì $\lVert \frac12 (f_n + f_m) \rVert_p \le 1 - \delta(\varepsilon)$, với $\delta(\varepsilon) > 0$ theo @prop:bsp-clarkson. Vậy $(f_n)$ là một dãy Cauchy. Giới hạn $f$ của nó có $\lVert f \rVert_p \le 1$ và $\varphi(f) = 1$, nên $\lVert f \rVert_p = 1$.
2. Với $a, b$ thực, đạo hàm của $t \mapsto |a + t b|^p$ là $p |a + t b|^{p - 1} \operatorname{sgn}(a + t b) \, b$. Khi $|t| \le 1$, giá trị tuyệt đối của nó nhiều nhất là $p (|a| + |b|)^{p - 1} |b|$. Hàm $(|f| + |h|)^{p - 1} |h|$ khả tích theo bất đẳng thức Hölder, vì $(|f| + |h|)^{p - 1} \in L^q$. Theo định lý giá trị trung bình và định lý hội tụ bị trội, các tỉ sai phân của $\int |f + t h|^p$ hội tụ tới $p \int |f|^{p - 1} \operatorname{sgn} f \, h$.
3. Đặt $G(t) = \lVert f + t h \rVert_p$. Theo phần 2 và $G(0) = 1$, $G'(0) = \int |f|^{p - 1} \operatorname{sgn} f \, h = \int u_f h$. Hàm $G(t) - 1 - t \varphi(h)$ thì $\ge 0$ và bằng $0$ tại $t = 0$. Vậy đạo hàm của nó tại đó bằng $0$, và $\varphi(h) = \int u_f h$. Với $\varphi \ne 0$ có chuẩn bất kỳ, áp dụng điều này cho $\varphi / \lVert \varphi \rVert$. Lập luận không dùng tính $\sigma$-hữu hạn.
:::

::: solution exr:refl-helly
1. Với $x$ như trong điều kiện 1, $|\sum_i a_i c_i| = |(\sum_i a_i f_i)(x)| \le (M + \eta) \lVert \sum_i a_i f_i \rVert$. Cho $\eta \to 0$.
2. Ánh xạ $T$ là toàn ánh lên $\mathbb{R}^n$: nếu không, có một $a \ne 0$ trực giao với $T(X)$, và khi đó $\sum_i a_i f_i = 0$. Chọn $x_j$ với $T x_j = e_j$. Tập $U$ lồi. Nếu $x$ nằm trong hình cầu mở thì $x + \sum_j t_j x_j$ cũng vậy với $t$ nhỏ, và $T$ biến nó thành $T x + t$. Vậy $U$ mở. Nếu $c \notin U$ thì @thm:hahn-separation-open trong $\mathbb{R}^n$ cho $a \ne 0$ với $\sum_i a_i u_i < \sum_i a_i c_i$ với mọi $u \in U$. Supremum của vế trái trên $U$ là $(M + \eta) \lVert \sum_i a_i f_i \rVert$. Cùng với điều kiện 2, $(M + \eta) \lVert \sum_i a_i f_i \rVert \le M \lVert \sum_i a_i f_i \rVert$, nên $\sum_i a_i f_i = 0$, và $a = 0$ do tính độc lập. Vậy $c \in U$.
3. Nếu mọi $f_i = 0$ thì điều kiện 2 cho $c = 0$, và $x = 0$ thỏa mãn. Nếu không, chọn một họ con độc lập tối đại $f_{i_1}, \dots, f_{i_r}$, và viết $f_j = \sum_l \lambda_{j l} f_{i_l}$. Điều kiện 2 với $a = e_j - \sum_l \lambda_{j l} e_{i_l}$ cho $c_j = \sum_l \lambda_{j l} c_{i_l}$. Vectơ $x$ của phần 2 cho họ con khi đó có $f_j(x) = c_j$ với mọi $j$.
:::

::: solution exr:refl-milman-pettis-seq
1. Cho $\varepsilon > 0$ và $\delta = \delta_X(\varepsilon) > 0$. Với $m \ge n$ ta có $f_n(x_m) = \Phi(f_n) = f_n(x_n)$, nên $\lVert \frac12 (x_n + x_m) \rVert \ge \Phi(f_n)$. Các vectơ $u = x_n / (1 + \frac1n)$ và $v = x_m / (1 + \frac1n)$ nằm trong hình cầu đơn vị, và $\lVert \frac12 (u + v) \rVert \ge \Phi(f_n) / (1 + \frac1n)$. Với $n$ lớn, giá trị này $> 1 - \delta$, nên $\lVert u - v \rVert < \varepsilon$ và $\lVert x_n - x_m \rVert < 2 \varepsilon$.
2. Bây giờ $f_n(y_n) = \Phi(f_n) = f_n(x_n)$, nên $\lVert \frac12 (x_n + y_n) \rVert \ge \Phi(f_n)$. Lập luận của phần 1 cho $\lVert x_n - y_n \rVert < 2 \varepsilon$ với $n$ lớn. Do đó $y_n \to x$, và $f(x) = \lim_n f(y_n) = \Phi(f)$. Vì $f$ tùy ý nên $\Phi = J x$. Một $\Phi \ne 0$ có chuẩn bất kỳ bằng $\lVert \Phi \rVert$ nhân với một phần tử có chuẩn $1$, nên $J$ là toàn ánh.
:::

::: solution exr:refl-strict-not-enough
1. Đặt $N(x) = (\sum_k 2^{-k} x_k^2)^{1/2}$. Đây là chuẩn của một tích trong có trọng số, và $N(x) \le (\sum_k 2^{-k})^{1/2} \lVert x \rVert_\infty = \lVert x \rVert_\infty$. Vậy $|||\cdot|||$ là một chuẩn, với hai cận đó.
2. Cho $|||x||| = |||y||| = 1$ và $|||x + y||| = 2$. Cả hai bất đẳng thức tam giác, cho $\lVert \cdot \rVert_\infty$ và cho $N$, phải xảy ra dấu bằng. Với $N$, dấu bằng trong bất đẳng thức Cauchy-Schwarz cho $y = \lambda x$ với $\lambda \ge 0$, vì $x \ne 0$. Khi đó $|||y||| = \lambda |||x|||$ cho $\lambda = 1$, nên $x = y$.
3. Theo phần 1, ánh xạ đồng nhất là một đẳng cấu từ $(c_0, \lVert \cdot \rVert_\infty)$ lên $(c_0, |||\cdot|||)$. Theo @thm:refl-not-reflexive và @prop:refl-isomorphic, không gian mới không phản xạ. Theo @thm:refl-milman-pettis, nó không lồi đều.
:::

::: solution exr:refl-linfty-dual-hb
1. Hằng số $\frac12$ ở khoảng cách $\frac12$. Cho $f$ liên tục, đặt $v = f(\frac12)$, và cho $\eta > 0$. Do tính liên tục, $|1 - f| > |1 - v| - \eta$ trên một khoảng bên trái $\frac12$, và $|f| > |v| - \eta$ trên một khoảng bên phải. Cả hai khoảng đều có độ đo dương. Vậy $\lVert \mathbf{1}_{[0, 1/2]} - f \rVert_\infty \ge \max(|1 - v|, |v|) - \eta \ge \frac12 - \eta$.
2. Theo @prop:hahn-distance có một $\Theta \in L^\infty[0, 1]^*$ với $\Theta = 0$ trên $C[0, 1]$, $\lVert \Theta \rVert \le 1$ và $\Theta(\mathbf{1}_{[0, 1/2]}) = \frac12$.
3. Giả sử $\Theta = \varphi_h$. Khi đó $\int f h = 0$ với mọi $f$ liên tục. Mỗi $\mathbf{1}_{[a, b]}$ là giới hạn tại từng điểm của các hàm liên tục $f_n$ với $|f_n| \le 1$. Theo định lý hội tụ bị trội, $\int_a^b h = 0$. Vậy $\int_0^x h = 0$ với mọi $x$, và $h = 0$ hầu khắp nơi theo @thm:ldiff-ftc. Khi đó $\varphi_h(\mathbf{1}_{[0, 1/2]}) = 0 \ne \frac12$.
4. $\lVert \Lambda - \varphi_h \rVert \le \lVert \Lambda \rVert + \lVert \varphi_h \rVert = 1 + \lVert h \rVert_1$, theo @prop:refl-linfty-dual và @prop:refl-holder-norm. Cho $\eta > 0$, và chọn $c \in (0, 1)$ với $\int_0^c |h| < \eta$, nhờ định lý hội tụ bị trội. Đặt $f = \mathbf{1}_{[0, c]} - \mathbf{1}_{(c, 1]} \operatorname{sgn} h$, với $\lVert f \rVert_\infty \le 1$. Với $n > 1/c$, $a_n(f) = 1$, nên $\Lambda(f) = 1$. Ngoài ra $\int f h = \int_0^c h - \int_c^1 |h| \le 2 \eta - \lVert h \rVert_1$. Vậy $(\Lambda - \varphi_h)(f) \ge 1 + \lVert h \rVert_1 - 2 \eta$. Khoảng cách từ $\Lambda$ tới ảnh của $L^1$ là $1$, chỉ đạt được tại $h = 0$. Điều này chứng minh lại khẳng định thứ hai của @prop:refl-linfty-dual.
:::

::: solution exr:refl-small-p
1. $\varphi$ liên tục tại $0$ và $\varphi(0) = 0$. Vậy có một $r > 0$ sao cho $|\varphi(f)| < 1$ mỗi khi $d(f) = d(f - 0) < r$.
2. Hàm $x \mapsto \int_0^x |f|^p$ liên tục, theo định lý hội tụ bị trội, và nó đi từ $0$ tới $d(f)$. Vậy một $s$ như thế tồn tại. Vì $\varphi(f \mathbf{1}_{[0, s]}) + \varphi(f \mathbf{1}_{(s, 1]}) = 1$, một trong hai số hạng ít nhất là $\frac12$, và hai lần nửa đó là $f_1$. Giá trị của nó là $d(2 f \mathbf{1}_A) = 2^p \cdot \frac12 d(f) = 2^{p - 1} d(f)$.
3. Giả sử $\varphi \ne 0$, và chọn $f$ với $\varphi(f) = 1$. Áp dụng phần 2 cho $f_k / \varphi(f_k)$ lặp đi lặp lại. Vì $\varphi(f_k) \ge 1$ nên chia cho nó không làm tăng $d$, do đó $\varphi(f_k) \ge 1$ và $d(f_k) \le 2^{k (p - 1)} d(f)$. Vì $p < 1$ nên $d(f_k) < r$ với $k$ lớn, trái với phần 1. Một chuẩn sẽ có $\lVert 2 f \rVert = 2 \lVert f \rVert$, nhưng $d(2 f) = 2^p d(f)$. Ngoài ra, một không gian định chuẩn $\ne \{ 0 \}$ có các phiếm hàm $\ne 0$ theo @thm:hahn-norming.
:::

::: solution exr:refl-riesz1910
1. Đặt $c_i = |\Delta F_i|^{q - 1} \operatorname{sgn}(\Delta F_i) / (\Delta x_i)^{q - 1}$ và $f = \sum_i c_i \mathbf{1}_{(x_{i - 1}, x_i]}$. Vì $\mathbf{1}_{(x_{i - 1}, x_i]} = \mathbf{1}_{[0, x_i]} - \mathbf{1}_{[0, x_{i - 1}]}$ hầu khắp nơi nên $\varphi(f) = \sum_i c_i \Delta F_i = S$, tổng ở vế trái. Với $(q - 1) p = q$, $\lVert f \rVert_p^p = \sum_i |c_i|^p \Delta x_i = S$. Vậy $S \le \lVert \varphi \rVert S^{1/p}$, và $S^{1/q} \le \lVert \varphi \rVert$.
2. Cho $(a_j, b_j)$ là các khoảng rời nhau trong $[0, 1]$. Thêm các khoảng trống vào để được một phân hoạch. Phần 1 chặn tổng trên các khoảng đã chọn, vì các số hạng còn lại $\ge 0$. Với $q/p = q - 1$, bất đẳng thức Hölder cho
$$ \sum_j |\Delta F_j| = \sum_j \frac{|\Delta F_j|}{(\Delta x_j)^{1/p}} (\Delta x_j)^{1/p} \le \lVert \varphi \rVert \Big( \sum_j (b_j - a_j) \Big)^{1/p} . $$
Vậy $F$ liên tục tuyệt đối.
3. $F(0) = \varphi(0) = 0$, nên $F(x) = \int_0^x g$ theo @thm:ldiff-ftc. Trên phân hoạch nhị phân cấp $n$, gọi $D_n$ là hàm bậc thang bằng $\Delta F_i / \Delta x_i$, tức trung bình của $g$ trên khoảng đó. Tại một điểm Lebesgue $x$ của $g$, khoảng nhị phân $I \ni x$ có độ dài $2^{-n}$ nằm trong $B(x, 2^{-n})$, nên $|D_n(x) - g(x)|$ nhiều nhất bằng hai lần trung bình của $|g - g(x)|$ trên hình cầu này. Vậy $D_n \to g$ hầu khắp nơi. Theo phần 1, $\int |D_n|^q \le \lVert \varphi \rVert^q$, và bổ đề Fatou cho $\int |g|^q \le \lVert \varphi \rVert^q$.
4. $\varphi(\mathbf{1}_{[0, x]}) = F(x) = \int \mathbf{1}_{[0, x]} g$, nên $\varphi = \varphi_g$ trên các hàm bậc thang. Cả hai đều bị chặn trên $L^p$, và các hàm bậc thang trù mật (@thm:lsp-dense). Vậy $\varphi = \varphi_g$.
:::

::: solution exr:refl-james1951
1. Với một xích cố định, $x \mapsto (x_{k_i} - x_{k_{i + 1}})_i$ là ánh xạ tuyến tính vào $\mathbb{R}^{n - 1}$, và chuẩn Euclid của giá trị của nó là một nửa chuẩn. Một supremum của các nửa chuẩn là một nửa chuẩn. Nếu $\lVert x \rVert = 0$ thì mọi $x_k$ bằng nhau, và $x = 0$ vì $x_k \to 0$. Xích $k < m$ cho $|x_k - x_m| \le \lVert x \rVert$, và cho $m \to \infty$ ta được $|x_k| \le \lVert x \rVert$. Mỗi chỉ số xuất hiện trong nhiều nhất hai bình phương, và $(s - t)^2 \le 2 s^2 + 2 t^2$. Vậy tổng nhiều nhất là $4 \lVert x \rVert_2^2$.
2. Dọc theo một xích, $(s_n)_{k_i} - (s_n)_{k_{i + 1}}$ chỉ $\ne 0$ tại chỗ xích đi từ $k_i \le n$ sang $k_{i + 1} > n$, nhiều nhất một lần, và khi đó nó bằng $1$. Xích $(n, n + 1)$ cho $1$. Với $s_m - s_n = e_{n + 1} + \dots + e_m$ có nhiều nhất hai bước như vậy, và xích $(n, n + 1, m + 1)$ có hai bước.
3. $\Phi$ tuyến tính, và $|f(s_n)| \le \lVert f \rVert$ theo phần 2, nên $\lVert \Phi \rVert \le 1$. Phiếm hàm tọa độ $y \mapsto y_k$ bị chặn theo phần 1. Nếu $\Phi = J x$ thì $x_k = \lim_n (s_n)_k = 1$ với mọi $k$, và $x$ không phải là một dãy dần về 0.
4. Theo phần 2, $\lVert s_m - s_n \rVert = \sqrt2$ với $m \ne n$. Vậy không có dãy con nào là dãy Cauchy.
:::
