---
title: Lời giải
source: content/N7-functional-analysis/04-hahn-banach/solutions.md
source_hash: "7c166fa5"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hahn-examples
1. $\lVert (t, t) \rVert_\infty = |t|$, nên $\lVert f \rVert = 1$. Một mở rộng là $F(x, y) = a x + b y$ với $a + b = 1$, và chuẩn của nó là $|a| + |b|$. Chuẩn này bằng $1$ đúng khi $a, b \ge 0$. Vậy các mở rộng là $F = (a, 1 - a)$ với $0 \le a \le 1$, cả một đoạn thẳng.
2. $\lVert (t, t) \rVert_1 = 2 |t|$, nên $\lVert f \rVert = \frac12$. Một mở rộng $F = (a, b)$ với $a + b = 1$ có chuẩn $\max(|a|, |b|) \ge \frac12 (a + b) = \frac12$, với dấu bằng chỉ khi $a = b = \frac12$. Vậy mở rộng là duy nhất.
3. Đặt $L = \lim x$. Nếu $L \ge 0$ thì $|x_k - y_k| = |x_k + 1| \to L + 1 \ge 1$ theo các $k$ chẵn. Nếu $L < 0$ thì $|x_k - y_k| = |x_k - 1| \to 1 - L > 1$ theo các $k$ lẻ. Trong cả hai trường hợp, $\lVert x - y \rVert_\infty \ge 1$.
:::

::: answer chk:hahn-analytic
1. $|x| + 2|y|$ là một chuẩn, nên nó dưới tuyến tính. $\max(x, 0)$ dưới tuyến tính, vì là cực đại của hai ánh xạ tuyến tính. $x^2 + y^2$ thì không, vì nhân đôi $(x, y)$ làm nó nhân lên $4$ lần. $|x - y| - x$ dưới tuyến tính, vì là tổng của một nửa chuẩn và một ánh xạ tuyến tính.
2. $p(t, 0) = \max(t, 0)$. Chặn $\varphi t \le \max(t, 0)$ với $t > 0$ cho $\varphi \le 1$, và với $t < 0$ cho $\varphi \ge 0$. Vậy $0 \le \varphi \le 1$. Với $\varphi = \frac12$, $b = \inf_t (\max(t, 1) - \frac{t}{2}) = \frac12$, đạt tại $t = 1$, và $a = \sup_t (\frac{t}{2} - \max(t, -1)) = \frac12$, đạt tại $t = -1$. Vậy $c = \frac12$ là giá trị duy nhất, và $F(x, y) = \frac12 (x + y)$.
3. Để chứng tỏ hợp $N_1$ là một không gian con và $g_1$ xác định tốt. Hai cặp của một xích so sánh được với nhau, nên hai vectơ của $N_1$ nằm trong cùng một không gian con của xích, và hai cặp cho cùng một giá trị tại một điểm chung.
:::

::: answer chk:hahn-normed
1. Chuẩn đối ngẫu là $\lVert \cdot \rVert_1$. Với $x_0 = (1, 1)$ ta cần $|a| + |b| = 1$ và $a + b = 1$, nên các phiếm hàm đạt chuẩn là $(a, 1 - a)$ với $0 \le a \le 1$. Với $x_0 = (1, 0)$ ta cần $a = 1$, nên $b = 0$, và $(1, 0)$ là phiếm hàm duy nhất.
2. Đúng với các $a$ chỉ có hữu hạn số hạng $a_k \ne 0$. Với $a$ như vậy, dấu của các $a_k$ lập thành một $x \in c_0$ với $\varphi_a(x) = \lVert a \rVert_1$. Nếu có vô hạn $a_k \ne 0$, giá trị $\pm \lVert a \rVert_1$ đòi hỏi $x_k = \pm \operatorname{sgn} a_k$ với mọi $k$ đó, với cùng một dấu, và $x$ này không nằm trong $c_0$.
3. $M \subseteq \overline{M}$ cho $(\overline{M})^0 \subseteq M^0$. Một $f$ bị chặn bằng $0$ trên $M$ thì bằng $0$ trên $\overline{M}$, do tính liên tục. Vậy $M^0 \subseteq (\overline{M})^0$.
:::

::: answer chk:hahn-bidual
1. $J$ là ánh xạ đồng nhất. Phiếm hàm $J x$ biến $a \in X^*$ thành $\langle a, x \rangle$, nên nó được cho bởi vectơ $x$ trong phép ghép cặp, và chuẩn của nó là $\lVert x \rVert_1$.
2. $\Phi(\varphi_a) = \sum_k a_k k/(k + 1)$. Nếu $\Phi = J x$ với $x \in c_0$ thì $x_k = \Phi(\varphi_{e_k}) = k/(k + 1)$. Dãy này tiến tới $1$, nên nó không nằm trong $c_0$.
3. Đối ngẫu $X^*$ đầy đủ, nên $X^{**}$ là một không gian Banach (@prop:bop-dual-complete). Theo @prop:hahn-bidual-isometry, $J$ là một phép đẳng cự từ $X$ lên $J(X)$. Nếu $X$ đầy đủ thì $J(X)$ đầy đủ, nên nó đóng trong $X^{**}$. Nếu $J(X)$ đóng thì nó đầy đủ, vì là một tập con đóng của một không gian Banach. Một dãy Cauchy $(x_n)$ trong $X$ cho dãy Cauchy $(J x_n)$, dãy này hội tụ tới một $J x$ nào đó. Khi đó $\lVert x_n - x \rVert = \lVert J x_n - J x \rVert \to 0$, nên $X$ đầy đủ.
:::

::: answer chk:hahn-minkowski
1. Với đĩa, $x \in t C$ đúng khi $\lVert x \rVert_2 \le 2 t$, nên $p_C(x) = \lVert x \rVert_2/2$. Với nửa mặt phẳng, $(x, y) \in t C$ đúng khi $x < t$, nên $p_C(x, y) = \max(x, 0)$. Cỡ $p_C$ này bằng $0$ trên nửa mặt phẳng $x \le 0$.
2. $p_C(-2, 3) = \max(2, -3, 1) = 2$. Tia rời khỏi $C$ tại $(-2, 3)/2 = (-1, \frac32)$, trên cạnh $x = -1$.
3. Nó chứa đĩa bán kính $\frac12$ tâm $0$, nên nó hút. Nó không cân: $(1.2, 0)$ nằm trong nó, nhưng $(-1.2, 0)$ thì không.
:::

::: answer chk:hahn-separation
1. Trên đĩa đơn vị mở, $2 x + y < \sqrt5$, và $\sqrt5$ là cận trên đúng. Tại $(2, 1)$ giá trị là $5$. Vậy đường thẳng tách khi $\sqrt5 \le c \le 5$.
2. Các tập con lồi đóng khác rỗng của $\mathbb{R}$ là các khoảng đóng. Nếu $A$ và $B$ rời nhau thì một tập nằm bên trái tập kia, chẳng hạn $A \subseteq (-\infty, \alpha]$ và $B \subseteq [\beta, \infty)$ với $\alpha = \sup A$ và $\beta = \inf B$. Khi đó $\alpha \in A$ và $\beta \in B$, nên $\alpha < \beta$, và $c = \frac12 (\alpha + \beta)$ tách chặt. Trong $\mathbb{R}^2$, hai tập ở hình bên phải của @fig:hahn-strict không tách chặt được: tập các điểm có $x y \ge 1$ và $x > 0$, và nửa mặt phẳng $y \le 0$.
3. Để tìm một giá trị nhỏ nhất $2 \delta > 0$ của khoảng cách tới $A$ trên $B$. Không có tính compact thì cận dưới đúng có thể bằng $0$, như ở hình bên phải của @fig:hahn-strict.
:::

::: answer chk:hahn-banach-limit
1. Giả sử một cửa sổ gồm $n$ số hạng chứa các lũy thừa $2^i < 2^{i+1} < \dots < 2^{i+m-1}$. Khi đó $2^i (2^{m-1} - 1) \le n - 1$, nên $2^{m-1} \le n$ và $m \le 1 + \log_2 n$. Như trong @ex:hahn-squares, $0 \le L(x) \le (1 + \log_2 n)/n$ với mọi $n$, nên $L(x) = 0$.
2. Không. Cho $x$ là dãy của @ex:hahn-squares và $y = -x$. Khi đó $\limsup x_k = 1$ và $\limsup y_k = 0$, vì $y \le 0$ và $y_k = 0$ với mọi $k$ không là số chính phương. Nhưng $x + y = 0$, nên $\limsup (x_k + y_k) = 0 \ne 1$.
3. $x - y$ chỉ có hữu hạn số hạng $\ne 0$, nên nó nằm trong $c_0$, và $L(x - y) = 0$ theo @thm:hahn-banach-limit-exists.
:::

::: answer chk:hahn-link-c4
1. Nón $K = \{ A x : x \ge 0 \}$ đóng và lồi, và $b \notin K$. @cor:hahn-closed-convex cho một $y$ với $\sup_{z \in K} \langle y, z \rangle < \langle y, b \rangle$. Vì $K$ là một nón chứa $0$, cận trên đúng bằng $0$. Vậy $\langle A^T y, x \rangle \le 0$ với mọi $x \ge 0$, tức là $A^T y \le 0$, và $\langle y, b \rangle > 0$. Vectơ $-y$ là nghiệm của hệ còn lại trong bổ đề Farkas.
2. Ảnh của $T$ chứa mọi dãy chỉ có hữu hạn số hạng $\ne 0$, nên nó trù mật trong $\ell^2$. Nhưng nó không chứa $b = (1/k)_k$, vì $T x = b$ buộc $x = \mathbf{1}$. Vậy ảnh không đóng.
3. Trong $\mathbb{R}^n$ thì không. Một tập lồi khác rỗng có điểm trong tương đối với bao afin của nó, và C4 tách hai tập lồi khác rỗng rời nhau bất kỳ (@prop:cvxs-disjoint-separation). Trong số chiều vô hạn, điều kiện đó là cần thiết, như @ex:hahn-dense-subspace cho thấy.
:::

## Bài tập

::: solution exr:hahn-extensions-r3
Với $\lVert \cdot \rVert_1$, $\lVert (t, t, 0) \rVert_1 = 2 |t|$, nên $\lVert f \rVert = \frac12$. Một mở rộng $F = (\alpha, \beta, \gamma)$ có $\alpha + \beta = 1$ và chuẩn $\max(|\alpha|, |\beta|, |\gamma|) \ge \frac12 (\alpha + \beta) = \frac12$. Dấu bằng xảy ra đúng khi $\alpha = \beta = \frac12$ và $|\gamma| \le \frac12$. Với $p = \frac12 \lVert \cdot \rVert_1$ và $x_0 = (0, 0, 1)$, @prop:hahn-one-step cho $b = \inf_t (|t| + \frac12 - t) = \frac12$ và $a = \sup_t (t - |t| - \frac12) = -\frac12$. Vậy khoảng $[-\frac12, \frac12]$ là tập các giá trị cho phép $c = F(x_0) = \gamma$.

Với $\lVert \cdot \rVert_2$, $\lVert f \rVert = 1/\sqrt2$. Một mở rộng $F = (\alpha, \beta, \gamma)$ có $\alpha + \beta = 1$ và $\alpha^2 + \beta^2 + \gamma^2 \ge \frac12 (\alpha + \beta)^2 = \frac12$, với dấu bằng chỉ khi $\alpha = \beta = \frac12$ và $\gamma = 0$. Vậy mở rộng $(\frac12, \frac12, 0)$ là duy nhất.
:::

::: solution exr:hahn-gauge-square
Hình vuông là hình cầu đơn vị đóng của $\lVert \cdot \rVert_\infty$, nên cỡ của nó là $\lVert \cdot \rVert_\infty$ theo phần 5 của @prop:hahn-gauge. Với hình hộp, $t C$ được cho bởi $-t \le x \le 2 t$ và $-3 t \le y \le t$. Vậy $p_C(x, y) = \max(-x, x/2, -y/3, y)$. Các giá trị là $p_C(4, 0) = 2$, $p_C(-1, -1) = 1$ và $p_C(1, 2) = 2$. Nó không là một nửa chuẩn, vì $p_C(-4, 0) = 4 \ne p_C(4, 0)$.
:::

::: solution exr:hahn-banach-limit-alternating
$x + S^* x = \mathbf{1}$, nên $L(x) + L(S^* x) = 1$, và $L(S^* x) = L(x)$ cho $L(x) = \frac12$. Với $y$, $S^* y = -y$, nên $L(y) = L(S^* y) = -L(y)$, và $L(y) = 0$.
:::

::: solution exr:hahn-sublinear-check
1. Dưới tuyến tính: $\sup_k (x_k + y_k) \le \sup_k x_k + \sup_k y_k$, và $\sup_k t x_k = t \sup_k x_k$ với $t \ge 0$.
2. Không dưới tuyến tính. Với $x = (0, 1, 1, 1, \ldots)$ và $y = (1, 0, 1, 1, \ldots)$, $p(x) = p(y) = 0$ nhưng $p(x + y) = 1$.
3. Dưới tuyến tính, vì là tổng của nửa chuẩn $\limsup_k |x_k|$ và ánh xạ tuyến tính $x_1$.
4. Không dưới tuyến tính. Mỗi $p$ dưới tuyến tính đều có $p(x) + p(-x) \ge p(0) = 0$, nhưng ở đây $p(e_2) + p(-e_2) = -2$.
5. Dưới tuyến tính, vì nó là một nửa chuẩn. Nó hữu hạn, vì nó không vượt quá $\lVert x \rVert_\infty$.
:::

::: solution exr:hahn-complex-real
1. $(2 + i)(x + i y) = (2x - y) + i (x + 2y)$, nên $u(x, y) = 2x - y$. Vì $i z = -y + i x$, $u(i z) = -2y - x$, và $u(z) - i u(i z) = (2x - y) + i (x + 2y) = f(z)$.
2. $|u(x)| \le |f(x)|$ cho $\lVert u \rVert \le \lVert f \rVert$. Viết $f(x) = |f(x)| e^{i \theta}$. Như trong chứng minh của @thm:hahn-complex, $|f(x)| = f(e^{-i \theta} x) = u(e^{-i \theta} x) \le \lVert u \rVert \lVert x \rVert$. Vậy $\lVert f \rVert \le \lVert u \rVert$. Trong phần 1, $\lVert f \rVert = |2 + i| = \sqrt5$, và $u$ trên $\mathbb{R}^2$ với chuẩn Euclid có chuẩn $\lVert (2, -1) \rVert_2 = \sqrt5$.
3. Cho $X$ là một không gian định chuẩn phức. Nếu $M$ là một không gian con và $f \in M^*$, áp dụng @thm:hahn-complex với nửa chuẩn $p(x) = \lVert f \rVert \lVert x \rVert$. Định lý cho $F$ với $|F| \le p$, nên $\lVert F \rVert = \lVert f \rVert$. Với $x_0 \ne 0$, đặt $g(\lambda x_0) = \lambda \lVert x_0 \rVert$ trên $\mathbb{C} x_0$. Khi đó $|g(\lambda x_0)| = \lVert \lambda x_0 \rVert$, nên $\lVert g \rVert = 1$, và mở rộng $f$ của nó có $\lVert f \rVert = 1$ và $f(x_0) = \lVert x_0 \rVert$.
:::

::: solution exr:hahn-dual-separable-apps
1. Nếu $(\ell^\infty)^*$ khả li thì $\ell^\infty$ khả li theo @prop:hahn-dual-separable. Điều này mâu thuẫn với @prop:bsp-ellinfty-nonseparable.
2. $|u(s) - u(t)| \le 2 \lVert u \rVert_\infty$, nên $\lVert \delta_s - \delta_t \rVert \le 2$. Một hàm liên tục $u$ với $\lVert u \rVert_\infty = 1$, $u(s) = 1$ và $u(t) = -1$ cho dấu bằng. Các hình cầu mở bán kính $1$ tâm tại các $\delta_t$ rời nhau, và có không đếm được hình cầu như vậy. Một tập con trù mật của $C[0, 1]^*$ gặp mỗi hình cầu, nên nó không đếm được. Nhưng $C[0, 1]$ khả li, nhờ các đa thức hệ số hữu tỉ. Vậy chiều ngược lại của @prop:hahn-dual-separable lại sai.
3. $(\ell^1)^* = \ell^\infty$ một cách đẳng cự, nên $(\ell^1)^{**}$ đẳng cự với $(\ell^\infty)^*$, không gian này không khả li theo phần 1. Ảnh $J(\ell^1)$ đẳng cự với $\ell^1$, nên nó khả li. Do đó $J(\ell^1) \ne (\ell^1)^{**}$.
:::

::: solution exr:hahn-distance-plane
1. Đặt $M = \ker f$, và chọn $x_1$ với $f(x_1) = 1$. Với $g \in M^0$ và $x \in X$, $x - f(x) x_1 \in M$, nên $g(x) = g(x_1) f(x)$. Vậy $M^0 = \{ \lambda f \}$, và $\lVert \lambda f \rVert \le 1$ nghĩa là $|\lambda| \le 1/\lVert f \rVert$. Theo @prop:hahn-distance, $\operatorname{dist}(x_0, M) = \max \lambda f(x_0) = |f(x_0)|/\lVert f \rVert$.
2. $f(x_0) = 5$. Với $\lVert \cdot \rVert_1$, $\lVert \cdot \rVert_2$ và $\lVert \cdot \rVert_\infty$, các chuẩn đối ngẫu của $f = (1, 2)$ là $\lVert (1, 2) \rVert_\infty = 2$, $\lVert (1, 2) \rVert_2 = \sqrt5$ và $\lVert (1, 2) \rVert_1 = 3$. Vậy các khoảng cách là $\frac52$, $\sqrt5$ và $\frac53$.
3. Với $\lVert \cdot \rVert_1$: $(3, -\frac32)$, vì $x_0 - (3, -\frac32) = (0, \frac52)$. Với $\lVert \cdot \rVert_2$: $(2, -1)$, vì $x_0 - (2, -1) = (1, 2)$ có độ dài $\sqrt5$. Với $\lVert \cdot \rVert_\infty$: $(\frac43, -\frac23)$, vì $x_0 - (\frac43, -\frac23) = (\frac53, \frac53)$. Cả ba điểm đều nằm trên đường thẳng.
:::

::: solution exr:hahn-banach-limit-periodic
1. $x + S^* x + (S^*)^2 x = 3 \cdot \mathbf{1}$, vì mỗi khối $0, 1, 2$ được xoay vòng. Vậy $3 L(x) = 3$ và $L(x) = 1$.
2. $\sum_{j < n} (S^*)^j x = (x_1 + \dots + x_n) \mathbf{1}$, nên $n L(x) = x_1 + \dots + x_n$.
3. Đặt $x = (1, 0, 1, 0, \ldots)$ và $y = S^* x = (0, 1, 0, 1, \ldots)$. Khi đó $x y = 0$, nên $L(x y) = 0$, trong khi $L(x) L(y) = \frac14$ theo phần 2.
:::

::: solution exr:hahn-unique-strictly-convex
1. Cho $f$ là một phiếm hàm bị chặn trên một không gian con $M$. Nếu $f = 0$, mở rộng duy nhất có chuẩn $0$ là $0$. Ngược lại, ta có thể giả sử $\lVert f \rVert = 1$. Cho $F_1 \ne F_2$ là các mở rộng có chuẩn $1$. Khi đó $G = \frac12 (F_1 + F_2)$ mở rộng $f$, nên $\lVert G \rVert \ge 1$. Nhưng $X^*$ lồi chặt, nên $\lVert G \rVert < 1$. Đây là một mâu thuẫn.
2. $(\ell^p)^*$ đẳng cự với $\ell^q$ với $1 < q < \infty$ (@thm:bop-dual-ellp). Theo @prop:bsp-clarkson, $\ell^q$ lồi đều, nên nó lồi chặt. Phần 1 áp dụng được.
3. Các mở rộng là $\varphi_b$ với $b \in \ell^\infty$, $b_1 = 1$ và $|b_k| \le 1$ với $k \ge 2$, vì $\lVert \varphi_b \rVert = \lVert b \rVert_\infty$ (@thm:bop-dual-ell1). Có vô hạn mở rộng như vậy.
:::

::: solution exr:hahn-projection-norm
1. Cho $f$ là một phiếm hàm đạt chuẩn của $x_0$ (@thm:hahn-norming), và đặt $P x = f(x) x_0/\lVert x_0 \rVert$. Khi đó $P x_0 = x_0$, nên $P^2 = P$, với ảnh là $\mathbb{R} x_0$. Ngoài ra $\lVert P x \rVert = |f(x)| \le \lVert x \rVert$, và $\lVert P x_0 \rVert = \lVert x_0 \rVert$. Vậy $\lVert P \rVert = 1$.
2. $\lVert x_0 \rVert_\infty = 1$, và $\delta_1(u) = u(1)$ có $\lVert \delta_1 \rVert = 1$ và $\delta_1(x_0) = 1$. Vậy $P u = u(1) \, t$ là một phép chiếu có chuẩn $1$.
3. $g(u) = 2 \int_0^1 u$ có $g(x_0) = 1$, nên $P^2 = P$ với ảnh là $\mathbb{R} x_0$. Khi đó $\lVert P u \rVert_\infty = 2 |\int_0^1 u| \le 2 \lVert u \rVert_\infty$, với dấu bằng khi $u = 1$. Vậy $\lVert P \rVert = 2$.
:::

::: solution exr:hahn-compute
1. `Gauge` cho $p_C(3, 3) = 2.25$, $p_C(-2, 0) = 2$, $p_C(1, 1) = 0.75$ và $p_C(0, -3) = 2$. Tính tay tại $(1, 1)$: năm cạnh cho $(a_i, b_i) = ((2, 1), 4)$, $((-1, 2), 3)$, $((-2, 0), 2)$, $((-1, -2), 3)$ và $((2, -1), 4)$. Các thương tại $(1, 1)$ là $\frac34$, $\frac13$, $-1$, $-1$ và $\frac14$, và thương lớn nhất là $\frac34$.
2. Với sáu vectơ $\pm e_i$, `OneStep` cho khoảng $[0, 0]$ với $x_0 = e_3$ và $[0, 1]$ với $x_0 = e_1$. Một mở rộng $F = (a, b, c)$ có chuẩn $1$ thỏa mãn $a + b = 1$ và $|a| + |b| + |c| = 1$. Vậy $c = 0$ và $a, b \ge 0$: các mở rộng là $(a, 1 - a, 0)$ với $0 \le a \le 1$, khớp với cả hai khoảng.
3. `Separate` cho $z = (-2, -1)$ và $c = -8.5$. Vậy $f(x, y) = -2x - y$, và đường thẳng là $2x + y = 8.5$. Trên $P$ các giá trị của $2x + y$ không vượt quá $6$, và trên $Q$ chúng ít nhất bằng $11$. Khoảng cách giữa hai bao lồi là $\lvert z \rvert = \sqrt5 = 5/\lVert (2, 1) \rVert_2$. Sau khi thêm $(2, 1)$ vào $Q$, chương trình báo rằng hai bao lồi giao nhau. Thật vậy, $(2, 1) = \frac13 (3, 0) + \frac12 (2, 2) + \frac16 (0, 0)$ nằm trong bao lồi của $P$.
:::

::: solution exr:hahn-lean
Trong Mathlib, `exists_dual_vector` là phần 2 của @thm:hahn-norming. Chứng minh của nó dùng `exists_extension_norm_eq`, mở rộng có cùng chuẩn. Với hai điểm, áp dụng nó cho `x - y`.

```lean
import Mathlib.Analysis.Normed.Module.HahnBanach

variable {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E]

example (x : E) (hx : x ≠ 0) : ∃ g : StrongDual ℝ E, ‖g‖ = 1 ∧ g x = ‖x‖ :=
  exists_dual_vector ℝ x (norm_ne_zero_iff.mpr hx)

example (x y : E) (h : x ≠ y) : ∃ g : StrongDual ℝ E, g x ≠ g y := by
  obtain ⟨g, -, hg⟩ := exists_dual_vector ℝ (x - y) (norm_ne_zero_iff.mpr (sub_ne_zero.mpr h))
  refine ⟨g, fun hxy => ?_⟩
  have h0 : g (x - y) = 0 := by rw [map_sub, hxy, sub_self]
  rw [hg] at h0
  exact h (sub_eq_zero.mp (norm_eq_zero.mp h0))
```

Mã đã được kiểm tra với Lean 4.36.0 và Mathlib.
:::

::: solution exr:hahn-minimal-sublinear
1. Từ $f(m) \ge -p(-m)$ và $p(-m) \le p(-x) + p(x - m)$ ta được $p(x - m) + f(m) \ge -p(-x)$, nên $p'$ nhận giá trị thực. Với $s > 0$, phép thế $m = s m'$ cho $p'(s x) = s \, p'(x)$, và $p'(0) = 0$. Với $m_1, m_2 \in M$,
$$ p(x + y - m_1 - m_2) + f(m_1 + m_2) \le \big( p(x - m_1) + f(m_1) \big) + \big( p(y - m_2) + f(m_2) \big) , $$
và lấy cận dưới đúng cho $p'(x + y) \le p'(x) + p'(y)$. Lựa chọn $m = 0$ cho $p' \le p$. Với $m' \in M$, $p(m' - m) + f(m) \ge f(m' - m) + f(m) = f(m')$, và $m = m'$ cho giá trị $f(m')$. Vậy $p' = f$ trên $M$. Một $F \le p'$ tuyến tính có $F \le f$ trên $M$, và $F(-m) \le f(-m)$ cho $F \ge f$. Vậy $F = f$ trên $M$.
2. Cho $\mathcal{C}$ là một xích các $q \le p'$ dưới tuyến tính, và $q_0 = \inf_{\mathcal{C}} q$. Mỗi $q$ có $q(x) \ge -q(-x) \ge -p'(-x)$, nên $q_0$ nhận giá trị thực. Nó thuần nhất dương. Với $x, y$ và $\varepsilon > 0$, chọn $q_1, q_2 \in \mathcal{C}$ với $q_1(x) < q_0(x) + \varepsilon$ và $q_2(y) < q_0(y) + \varepsilon$, và cho $q$ là hàm nhỏ hơn trong hai hàm đó. Khi đó $q_0(x + y) \le q(x) + q(y) < q_0(x) + q_0(y) + 2 \varepsilon$. Vậy $q_0$ là một cận dưới nằm trong họ, và bổ đề Zorn cho một $q$ tối tiểu.
3. Từ $q(y + t x_0) \ge t q(x_0) - q(-y)$, $q_1$ nhận giá trị thực. Tính thuần nhất dương suy ra từ $t = s t'$. Với $y, z$ và $t, u \ge 0$,
$$ q(y + z + (t + u) x_0) - (t + u) q(x_0) \le \big( q(y + t x_0) - t q(x_0) \big) + \big( q(z + u x_0) - u q(x_0) \big) , $$
nên $q_1$ dưới cộng tính. Lựa chọn $t = 0$ cho $q_1 \le q$. Do tính tối tiểu, $q_1 = q$. Lựa chọn $t = 1$ cho $q(-x_0) = q_1(-x_0) \le q(0) - q(x_0) = -q(x_0)$. Cùng với $q(x_0) + q(-x_0) \ge q(0) = 0$, dấu bằng xảy ra.
4. Theo phần 3, $q(-x) = -q(x)$ với mọi $x$. Vậy $q(x + y) = -q(-x - y) \ge -q(-x) - q(-y) = q(x) + q(y)$, và $q$ cộng tính. Cùng với $q(t x) = t q(x)$ với $t \ge 0$ và $q(-x) = -q(x)$, $q$ tuyến tính. Khi đó $F = q$ tuyến tính với $F \le p' \le p$, và nó mở rộng $f$ theo phần 1.
:::

::: solution exr:hahn-hilbert-strict
1. $K$ lồi, vì $B$ và $A$ lồi. Cho $b_n - a_n \to k$. Một dãy con của $(b_n)$ hội tụ tới một $b \in B$ nào đó, vì $B$ compact. Theo dãy con đó, $a_n \to b - k$, và $b - k \in A$, vì $A$ đóng. Vậy $k = b - (b - k) \in K$. Vì $A \cap B = \emptyset$, $0 \notin K$.
2. Với $k \in K$ và $0 < \lambda \le 1$, điểm $z + \lambda (k - z)$ nằm trong $K$. Vậy $\lVert z + \lambda (k - z) \rVert^2 \ge \lVert z \rVert^2$, tức là $2 \lambda \langle z, k - z \rangle + \lambda^2 \lVert k - z \rVert^2 \ge 0$. Chia cho $\lambda$ và cho $\lambda \to 0$ để được $\langle z, k \rangle \ge \lVert z \rVert^2$.
3. Với $a \in A$ và $b \in B$, $f(b) - f(a) = \langle z, b - a \rangle \ge \lVert z \rVert^2 > 0$. Vậy $\inf_B f - \sup_A f \ge \lVert z \rVert^2$. Nếu $z = b_0 - a_0$ thì $f(b_0) - f(a_0) = \lVert z \rVert^2$, nên dấu bằng xảy ra. Chứng minh dùng tính đầy đủ của $H$ thông qua @thm:bsp-nearest-point, và không dùng định lý Hahn-Banach nào.
:::

::: solution exr:hahn-ellinfty-annihilator
1. $c_0$ đóng, và $\operatorname{dist}(\mathbf{1}, c_0) = 1$, theo @ex:hahn-dist-c0. Theo @prop:hahn-distance, có một $g \in c_0^0$ với $\lVert g \rVert \le 1$ và $g(\mathbf{1}) = 1$. Khi đó $\lVert g \rVert \ge g(\mathbf{1})/\lVert \mathbf{1} \rVert_\infty = 1$.
2. $g(e_k) = 0$ với mọi $k$. Nếu $g = \varphi_b$ thì $b_k = 0$ với mọi $k$, nên $g = 0$, mâu thuẫn với $g(\mathbf{1}) = 1$.
3. Với mỗi $n$, dãy $x$ gồm dấu của $b_1, \dots, b_n$, theo sau là các số không, có $\lVert x \rVert_\infty \le 1$ và $f(x) = \sum_{k \le n} |b_k|$. Vậy $\sum_{k \le n} |b_k| \le \lVert f \rVert$, và $b \in \ell^1$. Phiếm hàm $h = f - \varphi_b$ bằng $0$ tại mỗi $e_k$, nên cũng vậy trên $c_{00}$, và do đó trên bao đóng $c_0$ của nó. Nếu $\varphi_b + h = \varphi_{b'} + h'$, các giá trị tại $e_k$ cho $b = b'$, và khi đó $h = h'$.
:::

::: solution exr:hahn-separable-dominated
1. $p(x) \le p(y) + p(x - y) \le p(y) + C \lVert x - y \rVert$, và tương tự khi đổi chỗ $x$ và $y$.
2. Cho $(x_n)$ trù mật, và mở rộng $f$ từng bước lên $M_n = M_{n-1} + \mathbb{R} x_n$ như trong chứng minh của @prop:hahn-separable-case, với $c = b$ ở mỗi bước. Hợp $D$ là một không gian con trù mật với một $F_0 \le p$ tuyến tính. Khi đó $|F_0(x)| \le \max(p(x), p(-x)) \le C \lVert x \rVert$, nên $F_0$ có một mở rộng bị chặn $F$ lên $X$ theo Mục 4.1. Với $x \in X$, chọn $d_j \in D$ với $d_j \to x$. Khi đó $F(d_j) \le p(d_j)$, và cả hai vế đều liên tục, theo phần 1. Vậy $F(x) \le p(x)$.
3. Đáp án là tập các $\varphi_a$ với $a_k \ge 0$ với mọi $k$ và $\sum_k a_k \le 1$. Thật vậy, $F = \varphi_a \le p$ với $x = -e_k$ cho $-a_k \le 0$, và với $x = e_1 + \dots + e_n$ cho $\sum_{k \le n} a_k \le 1$. Ngược lại, mỗi $x \in c_0$ có $\sup_k x_k \ge 0$, vì $x_k \to 0$. Vậy $\sum_k a_k x_k \le (\sum_k a_k) \sup_k x_k \le \sup_k x_k$.
:::

::: solution exr:hahn-moments-1927
1. $|\sum_i a_i c_i| = |f(\sum_i a_i x_i)| \le K \lVert \sum_i a_i x_i \rVert$.
2. Cho $N$ là bao tuyến tính của các $x_i$, và đặt $g(\sum_i a_i x_i) = \sum_i a_i c_i$. Nếu $\sum_i a_i x_i = \sum_i a'_i x_i$, điều kiện với $a_i - a'_i$ cho $\sum_i a_i c_i = \sum_i a'_i c_i$. Vậy $g$ xác định tốt. Nó tuyến tính, với $|g(y)| \le K \lVert y \rVert$. Theo @thm:hahn-norming, nó có một mở rộng $f \in X^*$ với $\lVert f \rVert \le K$, và $f(x_i) = c_i$.
3. Điều kiện nói rằng $|a + b c| \le \max_t |a + b t| = \max(|a|, |a + b|)$ với mọi $a$ và $b$. Trường hợp $(a, b) = (0, 1)$ cho $|c| \le 1$, và $(1, -1)$ cho $|1 - c| \le 1$. Vậy $0 \le c \le 1$. Ngược lại, với $0 \le c \le 1$, $f = \delta_c$ có $\lVert f \rVert = 1$, $f(1) = 1$ và $f(t) = c$. Vậy đáp án là $[0, 1]$.
4. Lấy $a = (0, 1, -1)$, khi đó $\sum_i a_i x_i = t - t^2$, với $\lVert t - t^2 \rVert_\infty = \frac14$. Điều kiện đòi hỏi $|\frac12 - 0| \le \frac14$, điều này sai. Theo phần 1, không có $f$ nào như vậy.
:::

::: solution exr:hahn-invariant-mean-1923
1. Mỗi trung bình đều ít nhất bằng $\inf f$, nên $p(f)$ nhận giá trị thực, và $n = 1$, $a_1 = 0$ cho $p(f) \le \sup f$. Tính thuần nhất với $t \ge 0$ là rõ ràng. Cho $\varepsilon > 0$, và chọn $a_1, \dots, a_n$ cho $f$ và $b_1, \dots, b_m$ cho $g$ sai lệch không quá $\varepsilon$ so với $p(f)$ và $p(g)$. Đặt $F(y) = \frac1n \sum_i f(y + a_i)$ và $G(y) = \frac1m \sum_j g(y + b_j)$. Khi đó
$$ \frac{1}{n m} \sum_{i, j} (f + g)(x + a_i + b_j) = \frac1m \sum_j F(x + b_j) + \frac1n \sum_i G(x + a_i) \le \sup F + \sup G . $$
Vậy $p(f + g) < p(f) + p(g) + 2 \varepsilon$.
2. Với $a_i = i a$ cho $i = 1, \dots, n$, trung bình của $f(x + i a) - f(x + (i + 1) a)$ rút gọn liên tiếp thành $(f(x + a) - f(x + (n + 1) a))/n \le 2 \lVert f \rVert_\infty/n$. Vậy $p(f - \tau_a f) \le 0$.
3. @thm:hahn-dominated với $M = \{0\}$ cho một $L \le p$ tuyến tính. Khi đó $L(f) \le \sup f$ và $L(f) = -L(-f) \ge \inf f$. Theo phần 2, $L(f - \tau_a f) \le 0$. Ngoài ra $\tau_a f - f = g - \tau_{-a} g$ với $g = \tau_a f$, nên $L(\tau_a f - f) \le 0$. Do đó $L(\tau_a f) = L(f)$.
4. $1_{A \cup B} = 1_A + 1_B$ với $A, B$ rời nhau, nên $\mu$ cộng tính hữu hạn. Phép quay $A$ một góc $a$ có hàm chỉ tiêu $\tau_{-a} 1_A$, nên $\mu$ bất biến. $n$ cung $[j/n, (j + 1)/n)$ là các ảnh quay của $[0, 1/n)$, và chúng phân hoạch $[0, 1)$, nên $n \, \mu([0, 1/n)) = L(\mathbf{1}) = 1$. Cung $[0, r/n)$ là hợp của $r$ cung trong số đó, nên độ đo của nó là $r/n$.
:::
