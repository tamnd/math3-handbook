---
title: "Lời giải"
source: content/C17-convex-analysis/04-fenchel-rockafellar/solutions.md
source_hash: "a4d7e506"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:frdl-opening
(a) $P(b) = 0 + \lambda (0 + 3 + 0) = 3$ và $Q(0) = \frac12 \lVert b \rVert^2 - \frac12 \lVert b \rVert^2 = 0$, nên khe bằng $3$. (b) Các hệ thức đòi hỏi $u = b - D^{\mathsf T} p = (p, 2 - p)$ với $\lvert p \rvert \le 1$ và $p (2 - 2p) = \lvert 2 - 2p \rvert$. Với $p = 1$, tất cả đều đúng, với $u = (1, 1)$. Cả hai giá trị đều bằng $1$: $P(u) = \frac12 + \frac12$ và $Q(1) = 2 - \frac12 \lVert (1, 1) \rVert^2$.
:::

::: answer chk:frdl-perturbation
(a) Điểm chấp nhận được duy nhất tại $u = 0$ là $x = 1$, nên $p = 1$, và $v(u) = (1 + u)^2$. Với $x = 1 + u$, $F^*(0, y) = \sup_x \big( (x - 1) y - x^2 \big) = \frac14 y^2 - y$, nên $-F^*(0, y) = y - \frac14 y^2$. (b) Giá trị lớn nhất đạt tại $y = 2$ và bằng $1 = p$. Ngoài ra $v'(0) = 2$, đúng như @thm:frdl-stability cho biết.
:::

::: answer chk:frdl-theorem
(a) Ở đây $\sigma_C(y) = \lVert y \rVert$, nên ta cực đại hóa $3 y_1 + 4 y_2 - \lVert y \rVert$ trên $\lVert y \rVert \le 1$. Trên đường tròn bán kính $r$, giá trị lớn nhất là $5r - r$, nên giá trị cần tìm là $4$, tại $y = (\frac35, \frac45)$. (b) Điểm gần nhất là $\bar x = (\frac35, \frac45)$. Thứ nhất, $\bar y$ thuộc nón pháp tuyến của $C$ tại $\bar x$: $\langle c, \bar y \rangle \le 1 = \langle \bar x, \bar y \rangle$ với $c \in C$. Thứ hai, $g(x) = \lVert x_0 - x \rVert$ khả vi tại $\bar x$ với gradient $-(x_0 - \bar x) / \lVert x_0 - \bar x \rVert = -\bar y$.
:::

::: answer chk:frdl-qualification
(a) Hai miền hữu hiệu chỉ gặp nhau tại $0$, nên $(f + g)^*(z) = 0$. Ở đây $f^*(w) = \iota_{\{ w_1 = 0 \}}(w)$, và $g^*(w) = -w_1^2 / (4 w_2)$ với $w_2 < 0$, $g^*(0) = 0$, và $g^*(w) = +\infty$ trong trường hợp khác. Một cách tách $z$ là $(0, s) + (1, -s)$, và nó chỉ có giá trị hữu hạn khi $s > 0$. Khi đó giá trị là $g^*(1, -s) = 1/(4s)$. Infimum $0$ không đạt được. (b) Nón sinh bởi $\operatorname{dom} f - \operatorname{dom} g$ là nửa mặt phẳng $\{ x_2 \le 0 \}$, không phải là một không gian con. Các phần trong tương đối $\{ x_2 = 0 \}$ và $\{ x_2 > x_1^2 \}$ không gặp nhau. Hàm $g$ không phải là hàm đa diện. Hàm $f$ là hàm đa diện, nhưng $\operatorname{ri} \operatorname{dom} g$ không gặp $\operatorname{dom} f$.
:::

::: answer chk:frdl-lagrange
(a) $G(x) = \lvert x \rvert^2 - 2$ với giá trị trong $Z = \mathbb{R}$, và $K = [0, \infty)$. Điểm $x_0 = 0$ là một điểm Slater, vì $-G(0) = 2 > 0$. (b) Với $y > 0$, hàm Lagrange $x_1 + x_2 + y (\lvert x \rvert^2 - 2)$ đạt giá trị nhỏ nhất tại $x_1 = x_2 = -1/(2y)$, với giá trị $-1/(2y) - 2y$. Với $y = 0$, infimum là $-\infty$. Giá trị lớn nhất đạt tại $\bar y = \frac12$ và bằng $-2$. Vậy $\bar x = (-1, -1)$ và $p = -2$, và $\langle G(\bar x), \bar y \rangle = 0$.
:::

::: answer chk:frdl-minimax
(a) $\max_y \lvert x - y \rvert = \max(x, 1 - x)$, nên $\min_x \max_y f = \frac12$. Với mỗi $y$, $\min_x f = 0$ tại $x = y$, nên $\max_y \min_x f = 0$. (b) Khoản trả kỳ vọng là $(1 - s) x + s (1 - x)$. Giá trị nhỏ nhất của nó theo $x$ là $\min(s, 1 - s)$, và số này đạt giá trị lớn nhất $\frac12$ tại $s = \frac12$. Giá trị lớn nhất của nó theo $s$ là $\max(x, 1 - x)$, và số này đạt giá trị nhỏ nhất $\frac12$ tại $x = \frac12$. Vậy giá trị của trò chơi là $\frac12$, và $(x, s) = (\frac12, \frac12)$ là một điểm yên ngựa.
:::

::: answer chk:frdl-applications
(a) Cho $\pi$ là một kế hoạch tối ưu, và cho $\varphi$ và $\psi$ là các giá tối ưu. Khi đó $\int c \, d\pi = \int \varphi \, d\mu + \int \psi \, d\nu = \int (\varphi(s) + \psi(t)) \, d\pi$. Vậy $\int (c - \varphi - \psi) \, d\pi = 0$, và hàm dưới dấu tích phân $\ge 0$. Tại $(1, 0)$, nó bằng $1 - (-1) - 0 = 2 > 0$, nên $\pi$ không có khối lượng ở đó. (b) Ở đây $D(c - x) = -\frac12 \int_0^1 (c - x)^2 / (1 + x)$. Đạo hàm của nó theo $c$ triệt tiêu khi $\int_0^1 (c - x)/(1 + x) = c \ln 2 - 1 + \ln 2 = 0$, tức là tại $c = 1/\ln 2 - 1$. Khi đó $\sigma = \bar \sigma$, và khe là $E(v) - E(\bar u) = \frac{35}{48} - \frac{1}{2 \ln 2} \approx 0.007819$.
:::

::: answer chk:frdl-toland
(a) Vế trái là $-\infty$, vì $\lvert x \rvert - x^2 \to -\infty$. Ở đây $g^*(y) = \frac14 y^2$ và $f^* = \iota_{[-1, 1]}$. Với $\lvert y \rvert > 1$ ta được $\frac14 y^2 - \infty = -\infty$, nên vế phải cũng là $-\infty$. (b) Dòng đầu tiên của chứng minh, $g = g^{**}$. Theo @thm:lcvf-fenchel-moreau, điều này cần $g$ nửa liên tục dưới.
:::

## Bài tập

::: solution exr:frdl-abs-quadratic
Ở đây $f^*(y) = \frac12 y^2$, và $g^*(z) = a z$ với $\lvert z \rvert \le 1$ và bằng $+\infty$ trong trường hợp khác. Vậy bài toán đối ngẫu là cực đại hóa $-\frac12 y^2 + a y$ trên $\lvert y \rvert \le 1$. Nghiệm của nó là $\bar y = a$ nếu $\lvert a \rvert \le 1$ và $\bar y = \operatorname{sign} a$ trong trường hợp khác. Giá trị là $\frac12 a^2$ nếu $\lvert a \rvert \le 1$ và $\lvert a \rvert - \frac12$ trong trường hợp khác. Nghiệm gốc là $\bar x = \bar y$: với $\lvert a \rvert \le 1$, điểm $x = a$ có giá trị $\frac12 a^2$, và với $a > 1$, điểm $x = 1$ có giá trị $a - \frac12$. Các hệ thức: $\bar y \in \partial f(\bar x) = \{ \bar x \}$ đúng. Với $\lvert a \rvert \le 1$, $-\bar y = -a \in [-1, 1] = \partial g(a)$. Với $a > 1$, $\partial g(1) = \{ -1 \} = \{ -\bar y \}$. Trường hợp $a < -1$ là ảnh đối xứng.
:::

::: solution exr:frdl-lp-perturbation
Với $x \ge 0$ cố định, $u$ duy nhất với $F(x, u) < \infty$ là $u = A x - b$. Vậy
$$ F^*(0, y) = \sup_{x \ge 0} \big( \langle A x - b, y \rangle - \langle c, x \rangle \big) = -\langle b, y \rangle + \sup_{x \ge 0} \langle x, A^{\mathsf T} y - c \rangle . $$
Supremum cuối cùng là $0$ nếu $A^{\mathsf T} y \le c$, và là $+\infty$ nếu có một tọa độ của $A^{\mathsf T} y - c$ dương. Vậy $-F^*(0, y) = \langle b, y \rangle$ khi $A^{\mathsf T} y \le c$ và bằng $-\infty$ trong trường hợp khác. Bài toán đối ngẫu là cực đại hóa $\langle b, y \rangle$ với ràng buộc $A^{\mathsf T} y \le c$, và đó là @eq:lpsx-dual.
:::

::: solution exr:frdl-half-plane
Viết $y = t a + w$ với $\langle w, a \rangle = 0$, và cố định $z_0 \in H$. Nếu $w \ne 0$, các điểm $z_0 + s w$ thuộc $H$, và $\langle z_0 + s w, y \rangle \to \infty$ khi $s \to \infty$. Nếu $w = 0$ và $t < 0$, các điểm $z_0 - s a$ thuộc $H$, và ta có cùng kết luận. Nếu $y = t a$ với $t \ge 0$, thì $\langle z, y \rangle = t \langle a, z \rangle \le t \beta$, với đẳng thức tại $z = \beta a / \lVert a \rVert^2$. Vậy $\sigma_H(t a) = t \beta$ với $t \ge 0$, và $\sigma_H = +\infty$ ở các điểm khác. Bây giờ @eq:frdl-distance cho
$$ d(x, H) = \max_{0 \le t \le 1/\lVert a \rVert} t \big( \langle a, x \rangle - \beta \big) = \frac{\max(\langle a, x \rangle - \beta, 0)}{\lVert a \rVert} . $$
Với $a = (1, 1)$, $\beta = 1$ và $x = (2, 3)$, giá trị này là $4 / \sqrt 2 = 2 \sqrt 2$. Điểm gần nhất là $x - 2 (1, 1) = (0, 1)$, ở khoảng cách $\lVert (2, 2) \rVert = 2 \sqrt 2$.
:::

::: solution exr:frdl-saddle-xy
Một điểm yên ngựa $(a, b)$ có $a y \le a b \le x b$ với mọi $x$ và $y$ trong hình vuông. Trên $[-1, 1]^2$, điều này nói rằng $\lvert a \rvert = \max_y a y \le a b \le \min_x x b = -\lvert b \rvert$. Vậy $\lvert a \rvert + \lvert b \rvert \le 0$, và $(0, 0)$ là điểm yên ngựa duy nhất. Trên $[0, 1]^2$, nó nói rằng $a = \max_y a y \le a b \le \min_x x b = 0$. Vậy $a = 0$, và khi đó mọi $b \in [0, 1]$ đều thỏa mãn. Các điểm yên ngựa tạo thành đoạn thẳng $\{ 0 \} \times [0, 1]$. Trong cả hai trường hợp, giá trị là $0$.
:::

::: solution exr:frdl-toland-abs
Vế trái là $\min_x (x^2 - \lvert x \rvert) = -\frac14$, tại $x = \pm \frac12$. Ở đây $g^* = \iota_{[-1, 1]}$ và $f^*(y) = \frac14 y^2$. Với $\lvert y \rvert \le 1$, vế phải có các số hạng $-\frac14 y^2$, và với $\lvert y \rvert > 1$, nó có $+\infty - f^*(y) = +\infty$. Vậy vế phải là $-\frac14$, tại $y = \pm 1$. Chú ý rằng $y = \pm 1 \in \partial g(\pm \frac12)$.
:::

::: solution exr:frdl-lasso
Lấy $f = \lambda \lVert \cdot \rVert_1$ trên $\mathbb{R}^n$ và $g(w) = \frac12 \lVert w - b \rVert^2$ trên $\mathbb{R}^m$. Khi đó $f^*$ là hàm chỉ của $\{ \lVert z \rVert_\infty \le \lambda \}$, và $g^*(z) = \langle b, z \rangle + \frac12 \lVert z \rVert^2$. Vậy $-f^*(A^{\mathsf T} y) - g^*(-y)$ là $\langle b, y \rangle - \frac12 \lVert y \rVert^2$ khi $\lVert A^{\mathsf T} y \rVert_\infty \le \lambda$, và là $-\infty$ trong trường hợp khác. Hàm $g$ liên tục khắp nơi, nên @thm:frdl-fenchel-rockafellar cho một nghiệm đối ngẫu và cho biết không có khe. Theo @cor:frdl-optimality, $\bar x$ và $\bar y$ tối ưu khi và chỉ khi $\bar y = b - A \bar x$ và $A^{\mathsf T} \bar y \in \lambda \, \partial \lVert \cdot \rVert_1 (\bar x)$. Theo tọa độ: $(A^{\mathsf T}(b - A \bar x))_i = \lambda \operatorname{sign} \bar x_i$ khi $\bar x_i \ne 0$, và $\lvert (A^{\mathsf T}(b - A \bar x))_i \rvert \le \lambda$ khi $\bar x_i = 0$. Nếu $x = 0$ là một nghiệm, thì có một nghiệm đối ngẫu, và các điều kiện buộc $\bar y = b$ và $\lVert A^{\mathsf T} b \rVert_\infty \le \lambda$. Ngược lại, nếu $\lVert A^{\mathsf T} b \rVert_\infty \le \lambda$, thì cặp $(0, b)$ thỏa mãn các điều kiện.
:::

::: solution exr:frdl-step-constant
Bài toán là trường hợp $f = \frac12 \lVert \cdot - b \rVert^2$, $g = \lambda \lVert \cdot \rVert_1$ và $A = D$ của @thm:frdl-fenchel-rockafellar. Vậy theo @cor:frdl-optimality, $u$ tối ưu khi và chỉ khi có một $p$ nào đó thỏa mãn @eq:frdl-opening-relations. Nghiệm là duy nhất, vì $P$ lồi ngặt. Cho $u$ là hằng với giá trị $c$. Khi đó $D u = 0$, và các hệ thức đòi hỏi một $p$ với $\lvert p_i \rvert \le \lambda$ và $D^{\mathsf T} p = b - u$. Ở đây $(D^{\mathsf T} p)_j = p_{j-1} - p_j$ với $p_0 = p_{2m} = 0$, nên tổng các tọa độ của $D^{\mathsf T} p$ bằng $0$. Vậy $c = h/2$, và khi đó $p_j = \sum_{i \le j} (c - b_i)$ là nghiệm duy nhất. Nó là $p_j = j h / 2$ với $j \le m$ và $p_j = (2m - j) h / 2$ với $j \ge m$. Tọa độ lớn nhất của nó là $p_m = m h / 2$. Vậy nghiệm là hằng khi và chỉ khi $\lambda \ge m h / 2$. Với $b = (0, 0, 3, 3)$, điều này có nghĩa là $\lambda \ge 3$.
:::

::: solution exr:frdl-infinite-gap
Tập $C$ lồi, vì nó là tập các $(x_1, x_2, u)$ với $u > 0$ và $x_2 \ge 1/u$, và $1/u$ lồi trên $(0, \infty)$. Nó đóng: tại một giới hạn của các điểm của $C$, ta vẫn có $u x_2 \ge 1$, và $u, x_2 \ge 0$, nên $u > 0$ và $x_2 > 0$. Vậy $F \in \Gamma_0(\mathbb{R}^2 \times \mathbb{R})$. Không điểm nào với $u = 0$ thuộc $C$, nên $p = v(0) = +\infty$. Với $u > 0$, các điểm $(t, 1/u, u)$ thuộc $C$ với mọi $t$, nên $v(u) = -\infty$. Với $u \le 0$, $v(u) = +\infty$. Với mỗi $y$, $F^*(0, y) \ge \sup_t (t + y) = +\infty$, nên $d = -\infty$. Điều này phù hợp với @prop:frdl-value-biconjugate: $v$ không có cận dưới afin nào, nên $v^* \equiv +\infty$ và $v^{**} \equiv -\infty$.
:::

::: solution exr:frdl-measure-multiplier
(a) Nếu $\min z = m > 0$, thì $\lVert w - z \rVert < m$ cho $w > 0$, nên $z \in \operatorname{int} K$. Nếu $B(z, r) \subseteq K$, thì $z - \frac r2 \ge 0$, nên $\min z \ge \frac r2 > 0$. (b) Một phần tử của $K^*$ là một phiếm hàm tuyến tính liên tục với $\langle z, y \rangle \ge 0$ với $z \ge 0$. Theo @thm:rmk-riesz, nó là phép lấy tích phân theo một độ đo Borel dương hữu hạn. (c) Ở đây $f(x) = x$ và $G(x)(t) = t - x$, một ánh xạ afin, nên nó $K$-lồi. Điểm $x_0 = 2$ là một điểm Slater, vì $-G(2)(t) = 2 - t \ge 1$. Giá trị là $p = 1$, vì $x \ge t$ với mọi $t \in [0, 1]$ có nghĩa là $x \ge 1$. Với một độ đo dương $\mu$,
$$ L(x, \mu) = x + \int_0^1 (t - x) \, d\mu(t) = x \big( 1 - \mu([0, 1]) \big) + \int_0^1 t \, d\mu(t) . $$
Vậy $\inf_x L(x, \mu) = \int t \, d\mu$ nếu $\mu$ có khối lượng $1$, và bằng $-\infty$ trong trường hợp khác. Với một độ đo xác suất, $\int t \, d\mu \le 1$, với đẳng thức khi và chỉ khi $\int (1 - t) \, d\mu = 0$, tức là $\mu([0, 1)) = 0$. Vậy nhân tử duy nhất là khối lượng điểm $\delta_1$, và $\langle G(1), \delta_1 \rangle = 0$. Không nhân tử nào có mật độ.
:::

::: solution exr:frdl-tv-compute
Chương trình dừng sau $66$, $71$ và $77$ bước với $\lambda = \frac12$, $1$ và $2$. Các giá trị là $5$, $\frac{26}{3}$ và $\frac{57}{4}$. Với $\lambda = 1$, kết quả in ra gợi ý $u = (\frac53, \frac53, \frac53, \frac{14}{3}, \frac{14}{3}, \frac{14}{3}, 1, 1)$ và $p = (\frac23, \frac13, 1, \frac23, -\frac23, -1, -1)$. Kiểm tra các hệ thức. Với $(D^{\mathsf T} p)_j = p_{j-1} - p_j$ và $p_0 = p_8 = 0$,
$$ D^{\mathsf T} p = \Big( {-\frac23}, \frac13, -\frac23, \frac13, \frac43, \frac13, 0, -1 \Big) , \qquad b - D^{\mathsf T} p = u . $$
Mọi $\lvert p_i \rvert \le 1$. Các hiệu là $D u = (0, 0, 3, 0, 0, -\frac{11}{3}, 0)$, và $p_3 = 1$, $p_6 = -1$ có cùng dấu với hai bước nhảy. Vậy $u$ và $p$ tối ưu. Để kiểm tra lại, $P(u) = 2 + \frac{20}{3}$ và $Q(p) = \frac12 (93 - \frac{681}{9})$, cả hai đều bằng $\frac{26}{3}$.
:::

::: solution exr:frdl-least-norm
Lấy $f = \frac12 \lVert \cdot \rVert^2$ trên $\mathbb{R}^n$ và $g = \iota_{\{ b \}}$ trên $\mathbb{R}^m$. Khi đó $f^* = \frac12 \lVert \cdot \rVert^2$ và $g^*(z) = \langle b, z \rangle$, nên bài toán đối ngẫu là cực đại hóa $\langle b, y \rangle - \frac12 \lVert A^{\mathsf T} y \rVert^2$. Gradient của nó triệt tiêu tại $\bar y = (A A^{\mathsf T})^{-1} b$, trong đó $A A^{\mathsf T}$ khả nghịch vì $A$ có hạng $m$. Giá trị đối ngẫu tại đó là $\frac12 \langle b, (A A^{\mathsf T})^{-1} b \rangle$. Điểm $\bar x = A^{\mathsf T} \bar y$ thỏa mãn $A \bar x = b$, và $\frac12 \lVert \bar x \rVert^2 = \frac12 \langle \bar y, A A^{\mathsf T} \bar y \rangle$ là cùng một số đó. Theo đối ngẫu yếu, cả hai điểm đều tối ưu, và $\bar x$ là nghiệm duy nhất, vì $f$ lồi ngặt. Với $A = (1 \ \ 1)$ và $b = 2$, ta được $A A^{\mathsf T} = 2$, $\bar y = 1$ và $\bar x = (1, 1)$.
:::

::: solution exr:frdl-von-neumann
Các đơn hình là compact và lồi trong $\mathbb{R}^m$ và $\mathbb{R}^n$. Hàm $x^{\mathsf T} M y$ liên tục và tuyến tính theo mỗi biến, nên nó tựa lồi và nửa liên tục dưới theo $x$, và tựa lõm và nửa liên tục trên theo $y$. @thm:frdl-sion cho $\min_x \sup_y = \sup_y \min_x$. Hàm $y \mapsto \min_x x^{\mathsf T} M y = \min_i (M y)_i$ liên tục, nên supremum của nó trên tập compact $\Delta_n$ đạt được tại một $\bar y$ nào đó. Cho $\bar x$ cực tiểu hóa $\max_y x^{\mathsf T} M y$, và cho $v$ là giá trị chung. Khi đó $v = \min_x x^{\mathsf T} M \bar y \le \bar x^{\mathsf T} M \bar y \le \max_y \bar x^{\mathsf T} M y = v$. Vậy tất cả bằng nhau, và $(\bar x, \bar y)$ là một điểm yên ngựa.
:::

::: solution exr:frdl-two-constraints
Tập chấp nhận được sau khi làm nhiễu là khoảng $[1 - u_1, 3 + u_2]$. Nó khác rỗng khi và chỉ khi $u_1 + u_2 \ge -2$. Trên nửa mặt phẳng này, $v(u)$ là bình phương của khoảng cách từ $0$ đến khoảng đó:
$$ v(u_1, u_2) = \big( \max(1 - u_1, \ -3 - u_2, \ 0) \big)^2 , $$
và $v = +\infty$ bên ngoài nửa mặt phẳng. Gần $0$ ta có $v(u) = (1 - u_1)^2$. Hàm $v$ lồi (@sec:frdl-perturbation) và khả vi tại điểm trong $0$ của miền hữu hiệu của nó, nên $\partial v(0) = \{ \nabla v(0) \} = \{ (-2, 0) \}$. Bây giờ lấy $G(x) = (1 - x, x - 3)$ và $K = [0, \infty)^2$. Khi đó $\inf_x L(x, y) = y_1 - 3 y_2 - \frac14 (y_1 - y_2)^2$, tại $x = (y_1 - y_2)/2$. Giá trị lớn nhất của nó trên $y \ge 0$ là $1 = p$, tại $\bar y = (2, 0)$. Vậy nhân tử là $-\nabla v(0)$, như trong chứng minh của @thm:frdl-lagrange. Ràng buộc không tích cực $x \le 3$ có nhân tử $0$.
:::

::: solution exr:frdl-two-subspaces
(a) Hàm $f + g$ là $\iota_{M \cap N}$, và hàm liên hợp của nó là $\sigma_{M \cap N} = \iota_{(M \cap N)^\perp}$. Ngoài ra $f^* = \iota_{M^\perp}$ và $g^* = \iota_{N^\perp}$. Tích chập infimum $(f^* \mathbin{\square} g^*)(z)$ bằng $0$ khi $z$ tách được thành $a + b$ với $a \in M^\perp$ và $b \in N^\perp$, và bằng $+\infty$ trong trường hợp khác. Vậy nó là $\iota_{M^\perp + N^\perp}$. Phần bù trực giao của $M^\perp + N^\perp$ là $M^{\perp\perp} \cap N^{\perp\perp} = M \cap N$. Vậy $(M \cap N)^\perp$ là bao đóng của $M^\perp + N^\perp$. Hai hàm liên hợp bằng nhau khi và chỉ khi $M^\perp + N^\perp$ đóng. (b) Ở đây $\operatorname{dom} f - \operatorname{dom} g = M - N = M + N$, và nón sinh bởi nó là $M + N$. Nếu $M + N$ đóng, @thm:frdl-attouch-brezis cho $(f + g)^* = f^* \mathbin{\square} g^*$. Theo (a), khi đó $M^\perp + N^\perp$ đóng. (c) Trong ví dụ đó, $M + N$ trù mật và không đóng, và công thức không đúng. Theo (a), $M^\perp + N^\perp$ cũng không đóng, như ví dụ cho thấy trực tiếp.
:::

::: solution exr:frdl-open-mapping
Cho $\Phi(x) = \{ T x \}$. Đồ thị của nó là đồ thị của $T$, một không gian con đóng của $X \times Y$, vì $T$ liên tục. Vậy đồ thị lồi và đóng. Miền giá trị là $Y$, và mọi điểm của $Y$ đều thuộc phần trong đại số của $Y$. Cho $U \subseteq X$ mở và $x_0 \in U$, và lấy $\delta > 0$ với $B(x_0, \delta) \subseteq U$. Theo @thm:frdl-robinson-ursescu với $y_0 = T x_0$, điểm $T x_0$ là một điểm trong của $T(B(x_0, \delta)) \subseteq T(U)$. Vậy $T(U)$ mở.
:::

::: solution exr:frdl-kantorovich-distance
Mỗi $\varphi$ với $\lvert \varphi(s) - \varphi(t) \rvert \le d(s, t)$ cho cặp chấp nhận được $(\varphi, -\varphi)$. Vậy vế phải của khẳng định không vượt quá vế phải của @eq:frdl-kantorovich. Ngược lại, cho $(\varphi, \psi)$ là một cặp chấp nhận được, và cho $\tilde \psi(t) = \min_s \big( d(s, t) - \varphi(s) \big)$. Hàm này liên tục, và $\tilde \psi \ge \psi$ theo tính chấp nhận được. Bất đẳng thức tam giác cho $\tilde \psi(t) \le \tilde \psi(t') + d(t, t')$, nên $\tilde \psi$ là $1$-Lipschitz. Lựa chọn $s = t$ cho $\tilde \psi(t) \le -\varphi(t)$, nên $-\tilde \psi \ge \varphi$. Cặp $(-\tilde \psi, \tilde \psi)$ chấp nhận được, vì $\tilde \psi(t) - \tilde \psi(s) \le d(s, t)$. Giá trị của nó không nhỏ hơn giá trị của $(\varphi, \psi)$. Vậy hai supremum bằng nhau, với $\varphi = -\tilde \psi$. Trong ví dụ ba điểm, $\varphi(s) = -s$ là $1$-Lipschitz, và $\int \varphi \, d\mu - \int \varphi \, d\nu = -\frac23 + \frac43 = \frac23$.
:::

::: solution exr:frdl-sion-semicontinuity
Với $y < \frac12$, $f(\cdot, y)$ bằng $0$ tại $x = 0$ và bằng $1$ ở các điểm khác. Với $y \ge \frac12$, nó bằng $0$ tại $x = 1$ và bằng $1$ ở các điểm khác. Mỗi hàm này nửa liên tục dưới, và các tập mức dưới của nó là $\emptyset$, một điểm hoặc $[0, 1]$, nên nó tựa lồi. Với $0 < x < 1$, $f(x, \cdot) \equiv 1$. Hàm $f(0, \cdot)$ bằng $0$ trên $[0, \frac12)$ và bằng $1$ trên $[\frac12, 1]$. Nó đơn điệu, nên nó tựa lõm, và nó nửa liên tục trên. Hàm $f(1, \cdot)$ bằng $1$ trên $[0, \frac12)$ và bằng $0$ trên $[\frac12, 1]$. Nó đơn điệu, nhưng nó không nửa liên tục trên tại $\frac12$. Đó là giả thiết duy nhất không đúng. Với mỗi $x$, có một $y$ cho $f(x, y) = 1$, nên $\min_x \sup_y f = 1$. Với mỗi $y$, có một $x$ cho $f(x, y) = 0$, nên $\sup_y \min_x f = 0$.
:::

::: solution exr:frdl-fan
Hàm $\sup_y f(\cdot, y)$ nửa liên tục dưới, nên giá trị nhỏ nhất $\beta$ của nó trên $X$ tồn tại trong $(-\infty, +\infty]$. Cho $\alpha = \sup_y \min_x f$. Ta luôn có $\alpha \le \beta$. Giả sử $\alpha < c < \beta$ với một số thực $c$.

Một họ hữu hạn. Các tập $U_y = \{ x : f(x, y) > c \}$ là mở và phủ $X$. Lấy $y_1, \ldots, y_n$ với $U_{y_1} \cup \dots \cup U_{y_n} = X$. Hàm $\max_i f(x, y_i) - c$ nửa liên tục dưới và dương, nên nó có một giá trị nhỏ nhất dương $\delta$ trên $X$.

Tách. Cho $S$ là tập các $z \in \mathbb{R}^n$ sao cho có một $x$ với $f(x, y_i) \le z_i$ với mọi $i$. Tính kiểu lồi theo $x$ làm cho $S$ lồi. Tập lồi mở $O = \{ w : w_i < c + \delta \text{ với mọi } i \}$ không gặp $S$, theo cách chọn $\delta$. Theo @thm:csep-separation, có một $\lambda \ne 0$ với $\langle \lambda, w \rangle \le \langle \lambda, z \rangle$ với $w \in O$ và $z \in S$. Vì $O$ chứa các điểm có một tọa độ tiến tới $-\infty$, mỗi $\lambda_i \ge 0$, và ta nhân với một hằng số để $\sum_i \lambda_i = 1$. Cho $w$ tiến tới $(c + \delta, \ldots, c + \delta)$, và lấy $z_i = f(x, y_i)$: khi đó $\sum_i \lambda_i f(x, y_i) \ge c + \delta$ với mọi $x$.

Tính kiểu lõm. Bằng quy nạp theo $n$, có một $y_0$ với $f(x, y_0) \ge \sum_i \lambda_i f(x, y_i)$ với mọi $x$. Nếu $\lambda_n = 1$, lấy $y_0 = y_n$. Nếu không, kết hợp $y_1, \ldots, y_{n-1}$ với các trọng số $\lambda_i / (1 - \lambda_n)$ thành một điểm, rồi kết hợp điểm đó với $y_n$. Khi đó $\min_x f(x, y_0) \ge c + \delta > \alpha$, và điều này là không thể. Vậy $\alpha = \beta$. Chứng minh không dùng tính Hausdorff mà Fan giả thiết.
:::

::: solution exr:frdl-lean
Với mỗi $y$ và $x$, số hạng với $u = 0$ cho thấy $-F(x, 0)$ không vượt quá supremum $S(y)$. Phép lấy số đối đảo ngược thứ tự trong `EReal`, nên $-S(y) \le F(x, 0)$. Tệp dưới đây đã được kiểm tra với Lean 4.36.0 và Mathlib của thư viện này.

```lean
import Mathlib

open scoped InnerProductSpace

variable {X U : Type*} [NormedAddCommGroup U] [InnerProductSpace ℝ U]

theorem weak_duality (F : X → U → EReal) :
    (⨆ y : U, -(⨆ x, ⨆ u, ((⟪u, y⟫_ℝ : ℝ) : EReal) - F x u)) ≤ ⨅ x, F x 0 := by
  refine iSup_le fun y => le_iInf fun x => ?_
  have h : ((⟪(0 : U), y⟫_ℝ : ℝ) : EReal) - F x 0 ≤
      ⨆ x, ⨆ u, ((⟪u, y⟫_ℝ : ℝ) : EReal) - F x u :=
    le_iSup₂_of_le x (0 : U) le_rfl
  rw [inner_zero_left, EReal.coe_zero, zero_sub] at h
  have h' := EReal.neg_le_neg_iff.mpr h
  rwa [neg_neg] at h'
```
:::
