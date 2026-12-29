---
title: "Lời giải"
source: content/C17-convex-analysis/10-hyperbolic-polynomials/solutions.md
source_hash: "42c0453a"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hpbl-opening
(a) Trong công thức hiển thị cho $81 p$, tại $(1, 0)$: $81 - 99 + 12 + 6 = 0$. Tại $(0, 0)$, $p = \det I = 1$. (b) $\det \begin{pmatrix} 1 + x & y \\ y & 1 - x \end{pmatrix} = 1 - x^2 - y^2$, và tập không điểm của nó là đường tròn đơn vị. (c) $\det(I + s M) = (1 + 2 s)(1 - s)$ chỉ triệt tiêu tại $s = -\frac12$ và $s = 1$. Bậc giảm từ $3$ xuống $2$, và điểm thứ ba nằm trên đường thẳng ở vô cực.
:::

::: answer chk:hpbl-definition
(a) $e_2(x - t \mathbf{1}) = 3 t^2 - 2 e_1(x) t + e_2(x) = 3 t^2 - 12 t + 11$, với các nghiệm $2 \pm 1/\sqrt3$, xấp xỉ $2.577$ và $1.423$. (b) $-x = (-3, -4, -1)$ có các trị riêng $-1 \pm 5$, tức là $4$ và $-6$. Điều này khớp với $\lambda_1(-x) = -\lambda_2(x) = 4$ và $\lambda_2(-x) = -\lambda_1(x) = -6$. (c) Không: $p(1, -1) = -1 < 0$. Mọi nghiệm của $p(x - t e) = (x_1 - t)(x_2 + t)$ đều thực, nên $-x_1 x_2$ hyperbolic theo hướng $(1, -1)$.
:::

::: answer chk:hpbl-garding
(a) Ở đây $e_1 = \frac95$ và $e_2 = 1 - \frac15 - \frac15 = \frac35$, nên $e_2(x - t \mathbf{1}) = 3 t^2 - \frac{18}{5} t + \frac35 = 3 (t - 1)(t - \frac15)$. Cả hai trị riêng đều dương, nên câu trả lời là có. (b) Các trị riêng là $1 \pm \lVert (1, 1) \rVert = 1 \pm \sqrt2$. Trị riêng nhỏ hơn là âm, nên điểm này không thuộc nón. (c) Theo @lem:hpbl-scaling, $\lambda_m(-e) = -\lambda_1(e) = -1 < 0$.
:::

::: answer chk:hpbl-concave
(a) $\lambda_2$ là tọa độ ở giữa. Nó bằng $0$ tại $(1, 0, 0)$ và tại $(0, 0, 1)$, nhưng bằng $\frac12$ tại trung điểm của chúng, nên nó không lồi. Nó bằng $1$ tại $(1, 1, 0)$ và tại $(0, 1, 1)$, nhưng bằng $\frac12$ tại trung điểm $(\frac12, 1, \frac12)$ của chúng, nên nó không lõm. (b) $f(u) = \sum_i e^{u_i}$ lồi và đối xứng, nên áp dụng được @thm:hpbl-spectral-functions.
:::

::: answer chk:hpbl-relaxations
(a) $e_1 = 3$ và $e_2 = 2$, nên $3 t^2 - 6 t + 2 = 0$, với các nghiệm $1 \pm 1/\sqrt3$. Cả hai đều dương, nên điểm này nằm bên trong. Điều này phù hợp với @lem:hpbl-multiplicity: bội của nó với $e_3$ là $1$. (b) $\operatorname{mult}_p(x) = 2$, nên theo @lem:hpbl-multiplicity, bội với $p^{(k)}$ là $\max(2 - k, 0)$. Điểm này nằm bên trong khi $k = 2$ và $k = 3$.
:::

::: answer chk:hpbl-barrier
(a) $p(x + s h) = \prod_i (x_i + s h_i) = p(x) \prod_i (1 + s h_i / x_i)$, nên $\mu_i = h_i / x_i$. (b) $\nabla \varphi(\mathbf{1}) = -\nabla p / p = -\frac13 (2, 2, 2)$, nên $\langle \nabla \varphi(\mathbf{1}), \mathbf{1} \rangle = -2 = -m$.
:::

::: answer chk:hpbl-lax
(a) $\det \begin{pmatrix} 4 & 3 \\ 3 & 5 \end{pmatrix} = 11 = 2 + 3 + 6$. (b) $B = \operatorname{diag}(1, -1)$ và $C = \begin{pmatrix} 0 & 1 \\ 1 & 0 \end{pmatrix}$: khi đó $\det \begin{pmatrix} x + y & z \\ z & x - y \end{pmatrix} = x^2 - y^2 - z^2$. (c) Nó là hợp của các tập mở khác rỗng rời nhau $W_+$, $W_-$ và $W_0$ của @ex:hpbl-quartic.
:::

## Bài tập

::: solution exr:hpbl-quadratic
$q(x - t e) = q(e) t^2 - 2 t \, x^{\mathsf T} Q e + q(x)$ có bậc $2$, và các nghiệm của nó là thực khi và chỉ khi biệt thức $4 (x^{\mathsf T} Q e)^2 - 4 q(e) q(x)$ là $\ge 0$. Các trị riêng là
$$ \lambda_{1,2}(x) = \frac{x^{\mathsf T} Q e \pm \sqrt{(x^{\mathsf T} Q e)^2 - q(x) q(e)}}{q(e)} . $$
:::

::: solution exr:hpbl-eigen
Với $e_3$, các trị riêng là các tọa độ $3, 1, 0$. Với $e_2$, $e_1(x) = 4$ và $e_2(x) = 3$, nên $3 t^2 - 8 t + 3 = 0$, với các nghiệm $(4 \pm \sqrt7)/3$, xấp xỉ $2.215$ và $0.451$. Với $e_1$, $e_1(x - t \mathbf{1}) = 4 - 3 t$, với nghiệm $\frac43$. Khi đó $3 \ge 2.215 \ge 1 \ge 0.451 \ge 0$ và $2.215 \ge 1.333 \ge 0.451$.
:::

::: solution exr:hpbl-intersection
$p q$ là thuần nhất, và $(p q)(e) = p(e) q(e) > 0$. Các nghiệm của $t \mapsto p(x - t e) q(x - t e)$ là các nghiệm của hai nhân tử, nên chúng là thực. Trị riêng nhỏ nhất của $x$ với $p q$ là số nhỏ hơn trong hai trị riêng nhỏ nhất với $p$ và với $q$. Nó $\ge 0$ khi và chỉ khi cả hai đều $\ge 0$.
:::

::: solution exr:hpbl-curves
(1) Hyperbolic: $x$ dương tại $(1, 0, 0)$, và $x^2 - y^2 - z^2$ là dạng Lorentz với $x$ ở vai trò của $t$; dùng @exr:hpbl-intersection. Trong mặt phẳng $x = 1$, tập không điểm là đường tròn $y^2 + z^2 = 1$. (2) Không hyperbolic: tại $(0, 0, 1)$ ta được $t^2 + 1$. Trong mặt phẳng $x = 1$, tập không điểm là hypebol $2 y^2 - z^2 = 1$. (3) Hyperbolic: giá trị tại $(0, 1, 1)$ là $1$, và
$$ (y - t)(z - t) - x^2 = \det \begin{pmatrix} y - t & x \\ x & z - t \end{pmatrix} $$
có các nghiệm thực, là các trị riêng của một ma trận đối xứng. Nón là tập các $(x, y, z)$ với $\begin{pmatrix} y & x \\ x & z \end{pmatrix} \succeq 0$. Trong mặt phẳng $y + z = 2$, đặt $y = 1 + w$ và $z = 1 - w$; tập không điểm là đường tròn $x^2 + w^2 = 1$.
:::

::: solution exr:hpbl-signature
Cho $W = \{ x : x^{\mathsf T} Q e = 0 \}$. Vì $e^{\mathsf T} Q e > 0$, ta có $Q e \ne 0$, nên $\dim W = n - 1$ và $e \notin W$. Trước hết, $q$ hyperbolic khi và chỉ khi $q \le 0$ trên $W$. Nếu $q$ hyperbolic và $x \in W$, thì @exr:hpbl-quadratic cho $0 \ge q(x) q(e)$. Ngược lại, viết $x = \alpha e + w$ với $\alpha = x^{\mathsf T} Q e / q(e)$ và $w \in W$. Khi đó $q(x) = \alpha^2 q(e) + q(w) \le \alpha^2 q(e)$, nên $q(x) q(e) \le (x^{\mathsf T} Q e)^2$.

Vì $q(e) > 0$, $Q$ có một trị riêng dương. Nếu nó có hai trị riêng dương, cho $V$ là không gian sinh bởi hai vectơ riêng trực chuẩn ứng với chúng. Khi đó $q > 0$ trên $V \setminus \{ 0 \}$, và $\dim V + \dim W > n$ cho một điểm $0 \ne w \in V \cap W$ với $q(w) > 0$. Vậy $q$ không hyperbolic.

Nếu $Q$ có đúng một trị riêng dương, cho $N$ là không gian sinh bởi các vectơ riêng ứng với các trị riêng còn lại, nên $\dim N = n - 1$ và $q \le 0$ trên $N$. Giả sử $q(w) > 0$ với một $w \in W$ nào đó. Trên mặt phẳng $U$ sinh bởi $e$ và $w$, $q(\alpha e + \beta w) = \alpha^2 q(e) + \beta^2 q(w)$, và giá trị này $> 0$ trừ khi $\alpha = \beta = 0$. Nhưng $\dim U + \dim N > n$, nên $U \cap N$ chứa một điểm $u \ne 0$, với $q(u) > 0$ và $q(u) \le 0$. Vậy $q \le 0$ trên $W$, và $q$ hyperbolic.
:::

::: solution exr:hpbl-product
$r$ thuần nhất bậc $m + k$, và $r(e, f) = p(e) q(f) > 0$. Ngoài ra
$$ r\big( (x, y) - t (e, f) \big) = p(x - t e) \, q(y - t f) = p(e) q(f) \prod_i (\lambda_i(x) - t) \prod_j (\lambda_j(y) - t) . $$
Vậy mọi nghiệm đều thực, và chúng là các thành phần của $\lambda(x)$ và $\lambda(y)$. Nghiệm nhỏ nhất $\ge 0$ khi và chỉ khi $\lambda_m(x) \ge 0$ và $\lambda_k(y) \ge 0$.
:::

::: solution exr:hpbl-monotone
Với $g$ như trong gợi ý, $g(x) = g\big( \frac12 \cdot 2 (x + y) + \frac12 \cdot 2 (-y) \big) \le \frac12 g(2 (x + y)) + \frac12 g(-2 y) = g(x + y) + g(-y)$. Theo @prop:hpbl-sum-largest và @lem:hpbl-scaling, $g = \sigma_k$ là một hàm như vậy. Theo @lem:hpbl-scaling với $s = -1$, $\sigma_k(-y) = -(\lambda_m(y) + \dots + \lambda_{m-k+1}(y))$, và số này $\le 0$ vì $y \in \Lambda_+$. Vậy $\sigma_k(x) \le \sigma_k(x + y)$.
:::

::: solution exr:hpbl-newton
Ta có $g(t) = \sum_{j=0}^m E_j(u) t^{m-j} = \sum_j \binom{m}{j} \varepsilon_j t^{m-j}$. Chứng minh của @prop:hpbl-derivative cho thấy đạo hàm của một đa thức bậc $\ge 1$ chỉ có nghiệm thực cũng chỉ có nghiệm thực. Vậy
$$ g^{(m-k-1)}(t) = m! \sum_{j=0}^{k+1} \frac{\varepsilon_j \, t^{k+1-j}}{j! \, (k+1-j)!} $$
có bậc $k + 1$ và chỉ có các nghiệm thực $\rho_i$. Đa thức đảo ngược của nó $h(t) = t^{k+1} g^{(m-k-1)}(1/t)$ là một hằng số nhân với $\prod_i (1 - \rho_i t)$, nên nó cũng chỉ có nghiệm thực. Bây giờ
$$ h(t) = m! \sum_{j=0}^{k+1} \frac{\varepsilon_j \, t^j}{j! \, (k+1-j)!} , \qquad h^{(k-1)}(t) = \frac{m!}{2} \big( \varepsilon_{k-1} + 2 \varepsilon_k t + \varepsilon_{k+1} t^2 \big) . $$
Nếu $\varepsilon_{k+1} \ne 0$, đa thức bậc hai này chỉ có nghiệm thực, nên biệt thức $4 \varepsilon_k^2 - 4 \varepsilon_{k-1} \varepsilon_{k+1}$ của nó là $\ge 0$. Nếu $\varepsilon_{k+1} = 0$, bất đẳng thức trở thành $\varepsilon_k^2 \ge 0$.
:::

::: solution exr:hpbl-sturm
(1) Với $f = t^4 - 1$: $f_1 = 4 t^3$, phần dư của $f$ chia cho $f_1$ là $-1$, nên $f_2 = 1$. Các dấu tại $-\infty$ là $+, -, +$ và tại $+\infty$ là $+, +, +$. Vậy $f$ có $2 - 0 = 2$ nghiệm thực, $\pm 1$. Với $f = 3 t^2 - 12 t + 11$: $f_1 = 6 t - 12$, và $f = (\frac12 t - 1) f_1 - 1$, nên $f_2 = 1$. Các dấu lại là $+, -, +$ và $+, +, +$, nên có hai nghiệm thực. (2) Chương trình tìm được ba nghiệm thực tại mỗi điểm trong 1000 điểm, như @cor:hpbl-elementary dự đoán. Nó đếm nghiệm tính cả bội bằng cách tách các nhân tử lặp ra trước. (3) Tại $x = (1, 0, 0)$, đa thức là $t^4 - 1$, với $2$ nghiệm thực.
:::

::: solution exr:hpbl-minkowski
Cho $\mu_1, \dots, \mu_d \ge 0$ là các trị riêng của $X^{-1/2} Y X^{-1/2}$. Khi đó $\det(X + Y) = \det X \prod_i (1 + \mu_i)$ và $\det Y = \det X \prod_i \mu_i$, nên đẳng thức có nghĩa là $\big( \prod_i (1 + \mu_i) \big)^{1/d} = 1 + \big( \prod_i \mu_i \big)^{1/d}$. Nếu có một $\mu_i = 0$, thì vế phải bằng $1$, nên mọi $\mu_i = 0$ và $Y = 0$. Nếu mọi $\mu_i > 0$, xem lại chứng minh của @thm:hpbl-root-concave. Đẳng thức buộc dấu bằng xảy ra ở cả hai lần dùng @prop:lag-am-gm, nên mọi $1/(1 + \mu_i)$ bằng nhau, và mọi $\mu_i$ bằng cùng một số $c$. Khi đó $X^{-1/2} Y X^{-1/2} = c I$ và $Y = c X$. Ngược lại, $Y = c X$ cho $\det((1 + c) X)^{1/d} = (1 + c) \det(X)^{1/d}$.
:::

::: solution exr:hpbl-rank-one
Với các vectơ $w, v$, nhân ra:
$$ \begin{pmatrix} I & 0 \\ v^{\mathsf T} & 1 \end{pmatrix} \begin{pmatrix} I + w v^{\mathsf T} & w \\ 0 & 1 \end{pmatrix} \begin{pmatrix} I & 0 \\ -v^{\mathsf T} & 1 \end{pmatrix} = \begin{pmatrix} I & w \\ 0 & 1 + v^{\mathsf T} w \end{pmatrix} . $$
Lấy định thức, $\det(I + w v^{\mathsf T}) = 1 + v^{\mathsf T} w$. Với $w = D^{-1} u$, $\det(D + u v^{\mathsf T}) = \det D \det(I + w v^{\mathsf T}) = \det D (1 + v^{\mathsf T} D^{-1} u)$. Với $D = \operatorname{diag}(x_1, \dots, x_{n-1})$ trong đó mọi $x_i \ne 0$, $u = x_n \mathbf{1}$ và $v = \mathbf{1}$:
$$ \det(D + x_n J) = x_1 \cdots x_{n-1} \Big( 1 + x_n \sum_{j<n} \frac{1}{x_j} \Big) = x_1 \cdots x_{n-1} + x_n \sum_{j<n} \prod_{i<n, \, i \ne j} x_i = e_{n-1}(x) . $$
Hai vế là các đa thức bằng nhau trên một tập trù mật, nên theo tính liên tục chúng bằng nhau ở mọi nơi.
:::

::: solution exr:hpbl-lineality
Cho $v \in L$ và $x \in \Lambda_{++}$. Theo @thm:hpbl-garding, phần 2, $p$ hyperbolic theo hướng $x$ với cùng các nón. Theo @rem:hpbl-lines, $v \in \Lambda_+ \cap (-\Lambda_+)$, và theo cùng nhận xét đó cho hướng $x$, mọi trị riêng $\mu_i$ của $v$ theo hướng $x$ đều bằng $0$. Theo @eq:hpbl-line, $p(x + s v) = p(x) \prod_i (1 + s \mu_i) = p(x)$. Vậy đa thức $(x, s) \mapsto p(x + s v) - p(x)$ triệt tiêu trên tập mở $\Lambda_{++} \times \mathbb{R}$. Mọi đạo hàm của nó triệt tiêu tại một điểm của tập này, nên mọi hệ số Taylor của nó tại đó triệt tiêu, và nó bằng không.

Ngược lại, nếu $p(x + s v) = p(x)$ với mọi $x$ và $s$, lấy $x = -t e$ và $s = 1$: $p(v - t e) = p(-t e) = (-t)^m p(e)$. Theo @eq:hpbl-factor, mọi trị riêng của $v$ đều bằng $0$.

Theo mô tả thứ hai, $L$ là một không gian con: nếu $v, w \in L$, thì $p(x + s (v + w)) = p((x + s v) + s w) = p(x + s v) = p(x)$, và tương tự $c v \in L$ với mỗi số thực $c$. Với $x \in \Lambda_+$ và $v \in L$, $p(x + v - t e) = p(x - t e)$, nên $\lambda(x + v) = \lambda(x)$ và $x + v \in \Lambda_+$. Vì $0 \in L$, ta có $\Lambda_+ + L = \Lambda_+$.
:::

::: solution exr:hpbl-derivative-sdp
Theo @eq:hpbl-derivatives với $k = 1$ và $\det I = 1$, $D_I \det(X) = E_2(\lambda(X))$. Theo nhận xét sau @prop:hpbl-nested, các trị riêng của $X$ với $D_I \det$ là các trị riêng của $u = \lambda(X)$ với $e_2$ trên $\mathbb{R}^3$ theo hướng $\mathbf{1}$, tức là các nghiệm của $3 t^2 - 2 e_1(u) t + e_2(u)$. Chúng là thực, có tổng $\frac23 e_1(u)$ và tích $\frac13 e_2(u)$. Cả hai trị riêng đều $\ge 0$ khi và chỉ khi $e_1(u) \ge 0$ và $e_2(u) \ge 0$. Ở đây $e_1(u) = \operatorname{tr} X$ và $2 e_2(u) = (\sum_i u_i)^2 - \sum_i u_i^2 = (\operatorname{tr} X)^2 - \lVert X \rVert_F^2$. Vậy nón là $\{ X : \operatorname{tr} X \ge \lVert X \rVert_F \}$.

Viết $X = Y + \frac{\tau}{3} I$ với $\tau = \operatorname{tr} X$ và $\operatorname{tr} Y = 0$. Khi đó $\lVert X \rVert_F^2 = \lVert Y \rVert_F^2 + \frac{\tau^2}{3}$, và điều kiện trở thành $\lVert Y \rVert_F \le \sqrt{2/3} \, \tau$: một nón Lorentz theo các tọa độ $(Y, \tau)$. Điểm $\operatorname{diag}(1, 1, -\frac15)$ có vết $\frac95$ và chuẩn $\sqrt{2.04} < \frac95$, nên nó nằm trong nón, nhưng nó không nửa xác định dương.
:::

::: solution exr:hpbl-permanent
(1) Khai triển tích, hệ số của $x_1 x_2 x_3$ là $\sum_\pi a_{1 \pi(1)} a_{2 \pi(2)} a_{3 \pi(3)} = \operatorname{per} A$, và $\partial_1 \partial_2 \partial_3$ của một dạng bậc ba bằng hệ số này. Với $x > 0$, tổng mỗi hàng của $A$ bằng $1$, nên tính lõm của $\log$ cho $\log \sum_j a_{ij} x_j \ge \sum_j a_{ij} \log x_j$. Cộng theo $i$; tổng mỗi cột bằng $1$, nên $\log p(x) \ge \log(x_1 x_2 x_3)$. Nếu có một $x_j = 0$, thì $p(x) \ge 0 = x_1 x_2 x_3$.

(2) Cho $s = \sum_i a_i / b_i = R'(0)/R(0) \ge 0$. Theo @prop:lag-am-gm, $R(t) = R(0) \prod_i (1 + a_i t / b_i) \le R(0) (1 + s t / 3)^3$ với $t > 0$. Nếu $s = 0$, thì $R$ là hằng và $c t \le R(0)$ với mọi $t > 0$, nên $c \le 0 = R'(0)$. Nếu $s > 0$, lấy $t = 3 / (2 s)$: $\frac{3 c}{2 s} \le \frac{27}{8} R(0)$, nên $c \le \frac94 R(0) s = \frac94 R'(0)$.

(3) Các trị riêng của $(0, 0, 1)$ với $p$ theo hướng $\mathbf{1}$ là các số $a_{i3} > 0$, nên $(0, 0, 1) \in \Lambda_{++}(p, \mathbf{1})$. Theo @thm:hpbl-garding, phần 2, $p$ hyperbolic theo hướng $(0, 0, 1)$ với cùng các nón. Theo @prop:hpbl-derivative, $r = D_{(0, 0, 1)} p$ hyperbolic theo hướng $(0, 0, 1)$. Theo @prop:hpbl-nested, $\mathbf{1} \in \Lambda_{++}(p, (0, 0, 1)) \subseteq \Lambda_{++}(r, (0, 0, 1))$. Theo @thm:hpbl-garding, phần 2, áp dụng cho $r$, nó hyperbolic theo hướng $\mathbf{1}$.

(4) $\beta = \partial_1 \partial_2 q = \partial_1 \partial_2 \partial_3 p = \operatorname{per} A$, và $\alpha, \beta, \gamma \ge 0$ vì $p$ có các hệ số không âm. Dạng toàn phương $r$ hyperbolic, nên theo @exr:hpbl-signature ma trận của nó có đúng một trị riêng dương. Nếu $\beta^2 < 4 \alpha \gamma$, thì $q$ xác định dương trên mặt phẳng $x_3 = 0$. Mặt phẳng này cắt không gian sinh bởi hai vectơ riêng còn lại tại một điểm $u \ne 0$, với $r(u) > 0$ và $r(u) \le 0$. Vậy $\beta^2 \ge 4 \alpha \gamma$.

Cố định $x_1, x_2 > 0$ và cho $R(t) = p(x_1, x_2, t) = \prod_i (b_i + a_{i3} t)$, với $b_i = a_{i1} x_1 + a_{i2} x_2 > 0$. Theo (1), $R(t) \ge x_1 x_2 t$, và $R'(0) = r(x_1, x_2, 0) = q(x_1, x_2)$. Theo (2), $q(x_1, x_2) \ge \frac49 x_1 x_2$, tức là $\alpha \frac{x_1}{x_2} + \beta + \gamma \frac{x_2}{x_1} \ge \frac49$. Infimum của vế trái trên $x_1, x_2 > 0$ là $\beta + 2 \sqrt{\alpha \gamma} \le 2 \beta$. Vậy $\operatorname{per} A = \beta \ge \frac29$.

Với một ma trận ngẫu nhiên kép $A$ có một số phần tử bằng không, áp dụng điều này cho $(1 - s) A + \frac{s}{3} J$ và cho $s \to 0$. Dấu bằng xảy ra với $A = \frac13 J$, khi đó $\operatorname{per} A = 6/27$.
:::

::: solution exr:hpbl-mixed
*Công thức cho $P$.* Hàm $p(s_1 x^1 + \dots + s_m x^m)$ là một đa thức thuần nhất bậc $m$ theo $s$, nên đạo hàm hỗn hợp $\partial_{s_1} \cdots \partial_{s_m}$ của nó là một hằng số. Với $m = 1$, $P(x^1) = p(x^1)$. Đặt $q(z) = \frac1m D_{x^1} p(z) = \frac1m \partial_{s_1} p(s_1 x^1 + z) \big|_{s_1 = 0}$. Khi đó, với dạng phân cực $P_q$ của $q$,
$$ P_q(x^2, \dots, x^m) = \frac{1}{m!} \, \partial_{s_1} \partial_{s_2} \cdots \partial_{s_m} p\Big( s_1 x^1 + \sum_{i \ge 2} s_i x^i \Big) = P(x^1, \dots, x^m) , $$
trong đó điểm $s_1 = 0$ không quan trọng vì đạo hàm là hằng số.

*Bất đẳng thức then chốt.* Cho $a, y \in \Lambda_{++}$. Theo @thm:hpbl-garding, phần 2, $p$ hyperbolic theo hướng $a$, và các trị riêng $\mu_i$ của $y$ theo hướng này đều dương. Theo @eq:hpbl-factor, $p(y + s a) = p(a) \prod_i (\mu_i + s)$, nên $D_a p(y) = p(a) E_{m-1}(\mu)$ và $p(y) = p(a) \prod_i \mu_i$. Theo @prop:lag-am-gm cho $m$ số $\prod_{j \ne i} \mu_j$,
$$ \frac1m E_{m-1}(\mu) \ge \Big( \prod_i \mu_i \Big)^{(m-1)/m} , \qquad \text{nên} \qquad \frac1m D_a p(y) \ge p(a)^{1/m} p(y)^{(m-1)/m} . $$

*Quy nạp theo $m$.* Trường hợp $m = 1$ là một đẳng thức. Cho $m \ge 2$. Theo @prop:hpbl-derivative, $q$ hyperbolic theo hướng $x^1$, bậc $m - 1$. Theo @prop:hpbl-nested, $\Lambda_{++}(p, x^1) \subseteq \Lambda_{++}(q, x^1)$, và $\Lambda_{++}(p, x^1) = \Lambda_{++}(p, e)$ chứa $x^2, \dots, x^m$. Theo giả thiết quy nạp,
$$ P(x^1, \dots, x^m) = P_q(x^2, \dots, x^m) \ge \prod_{i \ge 2} q(x^i)^{1/(m-1)} . $$
Theo bất đẳng thức then chốt với $a = x^1$, nhân tử thứ $i$ ít nhất bằng $p(x^1)^{1/(m(m-1))} p(x^i)^{1/m}$. Có $m - 1$ nhân tử, nên tích ít nhất bằng $\prod_{i=1}^m p(x^i)^{1/m}$.
:::

::: solution exr:hpbl-branden
(1) $\det(G + t B) = \det G \det(I + t C)$ với $C = G^{-1/2} B G^{-1/2} \succeq 0$. Nếu $\beta_i \ge 0$ là các trị riêng của $C$, thì định thức này bằng $\det G \prod_i (1 + t \beta_i)$, có bậc bằng số các $\beta_i \ne 0$, tức là $\operatorname{rank} C = \operatorname{rank} B$.

(2) $h_M(\mathbf{1} + t \mathbf{1}_S) = \sum_B (1 + t)^{\lvert B \cap S \rvert}$. Mọi số hạng đều có hệ số dương, nên bậc là $\max_B \lvert B \cap S \rvert$, và số này bằng $r_M(S)$ theo một sự kiện cơ bản về matroid [@branden2011, eq. (4)].

(3) Với $G = \sum_i B_i$ và $B_S = \sum_{i \in S} B_i$, ta có $h_M(\mathbf{1} + t \mathbf{1}_S)^N = \det(G + t B_S)$. Theo (1) và (2), $N r_M(S) = \operatorname{rank} B_S$. Nếu $B_S v = 0$, thì $\sum_{i \in S} v^* B_i v = 0$, trong đó $v^*$ là chuyển vị liên hợp của $v$. Mỗi số hạng bằng $0$, và $B_i v = 0$ vì $\lVert B_i^{1/2} v \rVert^2 = 0$. Vậy $\ker B_S = \bigcap_{i \in S} \ker B_i$. Lấy phần bù trực giao, $\operatorname{range} B_S = \sum_{i \in S} \operatorname{range} B_i$.

(4) Đặt $W = A \cap B$, $I_C = d(AC) + d(BC) - d(ABC) - d(C)$ và $I_D = d(AD) + d(BD) - d(ABD) - d(D)$. Vì $d(A) + d(B) - d(AB) = \dim(A \cap B)$ và $d(C) + d(D) - d(CD) = \dim(C \cap D)$, chuyển vế các số hạng biến bất đẳng thức thành
$$ \dim W \le I_C + I_D + \dim(C \cap D) . $$
Trước hết, $I_C$ bằng $\dim((A + C) \cap (B + C)) - \dim C$. Giao này chứa $W + C$, nên $I_C \ge \dim(W + C) - \dim C = \dim W - \dim(W \cap C)$. Tương tự, $I_D \ge \dim W - \dim(W \cap D)$. Cuối cùng $W \cap C \cap D \subseteq C \cap D$, và
$$ \dim(W \cap C \cap D) = \dim(W \cap C) + \dim(W \cap D) - \dim\big( (W \cap C) + (W \cap D) \big) . $$
Không gian cuối cùng nằm trong $W$, nên $\dim(C \cap D) \ge \dim(W \cap C) + \dim(W \cap D) - \dim W$. Cộng ba cận lại ta được $\dim W$.

(5) Với $t \ge 0$, ta có $h_{V_8}(\mathbf{1} + t \delta_i) > 0$, vì $h_{V_8}$ là một tổng các đơn thức có hệ số $1$. Do đó $\det(I + t A_i) \ne 0$ với $t \ge 0$, và $A_i$ không có trị riêng âm. Đặt $P = \sum_i A_i$. Vì $h_{V_8}$ thuần nhất bậc 4, $\det(I + t P) = (1 + t)^{4 N}$. Do đó $P$ có trị riêng $1$ với bội $4 N$, và các trị riêng khác của nó bằng $0$. Vậy $P$ là phép chiếu trực giao lên một không gian $R$ có số chiều $4 N$.

Từ $0 \preceq A_i \preceq P$ suy ra $A_i$ bằng $0$ trên $R^\perp$, và do đó nó ánh xạ $R$ vào $R$. Gọi $A_i'$ là ma trận của $A_i$ trên $R$ trong một cơ sở trực chuẩn của $R$. Khi đó $\sum_i A_i' = I$ và $\det(I + \sum_i x_i A_i) = \det(I + \sum_i x_i A_i') = \det(\sum_i (1 + x_i) A_i')$. Với $y = x + \mathbf{1}$, điều này có nghĩa là $h_{V_8}(y)^N = h_{V_8}(\mathbf{1})^N \det(\sum_i y_i A_i')$. Các ma trận $A_i'$ có $4 N$ hàng, nên $B_i = h_{V_8}(\mathbf{1})^{1/4} A_i'$ cho $h_{V_8}(y)^N = \det(\sum_i y_i B_i)$. Ở đây $B_i \succeq 0$ và $\sum_i B_i = h_{V_8}(\mathbf{1})^{1/4} I \succ 0$.

(6) Giả sử $f^N$ có một biểu diễn như trong (5), và lấy các ma trận $B_i$ của (5). Đặt $V_i = \operatorname{range} B_i$ và $A = \sum_{i \in S_3} V_i$, $B = \sum_{i \in S_4} V_i$, $C = \sum_{i \in S_1} V_i$, $D = \sum_{i \in S_2} V_i$. Theo (3), số chiều của một tổng các không gian này bằng $N$ nhân với hạng của hợp tương ứng. Vế trái của (4) là $N (2 + 2 + 4 + 4 + 4) = 16 N$, và vế phải là $N (3 + 3 + 3 + 3 + 3) = 15 N$. Điều này mâu thuẫn với (4), và nó chứng minh khẳng định thứ hai của @thm:hpbl-branden.
:::

::: solution exr:hpbl-lean
Theo `charpoly_eq`, đa thức đặc trưng là $\prod_i (t - \lambda_i)$ với các trị riêng thực $\lambda_i$, nên một nghiệm phức $z$ bằng một $\lambda_i$ nào đó.
```lean
theorem hpbl_det_hyperbolic {n : Type*} [Fintype n] [DecidableEq n]
    (X : Matrix n n ℝ) (hX : X.IsHermitian) (z : ℂ)
    (hz : (X.charpoly.map (algebraMap ℝ ℂ)).IsRoot z) : z.im = 0 := by
  rw [hX.charpoly_eq] at hz
  simp only [Polynomial.map_prod, Polynomial.map_sub, Polynomial.map_X, Polynomial.map_C,
    Polynomial.IsRoot, Polynomial.eval_prod, Polynomial.eval_sub, Polynomial.eval_X,
    Polynomial.eval_C] at hz
  obtain ⟨i, -, hi⟩ := Finset.prod_eq_zero_iff.mp hz
  rw [sub_eq_zero.mp hi]
  simp
```
:::
