---
title: Lời giải
source: content/N7-functional-analysis/08-spectrum/solutions.md
source_hash: "f3e91df1"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sptr-examples
1. $(z - A)^{-1}$ là ma trận đường chéo với các phần tử $1/(z - 1)$ và $1/(z + 1)$, nên chuẩn của nó là số lớn hơn trong hai số $1/|z - 1|$ và $1/|z + 1|$. Tại $z = 0$ chuẩn bằng $1$. Tại $z = 2i$ cả hai khoảng cách đều bằng $\sqrt5$, và chuẩn bằng $1/\sqrt5$.
2. Nếu $(z - M) f = 0$ thì $(z - x) f(x) = 0$ với hầu hết $x$, và $z - x = 0$ tại nhiều nhất một điểm, nên $f = 0$ hầu khắp nơi. Nghịch đảo của $2 - M$ là phép nhân với $1/(2 - x)$, hàm này nhận giá trị trong $[\frac12, 1]$ trên $[0, 1]$. Chuẩn của nó không vượt quá $1$, và các hàm $\sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$ cho thấy chuẩn đó bằng $1$.
3. Ảnh của $S$ là $\{ y : y_1 = 0 \}$. Với $y$ như vậy, $\lVert e_1 - y \rVert^2 = 1 + \sum_{k \ge 2} |y_k|^2 \ge 1$, với dấu bằng tại $y = 0$. Vậy $e_1$ có khoảng cách $1$ tới ảnh.
:::

::: answer chk:sptr-adjoint
1. $(i S)^* = - i S^*$ theo phần 3 của @thm:sptr-adjoint, và $(S^2)^* = (S^*)^2$, là ánh xạ $(y_1, y_2, \ldots) \mapsto (y_3, y_4, \ldots)$.
2. $V^* 1 (y) = \int_y^1 1 \, dx = 1 - y$. Vì $V 1 (x) = x$ nên $V^* V 1 (y) = \int_y^1 x \, dx = (1 - y^2)/2$.
3. Có. Theo @prop:sptr-kernel-range, bao đóng của ảnh của $T^*$ là $(\ker T)^\perp = \{0\}^\perp = H_1$.
:::

::: answer chk:sptr-spectrum
1. Cho $E$ là ảnh của $P$. Một vectơ của $E$ khác $0$ là một vectơ riêng ứng với $1$, và một vectơ của $E^\perp$ khác $0$ là một vectơ riêng ứng với $0$. Với $z \ne 0, 1$, đặt $Q = \frac1z (I - P) + \frac{1}{z - 1} P$. Vì $P^2 = P$ nên $(z - P)(I - P) = z (I - P)$ và $(z - P) P = (z - 1) P$. Vậy $(z - P) Q = (I - P) + P = I$, và tương tự $Q (z - P) = I$. Do đó $\sigma(P) = \{0, 1\}$ và $R(z) = Q$.
2. $z - 2 S = 2 (\frac{z}{2} - S)$, nên $z \in \sigma(2 S)$ đúng khi $\frac{z}{2} \in \sigma(S)$, và điều tương tự đúng với từng phần. Theo @prop:sptr-shift, $\sigma(2 S)$ là đĩa đóng bán kính $2$, phổ dư là đĩa mở bán kính $2$, phổ liên tục là đường tròn bán kính $2$, và phổ điểm là tập rỗng.
3. Cho $|z| > \lVert T \rVert$. Khi đó $\lVert (z - T) x \rVert \ge |z| \lVert x \rVert - \lVert T x \rVert \ge (|z| - \lVert T \rVert) \lVert x \rVert$, nên $\lVert (z - T) x_n \rVert$ không thể dần tới $0$ với các vectơ đơn vị $x_n$.
:::

::: answer chk:sptr-nonempty
1. Với $T = 0$, $R(z) = \frac1z I$ với $z \ne 0$. Khi đó $R(z) - R(w) = \big( \frac1z - \frac1w \big) I = \frac{w - z}{z w} I = (w - z) R(z) R(w)$.
2. Ở đây $g(z) = \frac{1}{z - 1}$. Theo chuỗi của @ex:sptr-means-diagonal với $a = 1$, $m(r) = -1$ với $0 < r < 1$ và $m(r) = 0$ với $r > 1$.
3. Nó được dùng ở bước cuối, để tìm $x$ với $T^{-1} x \ne 0$. Trên $X = \{0\}$ toán tử duy nhất là $0$, và $z - 0$ là một song ánh của $\{0\}$ với nghịch đảo bị chặn $0$ với mọi $z$. Vậy ở đó $\sigma(0) = \emptyset$.
:::

::: answer chk:sptr-radius
1. Với $p(z) = z^2 + z$, @prop:sptr-polynomial-mapping cho $\sigma(S^2 + S) = \{ z^2 + z : |z| \le 1 \}$. Vì $p$ tăng trên $[0, 1]$ từ $0$ tới $2$ nên $\sigma(M^2 + M) = p([0, 1]) = [0, 2]$.
2. $\{ z^m : z \in \sigma(T) \} = \sigma(T^m) = \sigma(0) = \{0\}$, nên $\sigma(T) \subseteq \{0\}$. Theo @thm:sptr-nonempty nó khác rỗng, nên $\sigma(T) = \{0\}$.
3. $\lVert (S^*)^n \rVert = 1$, vì $(S^*)^n e_{n+1} = e_1$ và $\lVert S^* \rVert = 1$. Vậy $\lVert (2 S^*)^n \rVert^{1/n} = 2$ và $r(2 S^*) = 2$, là môđun lớn nhất trong $2 \overline{\mathbb{D}}$. $M^n$ là phép nhân với $x^n$, có chuẩn $1$, nên $r(M) = 1$, là điểm lớn nhất của $[0, 1]$.
:::

::: answer chk:sptr-self-adjoint
1. $\langle x, T x \rangle = |x_1|^2 + i |x_2|^2$ với $|x_1|^2 + |x_2|^2 = 1$. Vậy $W(T)$ là đoạn thẳng từ $1$ tới $i$.
2. $(S + S^*)^* = S^* + S^{**} = S^* + S$. Theo @thm:sptr-self-adjoint, $\sigma(T)$ gồm toàn số thực, và nó nằm trong đĩa bán kính $\lVert T \rVert \le 2$. Vậy $\sigma(T) \subseteq [-2, 2]$.
3. $\langle f, M^2 f \rangle = \int_0^1 x^2 |f(x)|^2 \, dx$ nằm trong $[0, 1]$ với $\lVert f \rVert = 1$. Các hàm $\sqrt{n} \, \mathbb{1}_{[0, 1/n]}$ và $\sqrt{n} \, \mathbb{1}_{[1 - 1/n, 1]}$ cho các giá trị dần tới $0$ và tới $1$. Vậy $a = 0$ và $b = 1$.
:::

::: answer chk:sptr-link-n5
1. $F_x(z) = \sum_{k \ge 2} 2^{2-k} z^{k-1} = z/(1 - \frac{z}{2})$. Thứ nhất, $S^* x = (1, \frac12, \frac14, \ldots)$, với hàm $1/(1 - \frac{z}{2})$. Thứ hai, $(F_x(z) - F_x(0))/z = 1/(1 - \frac{z}{2})$.
2. $E = \{ F_x : x_1 = x_2 = 0 \}$, là hạt nhân của hai phiếm hàm bị chặn, nên nó đóng. Phép dịch bảo toàn điều kiện $x_1 = x_2 = 0$. Hàm $u = z^2$ là một hàm trong, và $z^2 H^2 = \{ F_x : x_1 = x_2 = 0 \} = E$.
3. Các không điểm là $0$, cấp $1$, và $\frac12$. Vậy $B(z) = z \, \frac{\frac12 - z}{1 - \frac{z}{2}}$, và $u = h/B = -(1 - \frac{z}{2}) = \frac{z}{2} - 1$, hàm này không có không điểm trong $\mathbb{D}$. Trên đường tròn $|h| = |z - \frac12|$, với giá trị lớn nhất $\frac32$ tại $z = -1$, nên $c = \frac32$ theo @cor:cif-maximum-boundary. Ngoài ra $\sup_{\mathbb{D}} |u| = \frac32$.
:::

## Bài tập

::: solution exr:sptr-integral-adjoint
1. Hàm $\overline{g(x)} k(x, y) f(y)$ khả tích trên $[0, 1]^2$, vì $|k|$ bị chặn và $\lVert g \rVert_1 \lVert f \rVert_1 \le \lVert g \rVert \lVert f \rVert$. Theo định lý Fubini,
$$ \langle g, T_k f \rangle = \int_0^1 \overline{ \Big( \int_0^1 \overline{k(x, y)} \, g(x) \, dx \Big) } f(y) \, dy . $$
Vậy $(T_k^* g)(y) = \int_0^1 \overline{k(x, y)} \, g(x) \, dx$, là toán tử tích phân với nhân $(y, x) \mapsto \overline{k(x, y)}$. Đổi tên các biến, ta được nhân của $T_k^*$ tại $(x, y)$ là $\overline{k(y, x)}$.
2. Theo @ex:sptr-volterra-adjoint, $(V f)(x) + (V^* f)(x) = \int_0^x f + \int_x^1 f = \int_0^1 f = \langle 1, f \rangle$.
3. $\langle f, (V + V^*) f \rangle = \langle f, \langle 1, f \rangle 1 \rangle = \langle 1, f \rangle \langle f, 1 \rangle = |\langle 1, f \rangle|^2$. Ngoài ra $\langle f, V^* f \rangle = \langle V f, f \rangle$, là số phức liên hợp của $\langle f, V f \rangle$. Vậy vế trái bằng $2 \operatorname{Re} \langle f, V f \rangle$, và $\operatorname{Re} w \ge 0$ với mỗi $w \in W(V)$.
:::

::: solution exr:sptr-diagonal
1. $D e_k = d_k e_k$, nên mỗi $d_k$ là một trị riêng. Nếu $(z - D) x = 0$ với $x \ne 0$ thì $(z - d_k) x_k = 0$ với mọi $k$, và $x_k \ne 0$ với một $k$ nào đó, nên $z = d_k$.
2. $\sigma(D)$ đóng và chứa mỗi $d_k$, nên nó chứa bao đóng $C$ của $\{ d_k \}$. Nếu $z \notin C$ thì $\delta = \inf_k |z - d_k| > 0$, và $(z - D)^{-1} x = \big( x_k/(z - d_k) \big)_k$ bị chặn với chuẩn không vượt quá $1/\delta$. Vậy $\sigma(D) = C$.
3. $C = \{ 1/k : k \ge 1 \} \cup \{0\}$, và $\sigma_p(D) = \{ 1/k \}$. Vì $d_k \ne 0$ nên $D$ là đơn ánh. $D$ tự liên hợp, vì các $d_k$ là số thực, nên ảnh của nó trù mật theo @prop:sptr-kernel-range. Do đó $\sigma_c(D) = \{0\}$ và $\sigma_r(D) = \emptyset$.
:::

::: solution exr:sptr-isometry
1. Theo đẳng thức phân cực của A2, $\langle T x, T y \rangle$ là một tổ hợp của các số $\lVert T (x + i^k y) \rVert^2 = \lVert x + i^k y \rVert^2$, $k = 0, 1, 2, 3$. Vậy $\langle T x, T y \rangle = \langle x, y \rangle$, tức là $\langle x, T^* T y \rangle = \langle x, y \rangle$ với mọi $x$, và $T^* T = I$.
2. Đặt $P = T T^*$. Khi đó $P^* = P$ và $P^2 = T (T^* T) T^* = P$. Vậy $\langle P u, y - P y \rangle = \langle u, P y - P^2 y \rangle = 0$, và $P$ là phép chiếu trực giao lên ảnh của nó. Ảnh này nằm trong $T(H)$, và $P T x = T (T^* T) x = T x$, nên nó bằng $T(H)$. Tập này đóng, vì $T$ bảo toàn khoảng cách và $H$ đầy đủ.
3. Một toán tử unita $T$ là toàn ánh. Ngược lại, nếu $T(H) = H$ thì $T T^* = I$ theo phần 2, và $T^* T = I$ theo phần 1.
4. $S^* S = I$, nên $\sigma(S^* S) = \{1\}$. $S S^*$ là phép chiếu lên $\{ x : x_1 = 0 \}$, tập này khác $\{0\}$ và khác $\ell^2$. Theo câu tự kiểm tra đầu tiên của Mục 8.3, $\sigma(S S^*) = \{0, 1\}$.
:::

::: solution exr:sptr-shift-other-spaces
1. $L x = z x$ nghĩa là $x_{k+1} = z x_k$, nên $x = x_1 (1, z, z^2, \ldots)$. Dãy này nằm trong $\ell^1$ với $x \ne 0$ đúng khi $|z| < 1$ và $x_1 \ne 0$. Vậy $\sigma_p(L) = \mathbb{D}$. Vì $\lVert L \rVert \le 1$ và phổ đóng nên $\sigma(L) = \overline{\mathbb{D}}$.
2. Cùng dãy đó bị chặn đúng khi $|z| \le 1$. Với $|z| > 1$ không có trị riêng nào, vì $\lVert L \rVert \le 1$. Vậy $\sigma_p(L) = \overline{\mathbb{D}}$.
3. $S x = z x$ cho $0 = z x_1$ và $x_k = z x_{k+1}$, và như trong @ex:sptr-shift-no-eigenvalue, $x = 0$. Cho $|z| \le 1$ và $b = (1, z, z^2, \ldots) \in \ell^\infty$, với phiếm hàm $g(x) = \sum_k b_k x_k$ trên $\ell^1$. Khi đó $g((z - S) x) = ((z - S)' g)(x)$, và $(z - S)' g$ ứng với $z b - L b = 0$. Vậy $g \ne 0$ triệt tiêu trên ảnh của $z - S$. Hạt nhân của nó là một không gian con đóng khác $\ell^1$ và chứa ảnh, nên ảnh không trù mật.
:::

::: solution exr:sptr-dual-spectrum
Đặt $A = z - T$, nên $A' = z - T'$. Nếu $A$ có nghịch đảo bị chặn $B$ thì $B' A' = (A B)' = I$ và $A' B' = (B A)' = I$, nên $z \notin \sigma(T')$.

Ngược lại, cho $A'$ có một nghịch đảo bị chặn. Với $x \in X$ và $x \ne 0$, phần 2 của @thm:hahn-norming, ở dạng phức (@exr:hahn-complex-real), cho $h \in X^*$ với $\lVert h \rVert = 1$ và $h(x) = \lVert x \rVert$. Đặt $g = (A')^{-1} h$. Khi đó $\lVert x \rVert = g(A x) \le \lVert (A')^{-1} \rVert \lVert A x \rVert$. Vậy $A$ bị chặn dưới, và ảnh của nó đóng theo @thm:bop-closed-range. Nếu ảnh $N$ không phải toàn bộ $X$, lấy $x_0 \notin N$. Vì $N$ đóng nên $\operatorname{dist}(x_0, N) > 0$, và dạng phức của @prop:hahn-distance (@exr:hahn-complex-real) cho $g \in N^0$ với $g(x_0) \ne 0$. Khi đó $A' g = g \circ A = 0$, mâu thuẫn với tính đơn ánh của $A'$. Vậy $A$ là toàn ánh, và nghịch đảo của nó bị chặn theo @thm:bop-closed-range. Do đó $z \notin \sigma(T)$.
:::

::: solution exr:sptr-multiplication-continuous
1. $\langle h, g f \rangle = \int_0^1 \overline{h} g f = \langle \overline{g} h, f \rangle$, nên $M_g^* = M_{\overline{g}}$. Tập $g([0, 1])$ compact. Nếu $z$ không thuộc tập này thì $1/(z - g)$ liên tục, và phép nhân với hàm đó là một nghịch đảo bị chặn của $z - M_g$. Nếu $z = g(x_0)$, lấy các khoảng $I_n \subseteq [0, 1]$ có độ dài $1/n$ chứa $x_0$, và đặt $\varepsilon_n = \max_{I_n} |z - g|$, dãy này dần tới $0$ do tính liên tục. Khi đó $f_n = \sqrt{n} \, \mathbb{1}_{I_n}$ thỏa mãn $\lVert (z - M_g) f_n \rVert \le \varepsilon_n$. Vậy $z$ là một trị riêng xấp xỉ, và $\sigma(M_g) = g([0, 1])$.
2. $(z - g) f = 0$ hầu khắp nơi nghĩa là $f = 0$ hầu khắp nơi bên ngoài tập đóng $\{ g = z \}$. Nếu tập này có độ dài dương thì hàm chỉ thị của nó là một vectơ riêng. Nếu nó có độ dài $0$ thì $f = 0$ hầu khắp nơi.
3. $g([0, 1]) = [0, 1]$. Tập $\{ g = 1 \} = [\frac12, 1]$ có độ dài dương, và $\{ g = z \} = \{ z/2 \}$ với $0 \le z < 1$. Vậy $\sigma_p(M_g) = \{1\}$. Vì $g$ thực nên $M_g$ tự liên hợp, và với $z$ thực, ảnh của $z - M_g$ trù mật khi $z - M_g$ là đơn ánh. Vậy $\sigma_c(M_g) = [0, 1)$ và $\sigma_r(M_g) = \emptyset$.
:::

::: solution exr:sptr-weighted-shift
Với $n \ge 1$, $Z^n e_j = c_j e_{j+n}$ với $c_j = a_j a_{j+1} \cdots a_{j+n-1}$. Các $j$ khác nhau đi tới các vectơ đơn vị khác nhau, nên $\lVert Z^n x \rVert^2 = \sum_j c_j^2 |x_j|^2$, và $\lVert Z^n \rVert = \sup_j c_j$.

1. Ở đây $c_j = 1/(j (j+1) \cdots (j + n - 1)) \le 1/n!$, với dấu bằng tại $j = 1$. Vậy $\lVert Z^n \rVert = 1/n!$, và $r(Z) = \lim (1/n!)^{1/n} = 0$ theo @thm:sptr-gelfand. Cùng với @thm:sptr-nonempty, ta có $\sigma(Z) = \{0\}$. Nếu $Z x = 0$ thì $x_k / k = 0$ với mọi $k$, nên $0$ không là trị riêng. Vì $\sigma(Z) = \{0\}$ nên $Z$ không có trị riêng nào. Ảnh nằm trong $\{ y : y_1 = 0 \}$, tập này không trù mật, nên $0 \in \sigma_r(Z)$.
2. Trong $n$ trọng số liên tiếp của dãy $2, 1, 2, 1, \ldots$ có $\lceil n/2 \rceil$ số hai khi trọng số đầu tiên là $2$, và $\lfloor n/2 \rfloor$ số hai trong trường hợp còn lại. Vậy $\lVert Z^n \rVert = 2^{\lceil n/2 \rceil}$, và $r(Z) = \lim 2^{\lceil n/2 \rceil / n} = \sqrt2$.
:::

::: solution exr:sptr-bilateral-shift
1. $\lVert U x \rVert^2 = \sum_k |x_{k-1}|^2 = \lVert x \rVert^2$, và phép dịch $(L x)_k = x_{k+1}$ thỏa mãn $U L = L U = I$. Vậy $U$ là một song ánh bảo toàn chuẩn. Với mọi $x$ và $y$, $\langle y, U x \rangle = \sum_k \overline{y_k} \, x_{k-1} = \sum_k \overline{y_{k+1}} \, x_k = \langle L y, x \rangle$. Vậy $U^* = L = U^{-1}$, và $U$ unita.
2. Vì $\lVert U \rVert = 1$ nên theo @thm:sptr-closed-bounded, $\sigma(U)$ nằm trong đĩa đơn vị đóng. Cho $|z| < 1$. Khi đó $- U (I - z U^*) = z U U^* - U = z - U$. Vì $\lVert z U^* \rVert = |z| < 1$ nên nhân tử $I - z U^*$ khả nghịch theo @prop:cmap-neumann, và $U$ khả nghịch. Vậy $z \notin \sigma(U)$.
3. Cho $U x = z x$. Khi đó $x_{k-1} = z x_k$ với mọi $k$. Nếu $z = 0$ thì $x = 0$. Nếu không, $x_k = z^{-k} x_0$, nên $|x_k| = |z|^{-k} |x_0|$. Các môđun này không dần tới $0$ khi $k \to \infty$ hoặc khi $k \to -\infty$, trừ khi $x_0 = 0$. Vậy $x = 0$.
4. $((z - U) x)_k = z x_k - x_{k-1}$. Với $2 \le k \le n$ giá trị này là $(z^{1-k} - z^{1-k})/\sqrt{n} = 0$. Tại $k = 1$ nó bằng $1/\sqrt{n}$, tại $k = n + 1$ nó bằng $- z^{-n}/\sqrt{n}$, và nó bằng $0$ ở những chỗ khác. Vậy $\lVert (z - U) x \rVert = \sqrt{2/n}$, trong khi $\lVert x \rVert = 1$. Do đó mỗi $z$ trên đường tròn là một trị riêng xấp xỉ, và $\sigma(U)$ là đường tròn theo phần 2. Một toán tử unita là chuẩn tắc, nên $U$ không có phổ dư theo @thm:sptr-normal-radius. Cùng với phần 3, ta có $\sigma(U) = \sigma_c(U)$. Phép dịch phải $S$ trên $\ell^2$ có phổ là toàn bộ đĩa đóng, và đĩa mở là phổ dư của nó. Trên $\ell^2(\mathbb{Z})$ phép dịch là toàn ánh, và đĩa mở không còn nằm trong phổ.
:::

::: solution exr:sptr-jordan-three
1. Đặt $D = \operatorname{diag}(1, e^{it}, e^{2it})$. Các phần tử duy nhất của $D^* J D$ mà khác $0$ là $e^{-i(j-1)t} \, e^{ijt} = e^{it}$ tại các vị trí $(j, j+1)$, nên $D^* J D = e^{it} J$. Vì $\langle x, D^* J D x \rangle = \langle D x, J D x \rangle$ và $D$ biến mặt cầu đơn vị lên chính nó nên $W(e^{it} J) = W(J)$, tức là $e^{it} W(J) = W(J)$. Tập $W(J)$ compact, vì nó là ảnh liên tục của mặt cầu đơn vị, nó lồi theo @exr:cip-numerical-range, và nó chứa $0 = \langle e_1, J e_1 \rangle$. Gọi $s$ là môđun lớn nhất của các điểm của nó. Khi đó nó chứa đường tròn bán kính $s$, và mỗi điểm của đĩa bán kính $s$ nằm trên một dây cung của đường tròn đó. Vậy $W(J)$ là đĩa đóng bán kính $s$.
2. Nhờ phép quay, $s$ là giá trị lớn nhất của $\operatorname{Re} \langle x, J x \rangle = \langle x, \frac12 (J + J^*) x \rangle$ trên các vectơ đơn vị, và theo thương Rayleigh, giá trị này là trị riêng lớn nhất của $G = \frac12 (J + J^*)$. Ma trận $G$ có các phần tử $\frac12$ ngay cạnh đường chéo và $0$ ở những chỗ khác, và $\det(\lambda - G) = \lambda^3 - \frac12 \lambda$. Vậy $s = 1/\sqrt2 = \frac{\sqrt2}{2}$.
:::

::: solution exr:sptr-products
1. Vì $(I - A C) E = I$ nên $E - A C E = I$, và
$$ (I - C A)(I + C E A) = I - C A + C (E - A C E) A = I - C A + C A = I . $$
Tương tự, $E (I - A C) = I$ cho $(I + C E A)(I - C A) = I - C A + C (E - E A C) A = I$.
2. Với $z \ne 0$, $z - A C = z \big( I - (A/z) C \big)$ và $z - C A = z \big( I - C (A/z) \big)$. Theo phần 1, áp dụng cho $A/z$ và $C$ và cả cho $C$ và $A/z$, toán tử này có nghịch đảo bị chặn đúng khi toán tử kia có. Vậy hai phổ trùng nhau ngoài điểm $0$.
3. Giả sử $A C - C A = I$. Khi đó $z - A C = (z - 1) - C A$, nên $\sigma(A C) = \Lambda + 1$ với $\Lambda = \sigma(C A)$. Theo phần 2, $\Lambda \cup \{0\} = (\Lambda + 1) \cup \{0\}$, và $\Lambda$ compact và khác rỗng theo @thm:sptr-nonempty. Cho $z \in \Lambda$ có phần thực lớn nhất $s$. Khi đó $z + 1 \in \Lambda \cup \{0\}$, và $z + 1 \notin \Lambda$, nên $z + 1 = 0$ và $s = -1$. Bây giờ cho $w \in \Lambda$ có phần thực nhỏ nhất $q \le -1$. Khi đó $w \ne 0$, nên $w = v + 1$ với $v \in \Lambda$, và $\operatorname{Re} v = q - 1 < q$. Điều này mâu thuẫn với cách chọn $w$.
:::

::: solution exr:sptr-radius-rules
1. $(A C)^n = A (C A)^{n-1} C$, nên $\lVert (A C)^n \rVert^{1/n} \le (\lVert A \rVert \lVert C \rVert)^{1/n} \big( \lVert (C A)^{n-1} \rVert^{1/(n-1)} \big)^{(n-1)/n}$. Nếu $A = 0$ hoặc $C = 0$ thì cả hai bán kính đều bằng $0$. Nếu không, vế phải dần tới $r(C A)$, nên $r(A C) \le r(C A)$, và bất đẳng thức kia suy ra do tính đối xứng.
2. Vì $A C = C A$ nên $(A C)^n = A^n C^n$, và $\lVert (A C)^n \rVert^{1/n} \le \lVert A^n \rVert^{1/n} \lVert C^n \rVert^{1/n} \to r(A) r(C)$. Với tổng, cho $a > r(A)$ và $c > r(C)$. Theo @thm:sptr-gelfand có $m$ với $\lVert A^k \rVert \le m a^k$ và $\lVert C^k \rVert \le m c^k$ với mọi $k \ge 0$. Định lý nhị thức đúng với các toán tử giao hoán với nhau, nên
$$ \lVert (A + C)^n \rVert \le \sum_{k=0}^{n} \binom{n}{k} \lVert A^k \rVert \lVert C^{n-k} \rVert \le m^2 (a + c)^n . $$
Vậy $r(A + C) \le a + c$, và $r(A + C) \le r(A) + r(C)$.
3. $A = \begin{pmatrix} 0 & 1 \\ 0 & 0 \end{pmatrix}$ và $C = \begin{pmatrix} 0 & 0 \\ 1 & 0 \end{pmatrix}$ có $A^2 = C^2 = 0$, nên $r(A) = r(C) = 0$. Tổng có các trị riêng $\pm 1$, và $A C = \begin{pmatrix} 1 & 0 \\ 0 & 0 \end{pmatrix}$, nên $r(A + C) = r(A C) = 1$.
:::

::: solution exr:sptr-self-adjoint
1. $\langle x, (z - T) x \rangle = z \lVert x \rVert^2 - \langle x, T x \rangle$, và $\langle x, T x \rangle$ là số thực. Vậy phần ảo bằng $t \lVert x \rVert^2$, và theo bất đẳng thức Cauchy-Schwarz, $|t| \lVert x \rVert^2 \le \lVert x \rVert \lVert (z - T) x \rVert$.
2. Với một vectơ đơn vị $x$, $c = \langle x, T x \rangle \in [a, b]$, và $\lVert (z - T) x \rVert \ge |\langle x, (z - T) x \rangle| = |z - c| \ge \operatorname{dist}(z, [a, b])$. Nhân với một vô hướng để có kết quả với mọi $x$.
3. Cho $d = \operatorname{dist}(z, [a, b]) > 0$. Theo phần 2, $z - T$ là đơn ánh, và ảnh của nó đóng theo @thm:bop-closed-range. Toán tử liên hợp của nó là $\overline{z} - T$, và $\operatorname{dist}(\overline{z}, [a, b]) = d$, nên toán tử liên hợp là đơn ánh, và ảnh của $z - T$ trù mật theo @prop:sptr-kernel-range. Vậy $z - T$ là toàn ánh, với nghịch đảo có chuẩn không vượt quá $1/d$.
4. Dạng $[x, y] = \langle x, P y \rangle$ tuyến tính liên hợp theo $x$, tuyến tính theo $y$, thỏa mãn $[y, x] = \overline{[x, y]}$ vì $P^* = P$, và $[x, x] \ge 0$. Chọn $\gamma$ với $|\gamma| = 1$ và $\gamma [x, y] = |[x, y]|$. Với $\tau$ thực,
$$ 0 \le [x + \tau \gamma y, x + \tau \gamma y] = [x, x] + 2 \tau \, |[x, y]| + \tau^2 [y, y] . $$
Nếu $[y, y] > 0$ thì biệt thức của tam thức bậc hai này không vượt quá $0$. Nếu $[y, y] = 0$ thì hàm bậc nhất theo $\tau$ không thể đổi dấu, nên $[x, y] = 0$. Trong cả hai trường hợp $|[y, x]|^2 \le [x, x] [y, y]$. Lấy các vectơ đơn vị $x_n$ với $\langle x_n, T x_n \rangle \to b$, để $[x_n, x_n] \to 0$, và $y = P x_n$:
$$ \lVert P x_n \rVert^4 = |[P x_n, x_n]|^2 \le [x_n, x_n] \, \langle P x_n, P^2 x_n \rangle \le [x_n, x_n] \, \lVert P \rVert^3 \to 0 . $$
Vậy $(b - T) x_n \to 0$, $b$ là một trị riêng xấp xỉ, và $b \in \sigma(T)$. Với $a$, ta áp dụng điều này cho $-T$, khi đó giá trị lớn nhất là $-a$.
:::

::: solution exr:sptr-boundary
1. Vì $\sigma(T)$ đóng nên $z \in \sigma(T)$, và $\operatorname{dist}(z_n, \sigma(T)) \le |z_n - z|$. Theo @eq:sptr-distance, $\lVert R(z_n) \rVert \ge 1/|z_n - z| \to \infty$.
2. Các $y_n$ như vậy tồn tại theo định nghĩa của chuẩn. Viết $(z - T) x_n = (z - z_n) x_n + (z_n - T) x_n$, trong đó $(z_n - T) x_n = y_n / \lVert R(z_n) y_n \rVert$. Vậy $\lVert (z - T) x_n \rVert \le |z - z_n| + 2/\lVert R(z_n) \rVert \to 0$.
3. $\lVert (z - S) x \rVert \ge \big| \lVert S x \rVert - |z| \lVert x \rVert \big| = |1 - |z|| \, \lVert x \rVert$. Vậy một trị riêng xấp xỉ của $S$ nằm trên đường tròn, và theo @prop:sptr-boundary, mỗi điểm biên của $\sigma(S)$ cũng vậy. Do đó $\sigma(S) \cap \mathbb{D}$ mở, và nó đóng trong $\mathbb{D}$. Nó chứa $0$, vì $S$ không là toàn ánh. Đĩa $\mathbb{D}$ liên thông, nên $\mathbb{D} \subseteq \sigma(S)$. Vì $\sigma(S)$ đóng và $\lVert S \rVert = 1$ nên $\sigma(S) = \overline{\mathbb{D}}$.
:::

::: solution exr:sptr-numerical-range-operators
1. Cho $\lVert f \rVert = 1$. Khi đó $\langle f, M f \rangle = \int_0^1 x |f(x)|^2 \, dx$ và $1 - \langle f, M f \rangle = \int_0^1 (1 - x) |f(x)|^2 \, dx$. Vì $x > 0$ và $1 - x > 0$ với $0 < x < 1$, mỗi tích phân chỉ bằng $0$ khi $f = 0$ hầu khắp nơi. Vậy cả hai tích phân đều dương, và $W(M) \subseteq (0, 1)$. Cho $0 < t < 1$, và lấy $n$ với $I = [t - \frac{1}{2n}, t + \frac{1}{2n}] \subseteq [0, 1]$. Với $f = \sqrt{n} \, \mathbb{1}_I$, ta có $\lVert f \rVert = 1$ và $\langle f, M f \rangle = n \int_I x \, dx = t$. Vậy $W(M) = (0, 1)$, tập này không đóng. Bao đóng của nó là $[0, 1] = \sigma(M)$, và các giá trị $a = 0$ và $b = 1$ của @thm:sptr-self-adjoint không đạt được.
2. Vì $(S x)_k = x_{k-1}$ với $x_0 = 0$ và $(S^* x)_k = x_{k+1}$,
$$ \langle x, T x \rangle = \sum_{k \ge 2} \overline{x_k} \, x_{k-1} + \sum_{k \ge 1} \overline{x_k} \, x_{k+1} = \sum_{k \ge 1} \overline{x_{k+1}} \, x_k + \overline{\sum_{k \ge 1} \overline{x_{k+1}} \, x_k} , $$
và đại lượng này bằng $2 \operatorname{Re} \sum_{k \ge 1} \overline{x_{k+1}} \, x_k$. Theo $2 p q \le p^2 + q^2$,
$$ |\langle x, T x \rangle| \le \sum_{k \ge 1} 2 |x_k| |x_{k+1}| \le \sum_{k \ge 1} \big( |x_k|^2 + |x_{k+1}|^2 \big) \le 2 \lVert x \rVert^2 . $$
Nếu $|\langle x, T x \rangle| = 2 \lVert x \rVert^2$ thì bất đẳng thức ở giữa xảy ra dấu bằng, nên $|x_k| = |x_{k+1}|$ với mọi $k$. Khi đó $|x_k|$ là hằng số, nên nó bằng $0$, vì $x \in \ell^2$. Vậy $|\langle x, T x \rangle| < 2$ với mỗi vectơ đơn vị $x$.
3. Theo phần 2, $\langle u, T u \rangle = 2 \sum_{k=1}^{n-1} \frac1n = \frac{2 (n - 1)}{n}$. Với $v$, mỗi số hạng đổi dấu, vì $(-1)^{k+1} (-1)^k = -1$, nên $\langle v, T v \rangle = - \frac{2 (n - 1)}{n}$. Cho $n \ge 2$. Khi đó $u$ và $v$ độc lập tuyến tính, nên $x_s = ((1 - s) u + s v)/\lVert (1 - s) u + s v \rVert$ là một vectơ đơn vị với $0 \le s \le 1$, và nó phụ thuộc liên tục vào $s$. Hàm $s \mapsto \langle x_s, T x_s \rangle$ liên tục và nhận giá trị thực, vì $T$ tự liên hợp. Theo định lý giá trị trung gian, hàm này nhận mọi giá trị nằm giữa $- \frac{2(n - 1)}{n}$ và $\frac{2(n - 1)}{n}$. Cho $n \to \infty$. Cùng với phần 2, ta có $W(T) = (-2, 2)$.
4. Theo phần 3, các số $a$ và $b$ của @thm:sptr-self-adjoint là $-2$ và $2$, nên cả hai nằm trong $\sigma(T)$. Một vectơ riêng đơn vị $x$ ứng với $\pm 2$ sẽ cho $\langle x, T x \rangle = \pm 2$, mâu thuẫn với phần 2. Vậy $\pm 2$ không là trị riêng. Theo @thm:sptr-normal-radius, $T$ không có phổ dư, nên $\pm 2$ nằm trong $\sigma_c(T)$.
:::

::: solution exr:sptr-toeplitz-hausdorff
1. Đặt $\alpha = \langle u, T u \rangle$ và $\beta = \langle v, T v \rangle$. Nếu $v = c u$ thì $|c| = 1$ và $\beta = \alpha$. Nếu không, $E$ có số chiều $2$. Với $x \in E$, $\langle x, P T x \rangle = \langle P x, T x \rangle = \langle x, T x \rangle$. Vậy miền giá trị số của $P T$ trên $E$ nằm trong $W(T)$ và chứa $\alpha$ và $\beta$. Theo @exr:cip-numerical-range nó lồi, nên nó chứa đoạn thẳng từ $\alpha$ tới $\beta$.
2. Với một vectơ đơn vị $x$, $|\langle x, (z - T) x \rangle| = |z - \langle x, T x \rangle| \ge d$, và bất đẳng thức Cauchy-Schwarz cho $\lVert (z - T) x \rVert \ge d$. Vì $\langle x, T^* x \rangle = \langle T x, x \rangle$ là số phức liên hợp của $\langle x, T x \rangle$ nên $W(T^*)$ là tập liên hợp của $W(T)$, và $\overline{z}$ có khoảng cách $d$ tới bao đóng của nó. Lập luận tương tự áp dụng được.
3. Theo phần 2 và @thm:bop-closed-range, $z - T$ là đơn ánh với ảnh đóng. Toán tử liên hợp $\overline{z} - T^*$ của nó là đơn ánh, nên ảnh trù mật theo @prop:sptr-kernel-range. Vậy $z - T$ khả nghịch, và $z \notin \sigma(T)$.
4. Với một vectơ đơn vị $x$, $|\langle x, S x \rangle| \le \lVert x \rVert \lVert S x \rVert = 1$, với dấu bằng chỉ khi $S x$ là một bội của $x$, điều mà @ex:sptr-shift-no-eigenvalue loại trừ. Vậy $W(S) \subseteq \mathbb{D}$, và theo phần 3, $\overline{\mathbb{D}} = \sigma(S) \subseteq \overline{W(S)} \subseteq \overline{\mathbb{D}}$. Toán tử unita $U = \operatorname{diag}(e^{ikt})$ cho $U^* S U = e^{-it} S$, nên $W(S)$ bất biến qua các phép quay, như trong @exr:sptr-jordan-three. Cho $w \in \mathbb{D}$. Có một $p \in W(S)$ với $|p| > |w|$, vì $\overline{W(S)} = \overline{\mathbb{D}}$. Đường tròn bán kính $|p|$ nằm trong $W(S)$, và $w$ nằm trên một dây cung của đường tròn đó. Theo phần 1, $w \in W(S)$. Vậy $W(S) = \mathbb{D}$.
:::

::: solution exr:sptr-gelfand-ring
1. Nếu $\lVert 1 - b \rVert < 1$ thì chuỗi Neumann $\sum_n (1 - b)^n$ hội tụ trong $A$, vì $\lVert (1 - b)^n \rVert \le \lVert 1 - b \rVert^n$, và tổng của nó là một nghịch đảo của $b$. Khi đó chứng minh của @thm:sptr-closed-bounded áp dụng được nguyên văn, với $z 1 - a$ thay cho $z - T$.
2. Đẳng thức giải thức và @lem:sptr-cauchy-riemann đúng với $g(z) = f(R(z))$ với $f \in A^*$, bằng cùng các chứng minh. Nếu $\sigma(a)$ rỗng thì các trung bình cho $f(a^{-1}) = 0$ với mọi $f$, nên $a^{-1} = 0$ nhờ các phiếm hàm đạt chuẩn, mâu thuẫn với $a^{-1} a = 1 \ne 0$. Với công thức, phép phân tích thành nhân tử trong @prop:sptr-polynomial-mapping cho $z^n \in \sigma(a^n)$ với $z \in \sigma(a)$, nên $|z|^n \le \lVert a^n \rVert$. Chứng minh của @thm:sptr-gelfand với $h(z) = z^{n+1} f(R(z))$ cho $|f(a^n)| \le C_\rho \rho^{n+1} \lVert f \rVert$ với $\rho > r(a)$, và do đó $\lVert a^n \rVert \le C_\rho \rho^{n+1}$.
3. Ký hiệu $\zeta$ là hàm $z$. Trong $A$, $w - \zeta$ có nghịch đảo đúng khi nó không có không điểm trên đường tròn, tức là khi $|w| \ne 1$. Vậy phổ trong $A$ là đường tròn. Trong $B$, với $|w| > 1$ chuỗi $\sum_n \zeta^n w^{-n-1}$ hội tụ đều trên đường tròn tới $1/(w - \zeta)$, nên các $w$ này không thuộc phổ. Một nghịch đảo trong $B$ cũng là một nghịch đảo trong $A$, nên đường tròn nằm trong phổ trong $B$. Cho $|w| < 1$, và giả sử $c \in B$ là một nghịch đảo của $w - \zeta$. Lấy các đa thức $p_n \to c$ đều trên đường tròn. Các đa thức $q_n(z) = (w - z) p_n(z) - 1$ dần tới $0$ đều trên đường tròn. Theo nguyên lý môđun cực đại (@cor:cif-maximum-boundary), chúng dần tới $0$ trên $\overline{\mathbb{D}}$. Nhưng $q_n(w) = -1$ với mọi $n$. Vậy phổ trong $B$ là $\overline{\mathbb{D}}$.
:::

::: solution exr:sptr-volterra-compute
Bảng cho các giá trị với $N = 800$, đã làm tròn.

| $n$ | $\lVert V_N^n \rVert$ | $1/n!$ | $\lVert V_N^n \rVert^{1/n}$ | $(1/n!)^{1/n}$ | $n! \, \lVert V_N^n \rVert$ |
| --- | --- | --- | --- | --- | --- |
| $1$ | $0.63662$ | $1$ | $0.6366$ | $1$ | $0.6366$ |
| $2$ | $0.28441$ | $0.5$ | $0.5333$ | $0.7071$ | $0.5688$ |
| $3$ | $0.090812$ | $0.16667$ | $0.4495$ | $0.5503$ | $0.5449$ |
| $5$ | $4.3852 \cdot 10^{-3}$ | $8.3333 \cdot 10^{-3}$ | $0.3376$ | $0.3839$ | $0.5262$ |
| $10$ | $1.4133 \cdot 10^{-7}$ | $2.7557 \cdot 10^{-7}$ | $0.2065$ | $0.2208$ | $0.5129$ |
| $15$ | $3.8897 \cdot 10^{-13}$ | $7.6472 \cdot 10^{-13}$ | $0.1488$ | $0.1557$ | $0.5087$ |
| $20$ | $2.0830 \cdot 10^{-19}$ | $4.1103 \cdot 10^{-19}$ | $0.1164$ | $0.1204$ | $0.5068$ |

1. Giá trị đầu tiên bằng $\lVert V \rVert = 2/\pi$ chính xác tới năm chữ số, như trong @ex:bop-volterra-norm. Mỗi giá trị nằm dưới cận $1/n!$, nhỏ hơn khoảng $2$ lần với $n$ lớn.
2. Các ước lượng giảm về $0$, như @prop:sptr-volterra khẳng định, nhưng giảm chậm. Theo công thức Stirling, $(1/n!)^{1/n}$ có dáng điệu như $e/n$, và các ước lượng bám sát cận này.
3. Các tích giảm dần và dường như ổn định gần $\frac12$. Đây là một nhận xét rút ra từ bảng, và chương này không chứng minh nó.
:::

::: solution exr:sptr-lean
Với phần 1, một lời giải là

```lean
example {A : Type*} [NormedRing A] [NormedAlgebra ℂ A] [CompleteSpace A] [Nontrivial A]
    (a : A) : ∃ z : ℂ, ¬ IsUnit (algebraMap ℂ A z - a) := by
  obtain ⟨z, hz⟩ := spectrum.nonempty a
  exact ⟨z, hz⟩
```
Quan hệ thuộc `z ∈ spectrum ℂ a` theo định nghĩa chính là mệnh đề `¬ IsUnit (algebraMap ℂ A z - a)`, nên `hz` có đúng kiểu cần có.

Với phần 2, `[Nontrivial A]` nói rằng $A$ có hai phần tử khác nhau, nên $1 \ne 0$; với $A = B(X)$ điều này xảy ra đúng khi $X \ne \{0\}$. `[CompleteSpace A]` ứng với tính đầy đủ của $X$, vì $B(X)$ đầy đủ khi $X$ đầy đủ. Với $A = B(X)$ và $a = T$, $z \in$ `spectrum ℂ T` nói rằng $z - T$ không có nghịch đảo trong $B(X)$, tức là $z \in \sigma(T)$.
:::
