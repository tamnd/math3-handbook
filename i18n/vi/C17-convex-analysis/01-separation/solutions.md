---
title: "Lời giải"
source: content/C17-convex-analysis/01-separation/solutions.md
source_hash: "aaeeff80"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:csep-opening
1. Bình phương chuẩn của nó là $\sum_n (1 + 4^{-n}) = \infty$. Vectơ là $e_1 + \frac12 e_2 + e_3 + \frac14 e_4$.
2. Theo @eq:csep-opening-gap, $N = 9$ cho $2^{-9}/\sqrt3 \approx 1.13 \cdot 10^{-3}$, và $N = 10$ cho $5.64 \cdot 10^{-4}$. Vậy lấy $x = -\sum_{k \le 10} e_{2k-1}$ và $y = -\sum_{k \le 10} (e_{2k-1} + 2^{-k} e_{2k})$.
3. Không: $y \in X \cap Y$ có $y_{2n} = 0$, nên $y_{2n-1} = 2^n y_{2n} = 0$. Tổng $X + Y$ trù mật, theo bước 4. Nó không chứa $c$, vì $c = x + y$ sẽ cho $x - c = -y \in Y$. Vậy $X + Y$ không đóng.
:::

::: answer chk:csep-dual-pairs
1. Theo @thm:csep-dual-pair, đó là các phiếm hàm $x \mapsto \sum_n x_n y_n$ với $y \in c_{00}$. Phiếm hàm $x \mapsto \sum_n x_n / n$ không phải là một trong số đó: nếu nó là $\langle \cdot , y \rangle$, thì với $n$ lớn hơn vị trí của tọa độ khác không cuối cùng của $y$, vectơ $e_n$ sẽ cho $1/n = 0$.
2. $f(x) = x_1$ cho $\sup_A f = 1 < 2 = f(2 e_1)$.
3. Có. Nó lồi và đóng theo chuẩn, vì là giao của các nửa không gian đóng $x_n \ge 0$. Theo @cor:csep-mazur, nó đóng yếu.
:::

::: answer chk:csep-core
1. Tập này lồi trong $\mathbb{R}^2$, nên phần trong đại số của nó là phần trong $\{ (s, t) : t > s^2 \}$ của nó.
2. Không. Hướng $e_1$ cho $e_1 + t e_1 \notin C$ với mỗi $t > 0$, vì $\lvert x_1 \rvert \le 1$ không đúng.
3. Tập $\{ x : x_1 > 0 \}$. Nếu $x_1 > 0$, tập này chứa một hình cầu quanh $x$. Nếu $x_1 = 0$, phiếm hàm $f(z) = -z_1$ có $f(x) = 0 = \sup f$ trên tập này, và nó không là hằng ở đó.
:::

::: answer chk:csep-polars
1. $\sup \{ y_1 x_1 + y_2 x_2 : \lvert x_1 \rvert, \lvert x_2 \rvert \le 1 \} = \lvert y_1 \rvert + \lvert y_2 \rvert$, nên tập cực là $\{ y : \lvert y_1 \rvert + \lvert y_2 \rvert \le 1 \}$.
2. $K$ được sinh bởi $(1, 1)$ và $(-1, 1)$. Vậy $K^- = \{ y : y_1 + y_2 \le 0 , \ -y_1 + y_2 \le 0 \} = \{ y : y_2 \le -\lvert y_1 \rvert \}$.
3. $A^\circ = \{ y : y_1 \le 1 \}$. Khi đó $A^{\circ\circ}$ là tập các $x$ với $x_1 y_1 + x_2 y_2 \le 1$ với mọi $y_1 \le 1$ và mọi $y_2$. Điều này buộc $x_2 = 0$ và $0 \le x_1 \le 1$, nên $A^{\circ\circ}$ là đoạn thẳng từ $0$ tới $e_1$, như @thm:csep-bipolar dự đoán.
:::

::: answer chk:csep-recession
1. Hình tròn bị chặn, nên nón lùi xa của nó là $\{ 0 \}$ theo @prop:csep-recession-rn. Với dải, nó là đường thẳng $\{ (s, 0) : s \in \mathbb{R} \}$.
2. $A_\infty$ là nửa đường thẳng hướng lên và $B_\infty = \{ d : d_2 \le 0 \}$, nên $A_\infty \cap B_\infty = \{ 0 \}$, và $A$ compact địa phương. Theo @thm:csep-dieudonne, $A - B$ đóng. Tính trực tiếp, $A - B = \{ (u, v) : v \ge 1 \}$.
3. Nón $\ell^2_+$. Nếu $d_m < 0$, thì $0 + s d$ ra khỏi tập với $s$ lớn. Nếu $d \ge 0$, thì $x + s d$ ở lại trong tập.
:::

::: answer chk:csep-bishop-phelps
1. Mỗi điểm $x$ với $\lVert x \rVert = 1$ là một điểm tựa, với phiếm hàm $y \mapsto \langle x, y \rangle$.
2. Có, tại mỗi điểm $x$ của hình cầu có $x_1 = 1$, chẳng hạn tại $e_1$.
3. $k \lVert x \rVert \le x_2$ với $k^2 = \frac12$ nghĩa là $x_2 \ge 0$ và $x_2^2 \ge x_1^2$. Vậy $K = \{ x : x_2 \ge \lvert x_1 \rvert \}$, một phần tư mặt phẳng.
:::

::: answer chk:csep-krein-smulian
1. Có. Mỗi tập $\{ f : \langle e_n, f \rangle \ge 0 \}$ đóng yếu-sao, nên giao của chúng đóng yếu-sao, và mỗi phần bị chặn cũng vậy.
2. Ở bước 2, tập compact $Q_F$ được định nghĩa với một $F$ hữu hạn, và tính chất giao hữu hạn dùng các hợp hữu hạn. Ở bước 3, các tập hữu hạn $F_n \subseteq \frac1n \overline{B}_X$ cho một dãy dần tới $0$.
3. Với $X$ phản xạ, tôpô yếu-sao của $X^*$ là tôpô yếu của $X^*$, vì đối ngẫu của $X^*$ là $X$. Một tập lồi đóng theo chuẩn thì đóng yếu theo @cor:csep-mazur.
:::

::: answer chk:csep-farkas
1. Không. Phương trình thứ hai cho $x_2 = 2 + x_3 \ge 2$, và khi đó $x_1 = 1 - x_2 < 0$. Một chứng chỉ là $y = (1, -1)$: $T^{\mathsf T} y = (1, 0, 1) \ge 0$ và $\langle b, y \rangle = 1 - 2 = -1 < 0$.
2. Có. Phương trình $(s^2 + 25)^{1/2} - s = 1$ cho $s = 12$, và $x = (12, 5, 13) \in L$ biến thành $(1, 5)$.
3. Ảnh $T(L)$ không đóng. Bổ đề chỉ cho thấy rằng $b$ thuộc bao đóng của $T(L)$, và không có $y$ nào của hệ 2, nhưng $T x = b$ không có nghiệm trong $L$.
:::

## Bài tập

::: solution exr:csep-core-five
1. Hình vuông lồi trong $\mathbb{R}^2$, nên phần trong đại số và phần trong đều là $(0, 1)^2$.
2. Cho $S$ là tập này. Dọc theo một đường thẳng qua $0$ theo hướng $(a, b)$, điểm $t (a, b)$ với $t > 0$ chỉ bị bỏ đi nếu $a > 0$ và $0 < t b < t^2 a^2$, điều này không đúng với $t < b / a^2$. Vậy $0 \in \operatorname{core} S$. Các điểm $(s, s^2/2)$ không thuộc $S$ và dần tới $0$, nên $0$ không phải là một điểm trong.
3. Cả hai đều rỗng. Với $c$ thuộc tập này, cho $x_n = n^{-3/4}$, một vectơ của $\ell^2$. Với $t > 0$ ta được $\lvert c_n + t x_n \rvert \ge t n^{-3/4} - 1/n > 1/n$ với $n$ lớn. Vậy $c + t x$ nằm ngoài tập với mỗi $t > 0$, và $c$ không thuộc phần trong đại số.
4. Phần trong đại số là $\{ x \in c_{00} : \lvert x_n \rvert < 1/n \text{ với mỗi } n \}$, và phần trong là rỗng. Nếu $\lvert x_n \rvert < 1/n$ với mỗi $n$ và $v \in c_{00}$, chỉ có hữu hạn tọa độ thay đổi dọc theo $x + t v$, nên một $t$ nhỏ là đủ. Nếu $\lvert x_m \rvert = 1/m$, hướng $x_m e_m$ không thỏa mãn.
5. Cả hai đều rỗng, vì đoạn thẳng nằm trong một đường thẳng của $\mathbb{R}^3$. Phần trong tương đối của nó là đoạn thẳng mở.
:::

::: solution exr:csep-polar-triangle
Tập cực là $\{ y : y_1 \le 1 , \ y_2 \le 1 , \ -y_1 - y_2 \le 1 \}$, vì một phiếm hàm tuyến tính nhận giá trị lớn nhất của nó trên tam giác tại một góc. Nó là tam giác với các góc $(1, 1)$, $(1, -2)$ và $(-2, 1)$. Tập cực của nó được cho bởi $y_1 + y_2 \le 1$, $y_1 - 2 y_2 \le 1$ và $-2 y_1 + y_2 \le 1$. Các góc của tam giác này là $(1, 0)$, $(0, 1)$ và $(-1, -1)$, tam giác ban đầu, như @thm:csep-bipolar dự đoán.
:::

::: solution exr:csep-recession-polyhedron
Cho $x \in P$. Nếu $M d \le 0$, thì $M (x + s d) \le M x \le q$ với $s \ge 0$, nên $d \in P_\infty$. Nếu một hàng nào đó có $(M d)_i > 0$, thì $(M (x + s d))_i = (M x)_i + s (M d)_i > q_i$ với $s$ lớn, nên $d \notin P_\infty$. Với ví dụ, $P_\infty$ được cho bởi $d_1 \ge 0$, $d_2 \ge 0$, $d_1 + d_2 \ge 0$ và $d_2 - d_1 \le 0$, nên $P_\infty = \{ d : 0 \le d_2 \le d_1 \}$.
:::

::: solution exr:csep-polar-of-cone
Mỗi $y \in K^-$ có $\langle k, y \rangle \le 0 \le 1$ trên $K$, nên $K^- \subseteq K^\circ$. Nếu $y \in K^\circ$ và $k \in K$, thì $t k \in K$ với mỗi $t > 0$, nên $t \langle k, y \rangle \le 1$, và $t \to \infty$ cho $\langle k, y \rangle \le 0$. Với góc phần tư, kiểm tra trên $e_1$ và $e_2$ cho $K^- = \{ y : y_1 \le 0 , \ y_2 \le 0 \}$. Với nửa mặt phẳng, kiểm tra trên $\pm e_1$ và $e_2$ cho $K^- = \{ (0, y_2) : y_2 \le 0 \}$.
:::

::: solution exr:csep-support-ball-segment
Với hình cầu, $\langle c + r u, f \rangle = f(c) + r f(u)$, và $\sup \{ f(u) : \lVert u \rVert \le 1 \} = \lVert f \rVert$. Vậy $\sigma(f) = f(c) + r \lVert f \rVert$. Với đoạn thẳng, $f((1 - t) a + t b) = (1 - t) f(a) + t f(b)$ là afin theo $t \in [0, 1]$, nên $\sigma(f) = \max(f(a), f(b))$.
:::

::: solution exr:csep-discontinuous
Tập $A$ lồi, vì $\lvert \varphi \rvert$ là một hàm lồi. Với $x \in X$, $\lvert \varphi(t x) \rvert = t \lvert \varphi(x) \rvert \le 1$ với $t > 0$ nhỏ, nên $0 \in \operatorname{core} A$. Giả sử $A$ chứa một hình cầu $B(a, r)$. Khi đó $-a \in A$ do tính đối xứng, và với $\lVert z \rVert < r$ tính lồi cho $\frac12 (a + z) + \frac12 (-a) = \frac12 z \in A$. Vậy $B(0, r/2) \subseteq A$. Khi đó $\lvert \varphi \rvert \le 2/r$ trên hình cầu đơn vị. Nhưng $\varphi(u_n) = n$ với $\lVert u_n \rVert = 1$. Vậy $A$ không có điểm trong, và theo @thm:csep-core nó không đóng.
:::

::: solution exr:csep-cones-sum
Với $t > 0$, điểm $x = (-t, 1, (t^2 + 1)^{1/2})$ thuộc $L$, và $x + t (1, 0, -1) = (0, 1, (t^2 + 1)^{1/2} - t)$, dần tới $(0, 1, 0)$. Giả sử $(0, 1, 0) = x + t (1, 0, -1)$ với $x \in L$ và $t \ge 0$. Khi đó $x = (-t, 1, t)$, và $t \ge (t^2 + 1)^{1/2}$ là sai. Vậy $(0, 1, 0) \notin L + R$, và $L + R$ không đóng.
:::

::: solution exr:csep-qri-l2
Cho $u \in A$ và $r > 0$. Một tập $\{ u \le M \}$ nào đó có độ đo dương, vì $u$ hữu hạn hầu khắp nơi. Chọn $E \subseteq \{ u \le M \}$ có độ đo $\delta > 0$ với $\frac{r}{2} \delta^{-1/2} > M$, và cho $v = u - \frac{r}{2} \delta^{-1/2} 1_E$. Khi đó $\lVert v - u \rVert_2 = \frac{r}{2}$, và $v \le M - \frac{r}{2} \delta^{-1/2} < 0$ trên $E$, nên $v \notin A$. Do đó $\operatorname{int} A = \emptyset$.

Nếu $u = 0$ trên một tập $E$ có độ đo dương, thì $f(z) = -\int_E z$ có $f(u) = 0 = \sup_A f$ và $f(1_E) = -\lvert E \rvert$, nên $u \notin \operatorname{qri} A$ theo @prop:csep-quasi-relative-interior. Bây giờ giả sử $u > 0$ hầu khắp nơi, và lấy $v \in L^2$. Cho $E_n = \{ \lvert v \rvert \le n u \}$ và $v_n = v 1_{E_n}$. Khi đó $u + v_n / n \ge 0$, nên $v_n = n ((u + v_n/n) - u)$ thuộc nón của $A - u$. Các tập $E_n$ tăng tới một tập có độ đo đầy đủ, nên $v_n \to v$ trong $L^2$ theo định lý hội tụ bị trội. Vậy bao đóng của nón là $L^2$, và $u \in \operatorname{qri} A$.
:::

::: solution exr:csep-last-entry-fill
Mỗi $x \ne 0$ trong $c_{00}$ có một tọa độ khác không cuối cùng, dương hoặc âm, nên $x \in A$ hoặc $x \in -A$, và không thuộc cả hai. Và $0$ không thuộc tập nào trong hai tập. Cho $D \supseteq A$ lồi với $0 \notin D$, và cho $x \in D \setminus A$. Khi đó $x \ne 0$, nên $-x \in A \subseteq D$, và $0 = \frac12 x + \frac12 (-x) \in D$, một mâu thuẫn. Vậy $D = A$.
:::

::: solution exr:csep-same-support
Đường tròn $\lVert x \rVert = 1$ và hình tròn đóng có hàm tựa $\lVert y \rVert$. Hình tròn mở và hình tròn đóng đều lồi và có cùng hàm tựa. Phần 3 của @prop:csep-support-function nói về các tập lồi đóng, còn đường tròn không lồi và hình tròn mở không đóng. Trong mỗi trường hợp, bao lồi đóng là hình tròn đóng.
:::

::: solution exr:csep-gap-compute
1. Đầu ra của `Gap(N, 60)` khớp với $2^{-N}/\sqrt3$ tới các chữ số được in: $0.2887$, $0.1443$, $0.07217$, $\dots$, $5.638 \cdot 10^{-4}$ với $N = 1, 2, 3, \dots, 10$. Mỗi bước giảm khoảng cách đi một nửa.
2. $\lVert x \rVert^2 = N$ và $\lVert y \rVert^2 = \sum_{k \le N} (1 + 4^{-k}) = N + \frac13 (1 - 4^{-N})$. Các chuẩn tăng như $\sqrt N$, nên các cặp đi ra vô cực. Nếu chúng hội tụ, các giới hạn sẽ cho một điểm chung của các tập đóng $X - c$ và $Y$.
:::

::: solution exr:csep-farkas-compact-base
Tập $T(S)$ compact và lồi, và $0 \notin T(S)$, nên $m = \min_{s \in S} \lVert T s \rVert > 0$. Giả sử $t_n T s_n \to z$ với $t_n \ge 0$ và $s_n \in S$. Khi đó $t_n m \le \lVert t_n T s_n \rVert$ bị chặn, nên một dãy con có $t_n \to t$ và $s_n \to s \in S$. Vậy $z = t T s \in T(K)$, và $T(K)$ đóng. Theo @thm:csep-farkas, đúng một trong hai hệ có nghiệm: $T x = b$ với $x \in K$, hoặc $y \in Z^*$ với $y(T s) \ge 0$ với mỗi $s \in S$ và $\langle b, y \rangle < 0$. Ở đây $T^* y \in K^*$ nghĩa là $\langle T s, y \rangle \ge 0$ trên $S$.
:::

::: solution exr:csep-ks-fails
Cho $r > 0$, và cho $(f_\alpha)$ là một lưới trong $C \cap r \overline{B}_{X^*}$ với $f_\alpha \to f$ yếu-sao, tức là $\langle f_\alpha, x \rangle \to \langle f, x \rangle$ với mỗi $x \in c_{00}$. Khi đó $\lVert f \rVert \le r$, vì hình cầu đóng yếu-sao. Với $w \in \ell^2$ và $x \in c_{00}$,
$$ \lvert \langle f_\alpha - f, w \rangle \rvert \le \lvert \langle f_\alpha - f, x \rangle \rvert + 2 r \lVert w - x \rVert . $$
Vì $c_{00}$ trù mật trong $\ell^2$, điều này cho $\langle f_\alpha, w \rangle \to \langle f, w \rangle$, và với $w = z$ ta được $\langle f, z \rangle = 0$. Vậy $C \cap r \overline{B}_{X^*}$ đóng yếu-sao.

Giả sử $C$ đóng yếu-sao. Lập luận sau @cor:csep-sequential, bước 2 và bước 3, chỉ dùng hạt nhân đóng và @thm:csep-dual-pair. Nó cho thấy $f \mapsto \langle f, z \rangle$ là $f \mapsto \langle f, x \rangle$ với một $x \in c_{00}$ nào đó. Kiểm tra tại $e_n$ cho $z_n = x_n$, nên $z \in c_{00}$, điều này sai. Vậy $C$ không đóng yếu-sao. Chứng minh của @thm:csep-krein-smulian không còn đúng ở bước 4: chuỗi $\sum_k a_k x_k$ không nhất thiết hội tụ trong $c_{00}$.
:::

::: solution exr:csep-extreme-rn
Dùng quy nạp theo $m = \dim \operatorname{aff} C$. Nếu $m = 0$, thì $C$ là một điểm, và điểm đó là cực biên. Giả sử $m \ge 1$. Tập $C$ không bằng $\operatorname{aff} C$, vì một tập afin có số chiều $m \ge 1$ chứa một đường thẳng. Lấy $a$ thuộc phần trong tương đối của $C$ (@def:cvxs-relative-interior) và $z \in \operatorname{aff} C \setminus C$. Các điểm $a + t (z - a)$ với $0 \le t \le 1$ nằm trong $C$ ứng với một khoảng đóng $[0, t_0]$ với $t_0 < 1$, và $x = a + t_0 (z - a)$ không phải là một điểm trong tương đối của $C$.

Ta làm việc trong $\operatorname{aff} C$, vốn là một bản sao của $\mathbb{R}^m$ sau một phép tịnh tiến, nên $C$ có điểm trong ở đó. @thm:cvxs-supporting cho một $h$ tuyến tính không là hằng trên $\operatorname{aff} C$ với $h(x) = \max_C h$. Khi đó $F = \{ c \in C : h(c) = h(x) \}$ khác rỗng, đóng và lồi, và nó không chứa đường thẳng nào. Bao afin của nó nằm trong siêu phẳng $h = h(x)$ của $\operatorname{aff} C$, nên nó có số chiều nhỏ hơn. Theo quy nạp, $F$ có một điểm cực biên $e$.

Giả sử $e = \lambda u + (1 - \lambda) v$ với $u, v \in C$ và $0 < \lambda < 1$. Khi đó $h(u), h(v) \le h(x)$, và trung bình có trọng số của chúng là $h(e) = h(x)$, nên $h(u) = h(v) = h(x)$, và $u, v \in F$. Vì $e$ là cực biên trong $F$, $u = v = e$. Vậy $e$ là một điểm cực biên của $C$.
:::

::: solution exr:csep-qri-uncountable
Mỗi $x \in \ell^2(I)$ chỉ có một số đếm được các chỉ số $i$ với $x_i \ne 0$, vì $\{ i : \lvert x_i \rvert > 1/n \}$ hữu hạn với mỗi $n$. Vậy với $x \in A$, một $i$ nào đó có $x_i = 0$. Phiếm hàm $f(z) = -z_i$ liên tục, $f(x) = 0 = \sup_A f$, và $f(e_i) = -1$, nên $f$ không là hằng trên $A$. Theo @prop:csep-quasi-relative-interior, $x \notin \operatorname{qri} A$. Không gian $\ell^2(I)$ đầy đủ và $A$ đóng và lồi, nhưng $\ell^2(I)$ không khả li: các vectơ $e_i$ đôi một cách nhau một khoảng $\sqrt2$.
:::

::: solution exr:csep-weakly-compact
1. Ánh xạ $T$ liên tục từ tôpô yếu của $X$ tới tôpô yếu của $Z$, vì $g \circ T \in X^*$ với $g \in Z^*$. Vậy $T(A)$ compact yếu, và do đó đóng yếu, vì tôpô yếu là Hausdorff. Do đó $T(A)$ đóng theo chuẩn.
2. $T(\ell^2)$ chứa $c_{00}$, nên nó trù mật. Vectơ $(1/n)$ không thuộc nó, vì $T x = (1/n)$ buộc $x = (1, 1, \dots) \notin \ell^2$. Vậy $T(\ell^2)$ không đóng. Ở đây $\ell^2$ đóng và lồi nhưng không compact yếu.
3. Theo @cor:csep-mazur, chỉ cần chứng minh rằng $A - B$ đóng yếu. Giả sử $a_\alpha - b_\alpha \to z$ yếu, với một lưới. Theo tính compact của $A$, một lưới con nào đó có $a_\beta \to a \in A$ yếu. Khi đó $b_\beta = a_\beta - (a_\beta - b_\beta) \to a - z$ yếu, và $B$ đóng yếu, nên $a - z \in B$. Vậy $z \in A - B$.
:::

::: solution exr:csep-support-hull
Lời giải này là của chúng tôi. Cho $S$ là tập các điểm tựa. Vì $S \subseteq C$ và $C$ đóng và lồi, $\overline{\operatorname{conv}}\, S \subseteq C$. Nếu $C$ không có điểm trong, mỗi điểm của $C$ là một điểm biên, nên $S$ trù mật trong $C$ theo @thm:csep-bishop-phelps, và $C = \overline{S}$. Cho $x$ là một điểm trong, và chọn $z \ne 0$. Tập $\{ t : x + t z \in C \}$ là một khoảng compact $[t_-, t_+]$ với $t_- < 0 < t_+$, vì $C$ bị chặn và đóng. Các điểm $x + t_\pm z$ là các điểm biên, và $x$ nằm trên đoạn thẳng giữa chúng. Các điểm biên thuộc $\overline{S}$, nên $x \in \operatorname{conv} \overline{S} \subseteq \overline{\operatorname{conv}}\, S$. Với ví dụ, nửa mặt phẳng $C = \{ x \in \mathbb{R}^2 : x_2 \ge 0 \}$ có các điểm tựa là các điểm với $x_2 = 0$, và bao lồi đóng của chúng là đường thẳng $x_2 = 0$.
:::

::: solution exr:csep-lean
Ta viết nón cực như một tập, và chứng minh hai bao hàm thức.

```lean
import Mathlib

open scoped RealInnerProductSpace
open Pointwise

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The polar cone of a set `K`. -/
def polarCone (K : Set E) : Set E := {y | ∀ x ∈ K, ⟪x, y⟫ ≤ 0}

theorem polarCone_add (K₁ K₂ : Set E) (h₁ : (0 : E) ∈ K₁) (h₂ : (0 : E) ∈ K₂) :
    polarCone (K₁ + K₂) = polarCone K₁ ∩ polarCone K₂ := by
  ext y
  simp only [polarCone, Set.mem_ofPred_eq, Set.mem_inter_iff]
  constructor
  · intro h
    refine ⟨fun x hx => ?_, fun x hx => ?_⟩
    · simpa using h (x + 0) (Set.add_mem_add hx h₂)
    · simpa using h (0 + x) (Set.add_mem_add h₁ hx)
  · rintro ⟨h1, h2⟩ x hx
    obtain ⟨a, ha, b, hb, rfl⟩ := Set.mem_add.mp hx
    rw [inner_add_left]
    linarith [h1 a ha, h2 b hb]
```

Chiều thứ nhất kiểm tra tổng trên $x + 0$ và $0 + x$, như trong chứng minh của @prop:csep-cone-calculus. Chiều thứ hai tách một điểm của tổng và cộng hai bất đẳng thức.
:::
