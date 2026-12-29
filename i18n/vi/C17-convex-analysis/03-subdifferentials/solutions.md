---
title: "Lời giải"
source: content/C17-convex-analysis/03-subdifferentials/solutions.md
source_hash: "850d4ea2"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cvsd-opening
1. $f(x) = \sum_n n \cdot n^{-2} = \sum_n 1/n = +\infty$, nên $x \notin \operatorname{dom} f$.
2. Có. $f(x) = \sum_n n^{-3}$ hữu hạn, và ứng viên $y_n = 2 n x_n = 2/n$ thuộc $\ell^2$. Theo @eq:cvsd-opening-gap, khe của nó bằng $0$, nên $y = (2/n)$ là một dưới gradient, và là dưới gradient duy nhất.
3. $N = 100$ cho $\varepsilon_N = 0.0313 < 0.05$, và $\lVert z^{(100)} - x \rVert = 0.0118$.
:::

::: answer chk:cvsd-max-formula
1. $\partial f(0) = [1, 2]$. Các đạo hàm là $f'(0; 1) = 2 = \max_{y \in [1, 2]} y$ và $f'(0; -1) = -1 = \max_{y \in [1, 2]} (-y)$.
2. $\{ 1 \} \times [-1, 1]$, theo @eq:cvsd-norm với chuẩn đối ngẫu $\max(\lvert y_1 \rvert, \lvert y_2 \rvert)$.
3. Ở đây $M = \{ 1 \}$ và $s(1) = 1$, nên $\partial \lVert \cdot \rVert (u) = \{ \delta_1 \}$. Theo @cor:cvsd-gateaux, chuẩn khả vi Gâteaux tại $u$.
:::

::: answer chk:cvsd-calculus
1. $\partial \lvert \cdot \rvert (0) = [-1, 1]$ theo mỗi biến, nên $\partial f(0) = [-1, 1]^2$.
2. $A^* b = (b, -b)$ và $\partial \lvert \cdot \rvert (0) = [-1, 1]$, nên $\partial (f \circ A)(1, 1) = \{ (b, -b) : \lvert b \rvert \le 1 \}$.
3. Cả hai mảnh đều tích cực tại $1$, với các đạo hàm $1$ và $2$. Theo @prop:cvsd-max-rule, $\partial f(1) = [1, 2]$.
:::

::: answer chk:cvsd-epsilon
1. $f^* = \iota_{\{ 3 \}}$, nên khe bằng $0$ tại $y = 3$ và bằng $+\infty$ ở các điểm khác. Vậy $\partial_\varepsilon f(0) = \{ 3 \}$.
2. $f^*(y) = y^2/4$, và khe tại $1$ là $(1 - y/2)^2$. Vậy $\partial_\varepsilon f(1) = [2 - 2 \sqrt{\varepsilon}, 2 + 2 \sqrt{\varepsilon}]$. Tại $d = 1$, tỉ sai phân là $((1 + t)^2 - 1 + \varepsilon)/t = 2 + t + \varepsilon / t$, với giá trị nhỏ nhất $2 + 2 \sqrt{\varepsilon}$ tại $t = \sqrt{\varepsilon}$.
3. Chia bất đẳng thức $\lambda f(u) \ge \lambda f(x) + \langle u - x, y \rangle - \varepsilon$ cho $\lambda$. Kết quả nói rằng $y / \lambda \in \partial_{\varepsilon / \lambda} f(x)$.
:::

::: answer chk:cvsd-ekeland
1. $f(1) = 1 = \inf f + 1$. Phần 1: $\frac14 + \frac12 \le 1$. Phần 2: $\frac12 \le 1$. Phần 3: $w^2 - \frac14 + \lvert w - \frac12 \rvert$ bằng $(w - \frac12)(w + \frac32)$ với $w > \frac12$ và bằng $(\frac12 - w)^2$ với $w < \frac12$, và cả hai đều dương.
2. Khe là $f(1) + f^*(0) - 0 = 1$, nên $\varepsilon$ nhỏ nhất là $1$. Khi đó ta có thể lấy $z = 0$ và $y = 0 \in [-1, 1] = \partial f(0)$, với $\lvert z - 1 \rvert = 1 = \sqrt{\varepsilon}$.
3. Nó áp dụng @thm:cvsd-ekeland trên không gian mêtric $X$, và không gian này phải đầy đủ.
:::

::: answer chk:cvsd-cyclic
1. Không. Hai cặp này cho $(0 - 1)(1 - 0) = -1 < 0$, nên tập không đơn điệu.
2. $f(2, 0) = \max(0, 1, 1) = 1$ và $f(0, 3) = \max(0, 2, 3) = 3$.
3. $f(x) = \frac12 \langle x, A x \rangle$. Gradient của nó là $A x$.
:::

::: answer chk:cvsd-differentiability
1. Tại các điểm với $x_1 x_2 \ne 0$. Tập này mở và trù mật, nên nó là một tập $G_\delta$ trù mật.
2. Không. Tọa độ thứ hai của nó bằng $0$.
3. Tỉ sai phân là $(\delta + \delta - 0)/\delta = 2$ với $h = \pm 1$, nên $\Delta(0, \delta) = 2$ với mọi $\delta$. Nó không dần tới $0$, và $\lvert t \rvert$ không khả vi tại $0$.
:::

::: answer chk:cvsd-duality-mapping
1. Chuẩn đối ngẫu là $\lvert y_1 \rvert + \lvert y_2 \rvert$. $J(1, 0)$ đòi hỏi $\lvert y_1 \rvert + \lvert y_2 \rvert = 1$ và $y_1 = 1$, nên $J(1, 0) = \{ (1, 0) \}$. Ở đây $\lVert (1, 1) \rVert = 1$, nên $J(1, 1)$ đòi hỏi $\lvert y_1 \rvert + \lvert y_2 \rvert = 1$ và $y_1 + y_2 = 1$. Đó là đoạn thẳng từ $(1, 0)$ tới $(0, 1)$.
2. $\lVert x \rVert_4 = 2^{1/4}$ và $J(x) = 2^{(2 - 4)/4} (1, 1) = 2^{-1/2} (1, 1)$. Khi đó $\lVert J(x) \rVert_{4/3} = 2^{-1/2} \cdot 2^{3/4} = 2^{1/4}$ và $\langle x, J(x) \rangle = 2^{1/2} = \lVert x \rVert^2$.
3. Nếu $y \in J(x)$, thì $\lVert t y \rVert = \lvert t \rvert \lVert x \rVert = \lVert t x \rVert$ và $\langle t x, t y \rangle = t^2 \lVert x \rVert^2$, nên $t y \in J(t x)$. Với $t \ne 0$, áp dụng điều này cho cả $1/t$. Với $t = 0$, cả hai vế là $\{ 0 \}$.
:::

## Bài tập

::: solution exr:cvsd-two-corners
Theo @thm:cvsd-sum-rule, $\partial f(t) = \partial \lvert \cdot \rvert (t) + \partial \lvert \cdot - 1 \rvert (t)$. Vậy $\partial f(t) = \{ -2 \}$ với $t < 0$, $[-2, 0]$ tại $t = 0$, $\{ 0 \}$ với $0 < t < 1$, $[0, 2]$ tại $t = 1$, và $\{ 2 \}$ với $t > 1$. Tập $\{ t : 0 \in \partial f(t) \} = [0, 1]$ là tập các điểm cực tiểu, với $\min f = 1$.
:::

::: solution exr:cvsd-euclidean-norm
Chuẩn đối ngẫu cũng là chuẩn Euclid. Theo @ex:cvsd-norm, dưới vi phân tại $0$ là hình cầu đơn vị đóng. Với $x \ne 0$, nó là tập các $y$ với $\lVert y \rVert = 1$ và $\langle x, y \rangle = \lVert x \rVert$. Dấu bằng trong bất đẳng thức Cauchy-Schwarz cho $y = x / \lVert x \rVert$, chính là gradient.
:::

::: solution exr:cvsd-eps-abs
Hàm liên hợp của $\lvert \cdot \rvert$ là $\iota_{[-1, 1]}$, nên khe tại $0$ là $\iota_{[-1, 1]}(y)$, và $\partial_\varepsilon \lvert \cdot \rvert (0) = [-1, 1] = \partial \lvert \cdot \rvert (0)$ với mỗi $\varepsilon$. Với $\iota_{[0, 1]}$, điều kiện là $u y \le \varepsilon$ với $u \in [0, 1]$, tức là $y \le \varepsilon$. Vậy $\partial_\varepsilon \iota_{[0, 1]}(0) = (-\infty, \varepsilon]$, trong khi $\partial \iota_{[0, 1]}(0) = (-\infty, 0]$.
:::

::: solution exr:cvsd-three-pairs
1. Các cặp $(0, 1)$ và $(2, 0)$ cho $(0 - 2)(1 - 0) = -2 < 0$. Tập không đơn điệu, nên nó không đơn điệu tuần hoàn.
2. Các giá trị $y$ không giảm khi $x$ tăng, nên tập đơn điệu, và đơn điệu tuần hoàn theo @prop:cvsd-real-line. Các trọng số $w_{ij} = (x_j - x_i) y_i$ là $w_{01} = w_{02} = 0$, $w_{10} = -1$, $w_{12} = 1$, $w_{20} = -2$, $w_{21} = -1$. Các đường đi dài nhất từ $0$ cho $\varphi_0 = 0$, $\varphi_1 = 0$, $\varphi_2 = 1$, nên $f(x) = \max(0, x - 1, 1 + (x - 2)) = \max(0, x - 1)$. Thật vậy, $0 \in \partial f(0)$, $1 \in [0, 1] = \partial f(1)$ và $1 \in \partial f(2)$.
:::

::: solution exr:cvsd-hilbert-j
Cho $y \in J(x)$. Khi đó $\lVert x - y \rVert^2 = \lVert x \rVert^2 - 2 \langle x, y \rangle + \lVert y \rVert^2 = \lVert x \rVert^2 - 2 \lVert x \rVert^2 + \lVert x \rVert^2 = 0$, nên $y = x$. Và $x \in J(x)$, vì $J(x)$ không rỗng, hoặc bằng cách kiểm tra trực tiếp.
:::

::: solution exr:cvsd-support-subdifferential
1. Với $v \in X^*$, $\sigma_C(v) \ge \langle x, v \rangle = \sigma_C(y) + \langle x, v - y \rangle$. Đây là bất đẳng thức của dưới gradient đối với phần tử $x$ của $X^{**}$.
2. Chuẩn đối ngẫu của $c_0$ là chuẩn của $\ell^1$, nên $\sigma_C = \lVert \cdot \rVert_1$ trên $\ell^1$. Mỗi $y_n \ne 0$, nên @ex:cvsd-ell-one cho $\partial \lVert \cdot \rVert_1 (y) = \{ (\operatorname{sign} y_n) \} = \{ (1, 1, 1, \dots) \}$ trong $(\ell^1)^* = \ell^\infty$. Dãy này không dần tới $0$, nên nó không thuộc $c_0$. Theo @sec:cvsd-duality-mapping, không có $x \in C$ nào với $\langle x, y \rangle = 1$, nên ở đây phần 1 không cho phần tử nào.
:::

::: solution exr:cvsd-max-eigenvalue
Cho $K = \operatorname{conv} \{ v v^{\mathsf T} : \lVert v \rVert = 1 \}$. Đây là bao lồi của một tập compact trong hữu hạn chiều, nên nó compact. Vì $\langle A, v v^{\mathsf T} \rangle = v^{\mathsf T} A v$, ta có $\lambda(A) = \max_{\lVert v \rVert = 1} v^{\mathsf T} A v = \sigma_K(A)$. Cho $X \in \partial \sigma_K(A)$. Các điểm thử $B = 0$ và $B = 2 A$ cho $\langle A, X \rangle = \sigma_K(A)$, và khi đó $\sigma_K(B) \ge \langle B, X \rangle$ với mọi $B$. Theo phần 3 của @prop:csep-support-function, $X \in K$. Cùng với phần 1 của @exr:cvsd-support-subdifferential, ta được $\partial \lambda(A) = \{ X \in K : \langle A, X \rangle = \lambda(A) \}$.

Viết $X = \sum \mu_i v_i v_i^{\mathsf T}$ với $\mu_i > 0$, $\sum \mu_i = 1$ và $\lVert v_i \rVert = 1$. Khi đó $\langle A, X \rangle = \sum \mu_i v_i^{\mathsf T} A v_i \le \lambda(A)$, với dấu bằng khi và chỉ khi mỗi $v_i^{\mathsf T} A v_i = \lambda(A)$. Một vectơ đơn vị $v$ có $v^{\mathsf T} A v = \lambda(A)$ khi và chỉ khi $A v = \lambda(A) v$, theo định lý phổ. Từ đó suy ra công thức. Với $A = I$, mỗi vectơ đơn vị là một vectơ riêng, nên $\partial \lambda(I) = K$. Theo định lý phổ, $K$ là tập các ma trận nửa xác định dương có vết bằng $1$.
:::

::: solution exr:cvsd-total-variation
Cho $D$ là ma trận $(n - 1) \times n$ với $(D u)_i = u_{i+1} - u_i$. Chuẩn $\lVert \cdot \rVert_1$ liên tục, nên @cor:cvsd-chain-rule cho $\partial T(u) = \{ D^{\mathsf T} p : p \in \partial \lVert \cdot \rVert_1 (D u) \}$. Ở đây $p_i = \operatorname{sign}(u_{i+1} - u_i)$ khi số này khác $0$, và $p_i \in [-1, 1]$ trong trường hợp còn lại, và $(D^{\mathsf T} p)_j = p_{j-1} - p_j$ với $p_0 = p_n = 0$. Với $u = (0, 0, 1)$, ta có $D u = (0, 1)$ và $p = (p_1, 1)$, nên $\partial T(u) = \{ (-p_1, p_1 - 1, 1) : \lvert p_1 \rvert \le 1 \}$, đoạn thẳng từ $(1, -2, 1)$ tới $(-1, 0, 1)$.
:::

::: solution exr:cvsd-caristi
Cho $x_0 \in E$, $\varepsilon = \varphi(x_0) - \inf \varphi + 1$ và $\lambda = \varepsilon$. Khi đó @thm:cvsd-ekeland áp dụng được cho $\varphi$ với $\varepsilon / \lambda = 1$, và cho $z$ với $\varphi(w) > \varphi(z) - d(w, z)$ với mọi $w \ne z$. Nếu $T z \ne z$, lấy $w = T z$: khi đó $\varphi(T z) > \varphi(z) - d(T z, z) \ge \varphi(T z)$, một mâu thuẫn. Vậy $T z = z$.
:::

::: solution exr:cvsd-eps-parabola-halfplane
Với $c > 0$, các điểm của $A$ với $t > s^2$ cho giá trị của $s - c t$ nhỏ hơn so với $(s, s^2)$, nên chỉ cần kiểm tra trên parabol. Một chương trình với phép kiểm tra này và $60$ bước chia đôi trên $c \in [0, 10^4]$ cho $c$ nhỏ nhất là $2.5000$, $25.0000$ và $250.0000$ với $\varepsilon = 10^{-1}, 10^{-2}, 10^{-3}$. Các số này khớp với $1/(4 \varepsilon)$ của @sec:cvsd-epsilon, trong đó $s - c s^2$ có giá trị lớn nhất $1/(4c)$ tại $s = 1/(2c)$. Vectơ $(1, -c)$ lớn dần khi $\varepsilon \to 0$, còn tổng của nó với $(0, c) \in \partial_\varepsilon \iota_B(0)$ vẫn là $(1, 0)$.
:::

::: solution exr:cvsd-three-sums
Cho $\bar x \in \operatorname{dom} f_3$ là điểm mà tại đó $f_1$ và $f_2$ hữu hạn và liên tục. Khi đó $\bar x \in \operatorname{dom}(f_2 + f_3)$, nên @thm:cvsd-sum-rule cho $\partial (f_1 + (f_2 + f_3)) = \partial f_1 + \partial (f_2 + f_3)$. Vì $f_2$ hữu hạn và liên tục tại $\bar x \in \operatorname{dom} f_3$, định lý này cho $\partial (f_2 + f_3) = \partial f_2 + \partial f_3$.
:::

::: solution exr:cvsd-derivative-continuous
Với $s < t$ trong $I$, ta có $f'_+(s) \le f'_-(t)$, và $f'_-(t) \le f'_+(t)$. Cho $t \in I$ và $s > t$. Với $r > s$, $f'_+(s) \le (f(r) - f(s))/(r - s)$. Cho $s \downarrow t$: theo tính liên tục của $f$, $\limsup_{s \downarrow t} f'_+(s) \le (f(r) - f(t))/(r - t)$, và $r \downarrow t$ cho giới hạn trên này không vượt quá $f'_+(t)$. Cận $f'_+(s) \ge f'_+(t)$ đúng với $s > t$, nên $f'_+(s) \to f'_+(t)$ khi $s \downarrow t$. Tương tự, $f'_-(s) \to f'_-(t)$ khi $s \uparrow t$. Bây giờ cho $t \in D$ và $s \in D$. Khi đó $f'(s) = f'_+(s) = f'_-(s)$, và cả hai giới hạn một phía tại $t$ đều là $f'(t)$.
:::

::: solution exr:cvsd-unbounded
1. Điều kiện là $u y \le 0$ với $u \in [0, 1]$, nên $\partial \iota_{[0, 1]}(0) = (-\infty, 0]$. Điều này không mâu thuẫn với @thm:cvsd-max-formula, vì $\iota_{[0, 1]}$ không liên tục tại $0$.
2. Với $\lVert h \rVert < 1$, $\langle r h, y \rangle \le f(x + r h) - f(x) \le M - f(x)$. Supremum theo $h$ cho $r \lVert y \rVert \le M - f(x)$.
:::

::: solution exr:cvsd-small-derivative
Hàm $f$ liên tục, do đó nửa liên tục dưới. Chọn $x_0$ với $f(x_0) \le \inf f + \varepsilon$, và áp dụng @thm:cvsd-ekeland với $\lambda = 1$. Định lý cho $z$ với $f(z) \le f(x_0)$ và $f(z + t h) \ge f(z) - \varepsilon t \lVert h \rVert$ với $t > 0$ và $h \in X$. Chia cho $t$ và cho $t \downarrow 0$: $\langle h, f'(z) \rangle \ge -\varepsilon \lVert h \rVert$. Thay $h$ bằng $-h$, ta được $\lvert \langle h, f'(z) \rangle \rvert \le \varepsilon \lVert h \rVert$, nên $\lVert f'(z) \rVert \le \varepsilon$.
:::

::: solution exr:cvsd-max-norm-frechet
Tại $u = 0$, dưới vi phân là hình cầu đơn vị của $X^*$, nên không có đạo hàm. Cho $u \ne 0$, và cho $M$ là tập các $t$ với $\lvert u(t) \rvert = \lVert u \rVert$. Nếu $M$ có hai điểm $t \ne t'$, thì $s(t) \delta_t \ne s(t') \delta_{t'}$ đều thuộc $\partial \lVert \cdot \rVert (u)$ theo @sec:cvsd-max-formula, và chuẩn không khả vi Gâteaux tại $u$. Cho $M = \{ t_0 \}$. Chọn các $t_n \to t_0$ đôi một khác nhau với $t_n \ne t_0$, và cho $y_n = s(t_0) \delta_{t_n}$. Khi đó $\lVert y_n \rVert = 1$, và $\langle u, y_n \rangle = s(t_0) u(t_n) \to \lVert u \rVert$. Với $s \ne t$, một hàm liên tục $v$ với $\lvert v \rvert \le 1$, $v(s) = 1$ và $v(t) = -1$ cho thấy $\lVert \delta_s - \delta_t \rVert = 2$. Vậy $\lVert y_n - y_m \rVert = 2$ với $n \ne m$, dãy không hội tụ, và @thm:cvsd-smulian cho thấy chuẩn không khả vi Fréchet tại $u$.
:::

::: solution exr:cvsd-ell-one-uncountable
Tại $x = 0$, dưới vi phân là hình cầu đơn vị của không gian đối ngẫu, nên không có đạo hàm. Cho $x \ne 0$. Tập $S = \{ j : x_j \ne 0 \}$ là hợp của các tập hữu hạn $\{ j : \lvert x_j \rvert > 1/k \}$, nên nó đếm được, và có một $i \in I$ không thuộc $S$. Với $\sigma = \pm 1$, cho $y^\sigma_j = \operatorname{sign} x_j$ với $j \in S$, $y^\sigma_i = \sigma$, và $y^\sigma_j = 0$ trong các trường hợp khác. Phiếm hàm $x' \mapsto \sum_j x'_j y^\sigma_j$ có chuẩn không vượt quá $1$, và giá trị của nó tại $x$ là $\lVert x \rVert_1$. Theo @ex:cvsd-norm, cả hai phiếm hàm thuộc $\partial \lVert \cdot \rVert (x)$, và chúng khác nhau tại $e_i$. Theo @cor:cvsd-gateaux, chuẩn không khả vi Gâteaux tại $x$.
:::

::: solution exr:cvsd-ekeland-complete
Cho $(x_n)$ là một dãy Cauchy không có giới hạn. Với mỗi $x$, các số $d(x, x_n)$ lập thành một dãy Cauchy, nên $f(x) = 2 \lim_n d(x, x_n)$ tồn tại. Hàm $f$ là $2$-Lipschitz, nên nó liên tục. Nó dương, vì $f(x) = 0$ sẽ cho $x_n \to x$. Ngoài ra $f(x_m) \le 2 \sup_{n \ge m} d(x_m, x_n) \to 0$, nên $\inf f = 0$. Chọn $m$ với $f(x_m) \le 1$, và áp dụng nguyên lý với $x_0 = x_m$ và $\varepsilon = \lambda = 1$. Nguyên lý cho $z$ với $f(w) > f(z) - d(w, z)$ với mọi $w \ne z$. Chỉ có hữu hạn $x_m$ bằng $z$, vì $f(x_m) \to 0 < f(z)$. Lấy $w = x_m$ và cho $m \to \infty$: khi đó $0 \ge f(z) - \frac12 f(z)$, điều này mâu thuẫn với $f(z) > 0$.
:::

::: solution exr:cvsd-dual-frechet-reflexive
Lời giải này là của chúng tôi. Cho $y \in X^*$ với $\lVert y \rVert = 1$. Chọn $x_n \in X$ với $\lVert x_n \rVert = 1$ và $\langle x_n, y \rangle \to 1$. Trong $X^{**}$, các điểm $x_n$ có chuẩn $1$, theo @prop:hahn-bidual-isometry. Áp dụng @thm:cvsd-smulian trong không gian định chuẩn $X^*$ tại điểm $y$: dãy $(x_n)$ hội tụ theo chuẩn của $X^{**}$. Ảnh của $X$ trong $X^{**}$ đầy đủ, do đó đóng, nên giới hạn là một $x \in X$ với $\lVert x \rVert = 1$ và $\langle x, y \rangle = 1$. Vậy $y$ đạt chuẩn của nó. Bằng phép co giãn, mỗi $y \in X^*$ đạt chuẩn của nó trên $\overline{B}_X$, và @thm:csep-james cho thấy $X$ phản xạ.
:::

::: solution exr:cvsd-lean
Ta viết mỗi bất đẳng thức của dưới gradient tại điểm kia và cộng chúng lại.

```lean
import Mathlib

example {E : Type*} [NormedAddCommGroup E] [NormedSpace ℝ E] (f : E → ℝ) (x₁ x₂ : E)
    (g₁ g₂ : E →L[ℝ] ℝ) (h₁ : ∀ y, f x₁ + g₁ (y - x₁) ≤ f y)
    (h₂ : ∀ y, f x₂ + g₂ (y - x₂) ≤ f y) :
    0 ≤ (g₁ - g₂) (x₁ - x₂) := by
  have a := h₁ x₂
  have b := h₂ x₁
  simp only [sub_apply, map_sub] at *
  linarith
```

Các bất đẳng thức $f(x_1) + g_1(x_2 - x_1) \le f(x_2)$ và $f(x_2) + g_2(x_1 - x_2) \le f(x_1)$ cộng lại cho $g_1(x_2 - x_1) + g_2(x_1 - x_2) \le 0$, và đây là điều cần chứng minh.
:::
