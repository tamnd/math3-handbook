---
title: "Lời giải"
source: content/C17-convex-analysis/08-conic-programs/solutions.md
source_hash: "34c754a8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cprg-opening
(a) $a_3 - x^* = \frac{1}{193} \big( -162 + 16 \sqrt3 , \, 195 + 138 \sqrt3 \big) = \frac{81 - 8 \sqrt3}{193} \big( -2 , \, 3 + 2 \sqrt3 \big)$. Nhân ra để kiểm tra: $(81 - 8 \sqrt3)(3 + 2 \sqrt3) = 195 + 138 \sqrt3$. Vì $81 - 8 \sqrt3 > 0$ và $(-2, 3 + 2 \sqrt3) = s v_3$, đây là một bội dương của $v_3$. (b) Vế phải bằng $\sum_i \langle v_i, a_i \rangle - \langle w, x \rangle$. Dọc theo $x = \tau w$, nó bằng $\sum_i \langle v_i, a_i \rangle - \tau \lVert w \rVert^2 \to -\infty$ khi $\tau \to \infty$. (c) $v_1 = (a_1 - a_2)/\lVert a_1 - a_2 \rVert$ và $v_2 = -v_1$. Khi đó $\langle v_1, a_1 \rangle + \langle v_2, a_2 \rangle = \langle v_1, a_1 - a_2 \rangle = \lVert a_1 - a_2 \rVert$, bằng giá trị tại $x = a_1$.
:::

::: answer chk:cprg-cones
(a) $2 e^{-1/2} \approx 1.213 > 1$, nên $(-1, 2, 1) \notin K_{\exp}$. Trong @eq:cprg-exp-dual, $u = -1 < 0$ và $-u e^{v/u} = e^{-2} \le e$, nên $(-1, 2, 1) \in K_{\exp}^*$. (b) $q = (4, 1, -4)$. Theo @eq:cprg-pow-dual với $\alpha = \frac12$, bất đẳng thức $\lvert w \rvert \le 2 \sqrt{u v} = 4$ đúng, nên $q \in K_{1/2}^*$, và $\langle p, q \rangle = 4 + 4 - 8 = 0$. (c) Với $H = \{ x : \langle a, x \rangle \ge 0 \}$, $a \ne 0$, $H^*$ là tia $\{ \tau a : \tau \ge 0 \}$. Một $y \in H^*$ phải $\ge 0$ trên đường thẳng $a^\perp \subseteq H$, nên $y = \tau a$, và $\tau \ge 0$ suy ra từ $x = a$. Một tia trong $\mathbb{R}^2$ không có điểm trong.
:::

::: answer chk:cprg-representable
(a) Tập này là $\{ (x, t) : t \le s \text{ và } (2 s, x - 1, x + 1) \in \mathbb{L}^3 \text{ với một } s \}$. Điều kiện nón nghĩa là $s^2 \le x$, nên $x \ge 0$ và $s \le \sqrt x$; ngược lại, lấy $s = \sqrt x$. (b) $S = [-1, 1]$, với $K = \mathbb{L}^2$, $A = (1, 0)^{\mathsf T}$, không có $B$, và $c = (0, 1)$; điểm $\bar x = 0$ cho $c \in \operatorname{int} K$. Một $\lambda \in K^* = \mathbb{L}^2$ có $\lvert \lambda_1 \rvert \le \lambda_2$, và @eq:cprg-polar đòi hỏi $\lambda_1 = -y$ và $\lambda_2 \le 1$. Vậy $S^\circ = [-1, 1] = S$. (c) $s = \lambda_1(X)$ và $Z = 0$: khi đó $Z - X + s I = \lambda_1(X) I - X \succeq 0$, và $k s + \operatorname{tr} Z = \lambda_1(X) = s_1(X)$.
:::

::: answer chk:cprg-polyhedral
(a) $\xi_0 = \eta_0 = 1$. Với $\varphi_1 = \pi/4$ ta được $\xi_1 = \sqrt2$ và $\eta_1 = \lvert -\frac{1}{\sqrt2} + \frac{1}{\sqrt2} \rvert = 0 \le \tan \varphi_1 \, \xi_1$. Vậy $p_1 = (\sqrt2, 0)$, và $t$ nhỏ nhất là $\sqrt2$. Thật vậy, $(1, 1)$ nằm trên cạnh của $\sqrt2 \, \Pi_4$ ứng với góc $\pi/4$, vì $\cos \frac{\pi}{4} + \sin \frac{\pi}{4} = \sqrt2$. (b) $N = 2^6 = 64$ cạnh, $2 k + 6 = 16$ bất đẳng thức và $k + 2 = 7$ biến. (c) $L = \lceil \log_2 5 \rceil = 3$ tầng, với $c = (2, 1, 1)$ cặp, nên có $4 = n - 1$ đa giác.
:::

::: answer chk:cprg-spectrahedra
(a) Có. Với $u = (\frac14, \frac14)$, hai ma trận đầu có định thức $\frac14 - \frac14 = 0$ và vết $> 0$. Ma trận thứ ba có định thức $1 - \frac1{16} - \frac1{16} > 0$ và đường chéo dương. (b) $\{ (0, 1) \}$, vì $x_2 \le 1$ trên hình tròn, và dấu bằng chỉ xảy ra tại điểm đó. (c) $A(x) = \operatorname{diag}(1 - x_1, 1 + x_1, 1 - x_2, 1 + x_2)$.
:::

::: answer chk:cprg-s-lemma
(a) $f - g = 2 x_2^2 - 2 x_1 + 2$, và hàm này bằng $-2 < 0$ tại $(2, 0)$. (b) Theo @prop:cprg-robust-lp với $\bar a = (1, 0)$ và $P = I$: $x_1 + \lVert x \rVert \le 2$, tức là $(x, 2 - x_1) \in \mathbb{L}^3$. (c) $W = \{ (\lVert x \rVert^2, 0) \}$, tức là tia $\{ (\tau, 0) : \tau \ge 0 \}$.
:::

::: answer chk:cprg-rank
(a) Có $m = 3$ phương trình, nên $r (r + 1)/2 \le 3$ cho $r \le 2$. Ma trận $E_{11}$ nằm trong tập này và có hạng 1. (b) Đường chéo bằng $\frac12 + \frac12 = 1$, và $X$ là tổng của hai ma trận nửa xác định. Vậy $X$ nằm trong elliptope, với $a = b = c = \frac12$. Các trị riêng của nó là $2$ trên $\mathbf 1$ và $\frac12$ hai lần trên $\mathbf 1^\perp$, nên nó có hạng 3. (c) Một tam giác là một chu trình lẻ, nên nhiều nhất 2 cạnh bị cắt, và $x = (1, 1, -1)$ cắt 2 cạnh. Ở đây $L = 3 I - \mathbf 1 \mathbf 1^{\mathsf T}$ có các trị riêng $0, 3, 3$, nên $\lambda_1(L) = 3$, $y = \frac34 \mathbf 1$ và $d = \frac94$.
:::

::: answer chk:cprg-symmetric
(a) $u = (0, 5)$ và $s = 3$, nên các trị riêng là $3 \pm 5$, tức là $8$ và $-2$. Các phần tử lũy đẳng là $c_\pm = (0, \pm \frac12, \frac12)$, và $8 c_+ - 2 c_- = (0, 5, 3)$. Vì $-2 < 0$, ta có $x \notin \mathbb{L}^3$, và điều này cũng thấy trực tiếp từ $5 > 3$. (b) $X = 1 \cdot c_1 + 3 \cdot c_2$ với $c_1 = \frac12 \begin{pmatrix} 1 & -1 \\ -1 & 1 \end{pmatrix}$ và $c_2 = \frac12 \begin{pmatrix} 1 & 1 \\ 1 & 1 \end{pmatrix}$. Cả hai đều lũy đẳng, $c_1 c_2 = 0$ và $c_1 + c_2 = I$. (c) Nón này là $M \mathbb{R}^3_+$, trong đó $M$ có các cột $a_1, a_2, a_3$ và khả nghịch. Nếu $g \in \operatorname{Aut}(\mathbb{R}^3_+)$, thì $M g M^{-1}$ thuộc nhóm tự đẳng cấu của $M \mathbb{R}^3_+$. Các ánh xạ đường chéo làm cho $\mathbb{R}^3_+$ thuần nhất, nên nón trên tam giác cũng thuần nhất. Hình vuông có bốn đỉnh, thừa một đỉnh cho cách lập luận này.
:::

## Bài tập

::: solution exr:cprg-abs-square
Trong $\mathbb{L}^2$, thành phần đầu nằm trong $\mathbb{R}^1$, nên $(x, t) \in \mathbb{L}^2$ nghĩa là $\lvert x \rvert \le t$. Ngoài ra, $t - x \ge 0$ và $t + x \ge 0$ nghĩa là $-t \le x \le t$. Với khẳng định cuối, $\lVert (2 x, t - 1) \rVert^2 = 4 x^2 + (t - 1)^2$, và số này không vượt quá $(t + 1)^2$ khi và chỉ khi $x^2 \le t$. Nếu $(2 x, t - 1, t + 1) \in \mathbb{L}^3$, thì bình phương hai vế cho $x^2 \le t$. Ngược lại, $x^2 \le t$ cho $t + 1 > 0$, nên bất đẳng thức giữa các bình phương cho điều kiện nón.
:::

::: solution exr:cprg-dual-product
Nếu $y_1 \in K_1^*$ và $y_2 \in K_2^*$, thì $\langle x_1, y_1 \rangle + \langle x_2, y_2 \rangle \ge 0$ với mọi $(x_1, x_2) \in K_1 \times K_2$. Ngược lại, cho $(y_1, y_2) \in (K_1 \times K_2)^*$. Một nón đóng khác rỗng chứa $0$, giới hạn của $\tau x$ khi $\tau \to 0$. Vậy $(x_1, 0) \in K_1 \times K_2$ với $x_1 \in K_1$, và điều này cho $\langle x_1, y_1 \rangle \ge 0$ và $y_1 \in K_1^*$. Tương tự, $y_2 \in K_2^*$.
:::

::: solution exr:cprg-pencil
$A(x) = I + x T$, trong đó $T$ có các vectơ riêng $(1, 0, -1)$, $(1, \sqrt2, 1)$ và $(1, -\sqrt2, 1)$, với các trị riêng $0$, $\sqrt2$ và $-\sqrt2$. Vậy $A(x)$ có các trị riêng $1$ và $1 \pm \sqrt2 \, x$. Tại $x = 0$ nó bằng $I \succeq 0$. Tại $x = \frac12$ các trị riêng là $1$ và $1 \pm 0.707$, đều dương. Tại $x = 1$, vectơ $v = (1, -\sqrt2, 1)$ cho $v^{\mathsf T} A(1) v = 4 (1 - \sqrt2) < 0$. Tổng quát, $A(x) \succeq 0$ khi và chỉ khi $\lvert x \rvert \le 1/\sqrt2$.
:::

::: solution exr:cprg-four-towns
Bài toán đối ngẫu là cực đại hóa $\sum_{i=1}^4 \langle v_i, a_i \rangle$ với ràng buộc $\lVert v_i \rVert \le 1$ và $v_1 + v_2 + v_3 + v_4 = 0$. Cận dưới của @sec:cprg-opening đúng với bốn thị trấn, với cùng chứng minh. Lấy $x^* = (2, \frac32)$, giao điểm của hai đường chéo, cách mỗi thị trấn một khoảng $\frac52$. Tổng các khoảng cách của nó bằng $10$. Đặt $v_i = (a_i - x^*)/\frac52$: $v_1 = (-0.8, -0.6)$, $v_2 = (0.8, -0.6)$, $v_3 = (-0.8, 0.6)$ và $v_4 = (0.8, 0.6)$. Đây là các vectơ đơn vị có tổng bằng $0$. Giá trị đối ngẫu là $0 + 3.2 + 1.8 + 5 = 10$. Vậy tổng nhỏ nhất bằng $10$, đạt tại $x^*$.
:::

::: solution exr:cprg-rank-one
$X = \begin{pmatrix} 1 & \frac12 \\ \frac12 & 1 \end{pmatrix}$ nằm trong $F$ và có các trị riêng $\frac32$ và $\frac12$, nên có hạng 2. Một ma trận hạng 1 trong $\mathbb{S}^2_+$ có dạng $v v^{\mathsf T}$ với $v = (a, b) \ne 0$. Các điều kiện là $a^2 + b^2 = 2$ và $2 a b = 1$. Vậy $(a + b)^2 = 3$ và $(a - b)^2 = 1$. Sai khác dấu của $v$, ta có $v = (\frac{\sqrt3 + 1}{2}, \frac{\sqrt3 - 1}{2})$ hoặc $v = (\frac{\sqrt3 - 1}{2}, \frac{\sqrt3 + 1}{2})$. Hai ma trận đó là $\begin{pmatrix} 1 + \frac{\sqrt3}{2} & \frac12 \\ \frac12 & 1 - \frac{\sqrt3}{2} \end{pmatrix}$ và ma trận có đường chéo đổi chỗ. Chúng xác nhận phần 1 của @thm:cprg-barvinok-pataki với $m = 2$, phần này bảo đảm $r \le 1$.
:::

::: solution exr:cprg-hyperbolic
$\lVert (2 z, x - y) \rVert^2 = 4 \lVert z \rVert^2 + (x - y)^2$, và $(x + y)^2 - (x - y)^2 = 4 x y$. Vậy điều kiện nón nói rằng $x + y \ge 0$ và $\lVert z \rVert^2 \le x y$. Nếu $x, y \ge 0$ và $x y \ge \lVert z \rVert^2$, thì cả hai đều đúng. Ngược lại, $x y \ge 0$ và $x + y \ge 0$ buộc $x, y \ge 0$: nếu $x < 0$, thì $y \le 0$ và $x + y < 0$.
:::

::: solution exr:cprg-three-halves
Theo @exr:cprg-hyperbolic, $(2 x, t - s, t + s) \in \mathbb{L}^3$ nghĩa là $t \ge 0$, $s \ge 0$ và $x^2 \le t s$. Ngoài ra, $(2 s, x - 1, x + 1) \in \mathbb{L}^3$ nghĩa là $x \ge 0$ và $s^2 \le x$. Nếu $x \ge 0$ và $x^{3/2} \le t$, lấy $s = \sqrt x$: khi đó $s^2 = x$ và $t s \ge x^{3/2} \sqrt x = x^2$. Ngược lại, từ $0 \le s \le \sqrt x$ ta được $x^2 \le t s \le t \sqrt x$. Với $x > 0$, chia cho $\sqrt x$ để được $x^{3/2} \le t$; với $x = 0$, dùng $t \ge 0$.
:::

::: solution exr:cprg-two-largest
Với $s$ cố định, một $Z$ chấp nhận được có $Z_{ii} \ge 0$ và $Z_{ii} \ge X_{ii} - s$. Vậy $\operatorname{tr} Z \ge \sum_i (X_{ii} - s)_+$, với dấu bằng khi $Z = \operatorname{diag}((X_{ii} - s)_+)$. Cực tiểu hóa $g(s) = 2 s + (3 - s)_+ + (1 - s)_+ + (-s)_+ + (-2 - s)_+$. Hệ số góc của nó bằng $2$ trừ số các $X_{ii} > s$: âm với $s < 0$, bằng không trên $(0, 1)$, dương với $s > 1$. Vậy các $s$ tối ưu là các $s$ trong $[0, 1]$, với $Z = \operatorname{diag}(3 - s, 1 - s, 0, 0)$ và giá trị $4 = s_2(X)$.

Lấy $U = \operatorname{diag}(1, 1, 0, 0)$, khi đó $\langle U, X \rangle = 4$. Với $(s, Z)$ chấp nhận được, vết của tích hai ma trận nửa xác định là $\ge 0$ (viết nó thành $\operatorname{tr}(A^{1/2} B A^{1/2})$ theo @thm:spec-square-root). Vậy
$$ 2 s + \operatorname{tr} Z \ge s \operatorname{tr} U + \operatorname{tr}(U Z) \ge s \operatorname{tr} U + \operatorname{tr}(U (X - s I)) = \langle U, X \rangle = 4 , $$
ở đây ta dùng $\operatorname{tr}((I - U) Z) \ge 0$ và $\operatorname{tr}(U (Z - X + s I)) \ge 0$. Không cặp nào làm tốt hơn $4$.
:::

::: solution exr:cprg-entropy
Với $x > 0$, $(-t, x, y) \in K_{\exp}$ nghĩa là $x e^{-t/x} \le y$, tức là $-t/x \le \log (y/x)$, tức là $t \ge x \log (x/y)$. Với $x = 0$, các điểm mà phép lấy bao đóng thêm vào trong @sec:cprg-cones cho $(-t, 0, y) \in K_{\exp}$ khi và chỉ khi $-t \le 0$, và $0 \log 0 = 0$. Quy hoạch là cực tiểu hóa $t_1 + \dots + t_n$ theo $(p, t)$ với $(-t_i, p_i, q_i) \in K_{\exp}$ và $\sum_i p_i = 1$; điều kiện thuộc nón đã cho $p_i \ge 0$. Điểm $p = q$ cho giá trị $0$. Về cận, $\log s \le s - 1$ cho
$$ \sum_{p_i > 0} p_i \log \frac{q_i}{p_i} \le \sum_{p_i > 0} (q_i - p_i) \le 1 - 1 = 0 . $$
Vậy $\sum_i p_i \log(p_i/q_i) \ge 0$, và giá trị bằng $0$.
:::

::: solution exr:cprg-enclosing-ball
Cực tiểu hóa $r$ theo $(x, r)$ với ràng buộc $(a_i - x, r) \in \mathbb{L}^{n+1}$ với $i = 1, \dots, m$. Với $(x, r)$ chấp nhận được và $(y_i, s_i)$ như đã cho, $\sum_i y_i = 0$ và bất đẳng thức Cauchy-Schwarz cho
$$ \sum_i \langle a_i, y_i \rangle = \sum_i \langle a_i - x, y_i \rangle \le \sum_i \lVert a_i - x \rVert \lVert y_i \rVert \le \sum_i r s_i = r . $$
Với các thị trấn $(0, 0)$, $(4, 0)$, $(0, 3)$, góc tại $(0, 0)$ là góc vuông, nên cả ba điểm nằm trên đường tròn có đường kính từ $(4, 0)$ đến $(0, 3)$. Lấy $x = (2, \frac32)$ và $r = \frac52$. Về phía đối ngẫu, lấy $s_1 = 0$, $y_1 = 0$, $s_2 = s_3 = \frac12$, $y_2 = (0.4, -0.3)$ và $y_3 = (-0.4, 0.3)$. Khi đó $\lVert y_i \rVert = s_i$ và $\sum_i y_i = 0$, và giá trị đối ngẫu là $1.6 + 0.9 = 2.5 = r$. Vậy cả hai đều tối ưu, và không có hình tròn nào nhỏ hơn chứa các thị trấn.
:::

::: solution exr:cprg-robust-ls
Cho $f(u) = \tau - \lVert r - P u \rVert^2$ và $g(u) = 1 - \lVert u \rVert^2$, khi đó $g(0) > 0$. Theo @thm:cprg-s-lemma, $g \ge 0 \Rightarrow f \ge 0$ đúng khi và chỉ khi $f - \lambda g \ge 0$ trên $\mathbb{R}^k$ với một $\lambda \ge 0$ nào đó. Ở đây $f - \lambda g = u^{\mathsf T} (\lambda I - P^{\mathsf T} P) u + 2 (P^{\mathsf T} r)^{\mathsf T} u + \tau - \lambda - \lVert r \rVert^2$. Theo @eq:cprg-homogenize, hàm này $\ge 0$ khi và chỉ khi
$$ \begin{pmatrix} \lambda I - P^{\mathsf T} P & P^{\mathsf T} r \\ r^{\mathsf T} P & \tau - \lambda - \lVert r \rVert^2 \end{pmatrix} = D - G^{\mathsf T} G \succeq 0 , $$
với $D = \operatorname{diag}(\lambda I_k, \tau - \lambda)$ và $G = (P, \, -r)$. Theo @eq:cprg-schur với khối $I_m$ ở vị trí của $C$, điều này đúng khi và chỉ khi $\begin{pmatrix} D & G^{\mathsf T} \\ G & I_m \end{pmatrix} \succeq 0$. Chuyển hàng khối và cột khối cuối lên đầu là một phép biến đổi tương đẳng bởi một hoán vị, và ta được ma trận của bài tập. Các phần tử của nó là afin theo $(x, \lambda, \tau)$, vì $r = A x - b$.

Với $m = n = k = 1$, trường hợp xấu nhất là $\max_{\lvert u \rvert \le 1} (x - \rho u)^2 = (\lvert x \rvert + \rho)^2$. Theo bước Schur trên phần tử $1$, điều kiện trở thành $\begin{pmatrix} \lambda - \rho^2 & \rho x \\ \rho x & \tau - \lambda - x^2 \end{pmatrix} \succeq 0$. Với $x \ne 0$, điều kiện này cần $\mu = \lambda - \rho^2 > 0$ và $\tau \ge \rho^2 + x^2 + \mu + \rho^2 x^2/\mu$. Giá trị $\tau$ nhỏ nhất như vậy đạt tại $\mu = \rho \lvert x \rvert$, cụ thể là $\rho^2 + x^2 + 2 \rho \lvert x \rvert = (\lvert x \rvert + \rho)^2$. Với $x = 0$, lấy $\lambda = \rho^2$ và $\tau = \rho^2$.
:::

::: solution exr:cprg-polygon-error
Hàm `FoldError` của chương trình cho $\delta(k)$, và `MeasuredError` tìm bán kính lớn nhất theo nhiều hướng bằng phương pháp chia đôi. Hai kết quả trùng nhau đến độ chính xác của phép chia đôi.

| $k$ | cạnh $N$ | biến | bất đẳng thức | $\delta(k)$ | $N^2 \delta(k)$ |
|---|---|---|---|---|---|
| 2 | 8 | 4 | 10 | $8.239 \cdot 10^{-2}$ | 5.273 |
| 3 | 16 | 5 | 12 | $1.959 \cdot 10^{-2}$ | 5.015 |
| 4 | 32 | 6 | 14 | $4.839 \cdot 10^{-3}$ | 4.955 |
| 5 | 64 | 7 | 16 | $1.206 \cdot 10^{-3}$ | 4.940 |
| 6 | 128 | 8 | 18 | $3.013 \cdot 10^{-4}$ | 4.936 |
| 7 | 256 | 9 | 20 | $7.530 \cdot 10^{-5}$ | 4.935 |
| 8 | 512 | 10 | 22 | $1.883 \cdot 10^{-5}$ | 4.935 |

Mỗi phép gấp tốn một biến và hai bất đẳng thức, và chia sai số cho khoảng 4. Vì $1/\cos \theta - 1 = \theta^2/2 + O(\theta^4)$ với $\theta = \pi/N$, ta có $4^{k+1} \delta(k) = N^2 \delta(k) \to \pi^2/2 \approx 4.9348$. Với $k = 8$, @eq:cprg-polygon-bound đòi hỏi ít nhất $\pi/\sqrt{3 \delta(8)} \approx 418$ cạnh trong mặt phẳng, trong khi các phép gấp dùng 22 bất đẳng thức.
:::

::: solution exr:cprg-not-exposed
Cả hai hình tròn đều nằm trong $\{ y \le 1 \}$, và chúng chỉ gặp đường thẳng $y = 1$ tại $(-1, 1)$ và $(1, 1)$. Vậy $S \subseteq \{ y \le 1 \}$, và $S \cap \{ y = 1 \}$ là đoạn thẳng từ $(-1, 1)$ đến $(1, 1)$: một tổ hợp lồi có $y = 1$ chỉ dùng các điểm có $y = 1$.

Là một mặt: cho $(1, 1)$ nằm trên đoạn mở giữa $p, q \in S$. Khi đó $p_2, q_2 \le 1$ với trung bình bằng $1$, nên $p$ và $q$ nằm trên đoạn thẳng ở trên. Vì $(1, 1)$ là đầu mút của đoạn này, $p = q = (1, 1)$.

Không phải mặt lộ: cho $\langle a, z \rangle \le \beta$ trên $S$ với dấu bằng tại $(1, 1)$. Các điểm $(1 - \tau, 1)$, $0 < \tau \le 2$, cho $a_1 \ge 0$. Các điểm $(1 + \sin \theta, \cos \theta)$ của hình tròn bên phải cho $a_1 \sin \theta + a_2 (\cos \theta - 1) \le 0$. Chia cho $\sin \theta > 0$ và cho $\theta \to 0$: $a_1 \le 0$. Vậy $a_1 = 0$, và $S \cap \{ a_2 y = a_2 \}$ là cả đoạn thẳng nếu $a_2 > 0$, và là $S$ nếu $a_2 = 0$. Không tập nào trong hai tập này là $\{ (1, 1) \}$. Trường hợp $a_2 < 0$ không thể xảy ra, vì $S$ có các điểm với $y < 1$. Theo @prop:cprg-faces-exposed, $S$ không phải là phổ diện.
:::

::: solution exr:cprg-nuclear
Với $X = 0$, lấy $W_1 = W_2 = 0$. Trong trường hợp còn lại, cho $X = U \Sigma V^{\mathsf T}$ theo @thm:svd, chỉ giữ lại $q$ giá trị kỳ dị dương: $U$ và $V$ có các cột trực chuẩn và $\Sigma$ là ma trận đường chéo dương. Gọi ma trận khối là $M$.

Nếu $\lVert X \rVert_* \le 1$, lấy $W_1 = U \Sigma U^{\mathsf T}$ và $W_2 = V \Sigma V^{\mathsf T}$. Khi đó $M = \binom{U}{V} \Sigma \binom{U}{V}^{\mathsf T} \succeq 0$ và $\operatorname{tr} W_1 + \operatorname{tr} W_2 = 2 \operatorname{tr} \Sigma \le 2$.

Ngược lại, cho $M \succeq 0$ với $\operatorname{tr} W_1 + \operatorname{tr} W_2 \le 2$. Với $N = \binom{U}{-V}$, bất đẳng thức $\operatorname{tr}(N^{\mathsf T} M N) \ge 0$ trở thành
$$ \operatorname{tr}(U^{\mathsf T} W_1 U) + \operatorname{tr}(V^{\mathsf T} W_2 V) - 2 \operatorname{tr}(U^{\mathsf T} X V) \ge 0 . $$
Ở đây $\operatorname{tr}(U^{\mathsf T} X V) = \operatorname{tr} \Sigma = \lVert X \rVert_*$. Các khối $W_1$, $W_2$ là $\succeq 0$, và $I - U U^{\mathsf T} \succeq 0$, nên $\operatorname{tr}(U^{\mathsf T} W_1 U) = \operatorname{tr} W_1 - \operatorname{tr}(W_1 (I - U U^{\mathsf T})) \le \operatorname{tr} W_1$, như trong @exr:cprg-two-largest. Tương tự với $W_2$. Vậy $2 \lVert X \rVert_* \le \operatorname{tr} W_1 + \operatorname{tr} W_2 \le 2$.
:::

::: hint exr:cprg-tower
Mỗi $G_k$ tăng theo $\lvert a \rvert$ và $\lvert b \rvert$, và @eq:cprg-fold-error đúng với mỗi cặp. Cộng các bình phương trên một tầng.
:::

::: solution exr:cprg-tower
Đặt $m_0 = n$. Tầng $\ell$ có $c_\ell = \lfloor m_{\ell-1}/2 \rfloor$ cặp và để lại $m_\ell = \lceil m_{\ell-1}/2 \rceil = \lceil n/2^\ell \rceil$ thành phần, nên sau $L$ tầng còn lại một thành phần $y_L$. Cho $P$ là nón gồm mọi $(x, t, u)$ thỏa mãn các bản sao và $y_L = t$, trong đó $u$ gom các biến mới.

(a) Theo @lem:cprg-folds, một bản sao cho $(a, b, y)$ có nghiệm khi và chỉ khi $G_{k_\ell}(a, b) \le y$. Mỗi $G_k$ tăng theo $\lvert a \rvert$ và $\lvert b \rvert$, và tầng tiếp theo chỉ dùng các giá trị tuyệt đối. Vậy có nghiệm khi và chỉ khi cách chọn dấu bằng $y = G_{k_\ell}(a, b)$ ở mọi tầng kết thúc với $V(x) \le y_L$.

(b) Cho $y^{(\ell)}$ là danh sách các thành phần sau tầng $\ell$, với $y^{(0)} = x$ và $\lVert y^{(L)} \rVert = V(x)$. Áp dụng @eq:cprg-fold-error cho mỗi cặp, và cộng các bình phương:
$$ \lVert y^{(\ell)} \rVert \le \lVert y^{(\ell-1)} \rVert \le (1 + \delta(k_\ell)) \lVert y^{(\ell)} \rVert . $$
Nhân các bất đẳng thức này theo các tầng.

(c) Theo @eq:cprg-fold-error, $\delta(k_\ell) \le \varepsilon/2^{\ell+1}$ đúng khi $2 (k_\ell + 1) \ge 2 \log_2 \pi + \ell + 1 + \beta$. Vậy lấy
$$ k_\ell = \Big\lceil \log_2 \pi + \frac{\ell + 1}{2} + \frac{\beta}{2} \Big\rceil - 1 \ \ge 2 . $$
Khi đó $\prod_\ell (1 + \delta(k_\ell)) \le \exp(\sum_\ell \varepsilon/2^{\ell+1}) \le e^{\varepsilon/2} \le 1 + \varepsilon$. Bước cuối dùng $e^s \le 1 + 2 (e^{1/2} - 1) s \le 1 + 2 s$ với $0 \le s \le \frac12$, do tính lồi. Vậy $V(x) \le \lVert x \rVert \le (1 + \varepsilon) V(x)$. Nếu $\lVert x \rVert \le t$, thì $V(x) \le t$, và $(x, t) \in S$. Nếu $(x, t) \in S$, thì $V(x) \le t$, nên $\lVert x \rVert \le (1 + \varepsilon) t$.

(d) Mỗi bản sao bớt đi một thành phần, nên có $n - 1$ bản sao, và có $n - 2$ biến $y$ ngoài biến cuối cùng. Một bản sao với $k$ phép gấp có $k + 2$ biến và $2 k + 6$ bất đẳng thức. Từ $\lceil s \rceil - 1 < s$ và $\log_2 \pi < 1.66$ ta được $k_\ell + 2 < 4.16 + \ell/2 + \beta/2$. Tiếp theo, $c_\ell \le m_{\ell-1}/2 < n/2^\ell + \frac12$, nên
$$ \sum_{\ell=1}^L \ell c_\ell < n \sum_{\ell \ge 1} \frac{\ell}{2^\ell} + \frac{L (L + 1)}{4} \le 2 n + 2^{L-1} < 3 n , $$
vì $L (L + 1) \le 2^{L+1}$ với $L \ge 1$ và $2^{L-1} < n$. Vì $\sum_\ell c_\ell = n - 1$,
$$ p = \sum_\ell c_\ell (k_\ell + 2) + n - 2 < n \Big( 4.16 + \frac{\beta}{2} \Big) + \frac{3 n}{2} + n < n \Big( 7 + \frac{\beta}{2} \Big) , $$
và tương tự $\sum_\ell c_\ell (2 k_\ell + 6) < 2 n (5.16 + \beta/2) + 3 n < n (14 + \beta)$.

Với $n = 1000$ và $\varepsilon = 10^{-6}$, cách chọn này cho $k_\ell = 12, 13, 13, 14, 14, 15, 15, 16, 16, 17$, với $15646$ biến và $31294$ bất đẳng thức. Các cận là $16966$ và $33932$.
:::

::: hint exr:cprg-rank-sharp
Với (a), xét các ma trận $X(t)$ trong chứng minh của @thm:cprg-barvinok-pataki với $\lvert t \rvert$ nhỏ, với cả hai dấu của $t$.
:::

::: solution exr:cprg-rank-sharp
(a) Cho $X \in F$ có hạng $r$ với $r (r + 1)/2 > m$. Chứng minh của @thm:cprg-barvinok-pataki cho $V$ có hạng $r$ và $Z \ne 0$ với $X(t) = V (I - t Z) V^{\mathsf T} \in F$ khi $\lvert t \rvert < 1/\lVert Z \rVert$. Vì $V^{\mathsf T} V$ khả nghịch, $V Z V^{\mathsf T} \ne 0$. Vậy $X = \frac12 (X(t) + X(-t))$ với $X(t) \ne X(-t)$, và $X$ không phải là điểm cực biên. (b) Lấy $r (r + 1)/2$ phương trình $X_{ij} = \delta_{ij}$ với $1 \le i \le j \le r$. Ma trận $\operatorname{diag}(I_r, 0)$ nằm trong $F$. Mỗi $X \in F$ có khối đầu là $I_r$, nên hạng của nó ít nhất là $r$. (c) Với $n = r$, các phương trình cố định mọi phần tử, và $F = \{ I_r \}$. Vậy cận $r (r + 1)/2 \le m$ của @thm:cprg-barvinok-pataki không thể làm tốt hơn.
:::

::: hint exr:cprg-three-forms
Viết $q(x) = (\langle Q_1, x x^{\mathsf T} \rangle, \langle Q_2, x x^{\mathsf T} \rangle, \langle Q_3, x x^{\mathsf T} \rangle)$, một ảnh tuyến tính của tập các ma trận $x x^{\mathsf T}$.
:::

::: solution exr:cprg-three-forms
Với $x = \rho (\cos \theta, \sin \theta)$ ta được $q(x) = \rho^2 (\cos 2 \theta, \sin 2 \theta, 1)$. Khi $\rho \ge 0$ và $\theta$ thay đổi, đây chính là các điểm với $w = (u^2 + v^2)^{1/2}$. Các điểm $q(1, 0) = (1, 0, 1)$ và $q(0, 1) = (-1, 0, 1)$ nằm trong ảnh, nhưng trung điểm $(0, 0, 1)$ của chúng thì không.

Tổng quát, $q(x) = \mathcal L(x x^{\mathsf T})$ với ánh xạ tuyến tính $\mathcal L(Y) = (\langle Q_i, Y \rangle)_{i=1}^3$ từ $\mathbb{S}^2$ vào $\mathbb{R}^3$. Nếu các $Q_i$ độc lập tuyến tính, thì $\mathcal L$ đơn ánh, do đó song ánh, vì cả hai không gian đều có số chiều 3. Tập $\{ x x^{\mathsf T} \}$ không lồi: $e_1 e_1^{\mathsf T}$ và $e_2 e_2^{\mathsf T}$ nằm trong nó, còn trung điểm $\frac12 I$ của chúng có hạng 2. Một song ánh tuyến tính giữ nguyên tính chất này, nên $q(\mathbb{R}^2)$ không lồi.
:::

::: hint exr:cprg-lorentz-transitive
$B_\varphi$ giữ nguyên $t^2 - u_1^2$, và $B_{-\varphi}$ là nghịch đảo của nó. Chọn $\tanh \varphi = \lVert u \rVert / s$.
:::

::: solution exr:cprg-lorentz-transitive
Viết $c = \cosh \varphi$ và $\sigma = \sinh \varphi$, khi đó $c^2 - \sigma^2 = 1$. Ta có $(t c - u_1 \sigma)^2 - (u_1 c - t \sigma)^2 = (t^2 - u_1^2)(c^2 - \sigma^2) = t^2 - u_1^2$. Vậy $B_\varphi$ giữ nguyên $t^2 - \lVert u \rVert^2$. Với $(u, t) \in \mathbb{L}^{n+1}$ ta có $t \ge \lvert u_1 \rvert$, nên $t$ mới bằng $t c - u_1 \sigma \ge t (c - \lvert \sigma \rvert) = t e^{-\lvert \varphi \rvert} \ge 0$. Cùng với $t^2 - \lVert u \rVert^2 \ge 0$, điều này cho $B_\varphi (u, t) \in \mathbb{L}^{n+1}$. Nhân trực tiếp cho thấy $B_{-\varphi} B_\varphi = I$, và $B_{-\varphi}$ cũng giữ nguyên nón, nên $B_\varphi \in \operatorname{Aut}(\mathbb{L}^{n+1})$.

Cho $s > \lVert u \rVert$. Một ma trận trực giao $Q$ với $Q u = \lVert u \rVert e_1$ cho ánh xạ $(u, t) \mapsto (Q u, t)$ thuộc $\operatorname{Aut}(\mathbb{L}^{n+1})$, và nó biến $(u, s)$ thành $(\lVert u \rVert e_1, s)$. Chọn $\varphi$ với $\tanh \varphi = \lVert u \rVert / s < 1$. Khi đó $c = s / \sqrt{s^2 - \lVert u \rVert^2}$, và $B_\varphi$ biến $(\lVert u \rVert e_1, s)$ thành $(c (\lVert u \rVert - s \tanh \varphi) e_1, \, c (s - \lVert u \rVert \tanh \varphi)) = (0, \sqrt{s^2 - \lVert u \rVert^2})$. Phép co giãn với hệ số $1/\sqrt{s^2 - \lVert u \rVert^2}$ cho $(0, 1)$. Với hai điểm trong, thực hiện ánh xạ của điểm thứ nhất, rồi nghịch đảo của ánh xạ của điểm thứ hai.
:::

::: hint exr:cprg-polyhedral-symmetric
Mỗi tự đẳng cấu hoán vị các tia cực biên. Các tự đẳng cấu cố định mọi tia cực biên có dạng đường chéo theo các tia cực biên. Đếm số chiều mà tính thuần nhất đòi hỏi.
:::

::: solution exr:cprg-polyhedral-symmetric
Các phần tử sinh. Theo @thm:lpsx-minkowski-weyl, $K = \operatorname{conv} \{ v_1, \dots, v_k \} + \operatorname{cone} \{ d_1, \dots, d_l \}$. Vì $K$ là một nón lồi, tập này bằng $\operatorname{cone} \{ v_i, d_j \}$. Lấy một tập sinh $g_1, \dots, g_p$ với $p$ nhỏ nhất. Giả sử $g_1 = v + w$ với $v = \sum_j \gamma_j g_j$ và $w = \sum_j \epsilon_j g_j$ trong $K$. Nếu $\gamma_1 + \epsilon_1 < 1$, thì $g_1 \in \operatorname{cone} \{ g_2, \dots, g_p \}$, trái với tính nhỏ nhất của $p$. Trong trường hợp còn lại, $(\gamma_1 + \epsilon_1 - 1) g_1 + \sum_{j \ge 2} (\gamma_j + \epsilon_j) g_j = 0$. Trong một nón nhọn, một tổng các phần tử bằng $0$ chỉ khi mỗi phần tử bằng $0$. Vậy $v$ và $w$ nằm trên tia $R_1$ của $g_1$. Do đó các tia $R_j$ của các $g_j$ là tia cực biên, và chúng phân biệt do tính nhỏ nhất của $p$. Mỗi tia cực biên $R$ là một trong số chúng: viết một điểm của $R$ thành $\sum_j \gamma_j g_j$; tính cực biên đặt mỗi số hạng trên $R$.

Các tự đẳng cấu. Mỗi $g \in \operatorname{Aut}(K)$ hoán vị các tia cực biên, nên $g g_i = s_i g_{\sigma(i)}$ với $s_i > 0$ và một hoán vị $\sigma$. Cho $D$ là không gian tuyến tính các ánh xạ tuyến tính $d$ với $d g_i = \tau_i g_i$ với các số thực $\tau_i$ nào đó. Nếu $g$ và $h$ trong $\operatorname{Aut}(K)$ có cùng $\sigma$, thì $h^{-1} g \in D$. Cố định $x \in \operatorname{int} K$ và một $h_\sigma$ cho mỗi $\sigma$ xuất hiện. Khi đó $\operatorname{int} K \subseteq \bigcup_\sigma h_\sigma (D x)$, một hợp hữu hạn các không gian con tuyến tính. Một không gian con thực sự thì đóng và không có điểm trong, và một hợp hữu hạn các tập như vậy cũng không có điểm trong. Vậy có một $h_\sigma(D x)$ bằng $\mathbb{R}^n$, và $\dim D \ge n$.

Đếm. Vì $K$ có điểm trong, các $g_i$ sinh ra $\mathbb{R}^n$; cho $g_1, \dots, g_n$ là một cơ sở. Một $d \in D$ được xác định bởi $\tau_1, \dots, \tau_n$, nên $\dim D = n$, và mọi cách chọn $\tau_1, \dots, \tau_n$ đều xuất hiện. Với $j > n$, viết $g_j = \sum_{i \le n} a_{ji} g_i$. Khi đó $d g_j = \tau_j g_j$ cho $a_{ji} (\tau_i - \tau_j) = 0$ với mọi $i \le n$. Chọn $\tau_1, \dots, \tau_n$ phân biệt: khi đó nhiều nhất một $a_{ji}$ khác không, và $g_j = a_{ji} g_i$. Với $a_{ji} > 0$ hai tia trùng nhau, còn $a_{ji} < 0$ không thể xảy ra trong một nón nhọn. Vậy $p = n$, và $K = M \mathbb{R}^n_+$, trong đó $g_1, \dots, g_n$ là các cột của $M$.

Một nón đối xứng thì thuần nhất, nên nó có dạng này. Ngược lại, $M \mathbb{R}^n_+$ thuần nhất, và tự đối ngẫu đối với tích trong $\langle M^{-1} x, M^{-1} y \rangle$.
:::

::: solution exr:cprg-lean
Với chiều từ nón đối ngẫu sang nón, thử với $(x, t) = (-y, \lVert y \rVert)$ và với $(x, t) = (0, 1)$. Chúng cho $\lVert y \rVert (s - \lVert y \rVert) \ge 0$ và $s \ge 0$, nên $\lVert y \rVert \le s$. Với chiều còn lại, bất đẳng thức Cauchy-Schwarz cho $-\langle x, y \rangle \le \lVert x \rVert \lVert y \rVert \le t s$. Tệp dưới đây đã được kiểm tra bằng Lean 4.36.0 và Mathlib của thư viện này.

```lean
import Mathlib.Analysis.InnerProductSpace.Basic

open scoped InnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

theorem lorentz_self_dual (y : E) (s : ℝ) :
    (∀ (x : E) (t : ℝ), ‖x‖ ≤ t → 0 ≤ ⟪x, y⟫_ℝ + t * s) ↔ ‖y‖ ≤ s := by
  constructor
  · intro h
    have h1 := h (-y) ‖y‖ (by rw [norm_neg])
    have h2 := h 0 1 (by simp)
    rw [inner_neg_left, real_inner_self_eq_norm_sq] at h1
    simp only [inner_zero_left, zero_add, one_mul] at h2
    nlinarith [norm_nonneg y]
  · intro hs x t hx
    have hc : -⟪x, y⟫_ℝ ≤ ‖x‖ * ‖y‖ := by
      have := abs_real_inner_le_norm x y
      linarith [neg_abs_le ⟪x, y⟫_ℝ]
    have ht : ‖x‖ * ‖y‖ ≤ t * s :=
      mul_le_mul hx hs (norm_nonneg y) ((norm_nonneg x).trans hx)
    linarith
```
:::
