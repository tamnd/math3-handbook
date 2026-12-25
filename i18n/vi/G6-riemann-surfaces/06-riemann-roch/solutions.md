---
title: "Lời giải"
source: content/G6-riemann-surfaces/06-riemann-roch/solutions.md
source_hash: "a68992ee"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rroc-examples
1. Phần dôi là $l(n [0]) - n$, bằng $1$ với $n = 0$ và bằng $0$ với $n \geq 1$. Ngoài ra $l(-n [0])$ bằng $1$ với $n = 0$ và bằng $0$ với $n \geq 1$. Điều này khớp với định lý khi $K = 0$.
2. Cho $f \in L(Q_0 + Q_1)$ và $h = (x - x(Q_0))(x - x(Q_1))$. Các thừa số có không điểm cấp $2$ tại $Q_0$ và $Q_1$. Vậy $f h$ chỉ có một cực điểm tại $\infty$, với cấp nhiều nhất $4$, và có không điểm tại $Q_0$ và $Q_1$. Theo bảng, $fh = a + b x + c x^2$. Đa thức này có các nghiệm $x(Q_0)$ và $x(Q_1)$, nên $f h = c h$ và $f = c$.
3. Cả hai. Có $1 + 1 + 1 = 3$ hằng số, và chỉ còn lại các hàm hằng, nên các phương trình khử đi $2$.
:::

::: answer chk:rroc-inequality
1. Theo @eq:rroc-inequality-rank, $r = 4 - (l(n \infty) - n + 1)$. Điều này cho $2, 3, 3, 4, 4$.
2. Theo @eq:rroc-inequality-rank, $r(D) = \deg D + 1 + g - l(D)$. Vậy $r(0) = g$ và $r(p) = 1 + 1 + g - 1 = g + 1$.
3. Không gian $W(2 [0])$ được sinh bởi $dz/z^2$ và $dz/z^3$. Dạng $dz/z$ bị loại, vì thặng dư của nó tại $0$ bằng $1$. Số chiều là $2 = \deg D + g$.
:::

::: answer chk:rroc-laurent-tails
1. Theo @prop:divl-sphere-spaces và @thm:divl-dimension-bound, $l(D) = \deg D + 1$ khi $\deg D \geq -1$. Dạng thứ nhất với $g = 0$ cho $h^1(D) = l(D) - \deg D - 1 = 0$.
2. Phép ghép cặp với $dz$ bằng $\operatorname{Res}_0 (dz/z) = 1 \neq 0$, nên lớp trong $H^1(0)$ khác $0$. Họ này nằm trong $\mathcal{R}([0])$, nên lớp của nó trong $H^1([0])$ bằng $0$.
3. Ánh xạ $H^1(D) \to H^1(E)$ là toàn ánh, nên $h^1(E) = 0$. Giờ hãy dùng @eq:rroc-invariant.
:::

::: answer chk:rroc-serre-duality
1. Ta có $l(-p) = 0$, nên $h^1(-p) = -(-1 + 1 - g) = g$. Theo đối ngẫu, $l(K + p) = g$. Vậy $\Omega(-p)$ có số chiều $g$ và bằng $\Omega(X)$: không có vi phân nào có đúng một cực điểm đơn và không có cực điểm nào khác. Điều này cũng suy ra từ định lý thặng dư.
2. Ta có $\deg(K - D) = 0$, nên $l(K - D)$ bằng $1$ nếu $K - D$ là ước chính và bằng $0$ trong trường hợp ngược lại. Định lý cho $l(D) = g - 1 + l(K - D)$.
3. Ở đây $K = 0$. Theo @prop:divl-torus-spaces, $l(D) = 0$ và $l(-D) = 0$, vì $D$ và $-D$ không phải ước chính. Vế phải là $0 + 1 - 1 = 0$.
:::

::: answer chk:rroc-consequences
1. Các bậc là $2g$ và $2g - 1$, cả hai đều lớn hơn $2g - 2$. Vậy $l(K + p + q) = g + 1$ và $l(K + p) = l(K + q) = g$. Do đó $\Omega(-p) = \Omega(-q) = \Omega(X)$, và $\Omega(-p - q)$ chứa một vi phân không thuộc $\Omega(X)$. Vi phân này có một cực điểm tại $p$ hoặc tại $q$, và theo định lý thặng dư, nó có cực điểm tại cả hai.
2. Với $d < 0$ giá trị đó là $0$, và với $d \geq 3$ nó là $d - 1$. Với $d = 0$ xuất hiện các giá trị $0$ và $1$, với $d = 1$ cũng vậy, và với $d = 2$ xuất hiện các giá trị $1$ và $2$.
3. Theo định lý Riemann-Roch, $l(K - D) = l(D) - 3 + g \geq 1$. Vậy định lý Clifford áp dụng được và cho $l(D) \leq 2$. Do đó $l(D) = 2$.
:::

::: answer chk:rroc-weierstrass
1. Các số $0, 3, 4, 6, 7, 8, \dots$ đạt được. Các khoảng trống là $1, 2, 5$, nên $g = 3$, và trọng số là $8 - 6 = 2$.
2. Theo @prop:rroc-gaps, $2g - 1$ là một khoảng trống khi và chỉ khi có một $\omega \in \Omega(X)$ có cấp $2g - 2$ tại $p$. Vì $\deg \omega = 2g - 2$, điều này có nghĩa là $\operatorname{div} \omega = (2g - 2) p$.
3. Ta có $g = 3$, nên có $8$ điểm: $\infty$ và bảy điểm với $y = 0$. Mỗi điểm có trọng số $3 \cdot 2/2 = 3$. Tổng là $24 = 3^3 - 3$.
:::

## Bài tập

::: solution exr:rroc-sphere-spaces
Ở đây $g = 0$ và $\deg K = -2$. Khi $\deg D \geq -1$, ta có $\deg(K - D) \leq -1$, nên $l(K - D) = 0$ và $l(D) = \deg D + 1 \geq 0$. Khi $\deg D \leq -1$, ta có $l(D) = 0$. Trong cả hai trường hợp, $l(D) = \max(0, \deg D + 1)$.
:::

::: solution exr:rroc-torus-terms
Vi phân $dz$ không có không điểm và không có cực điểm, nên $K = 0$ và $l(K) = 1$. Theo @eq:rroc-serre-dimension, $h^1(D) = l(-D)$. Vậy $h^1(0) = l(0) = 1$, $h^1([0]) = l(-[0]) = 0$ và $h^1(-[0]) = l([0]) = 1$.
:::

::: solution exr:rroc-sphere-gaps
Các hàm $(z - a)^{-k}$ với $0 \leq k \leq n$ nằm trong $L(n [a])$. Chúng có các cấp khác nhau tại $a$, nên chúng độc lập. Vì $l(n [a]) = n + 1$, chúng lập thành một cơ sở. Với mỗi $n \geq 1$, hàm $(z - a)^{-n}$ có cực điểm cấp đúng bằng $n$ tại $a$ và không có cực điểm nào khác. Vậy $n$ không phải khoảng trống.
:::

::: solution exr:rroc-h1-sphere
1. Với $K = -2 \infty$, ta có $h^1(n \infty) = l((-2 - n) \infty) = \max(0, -1 - n)$. Giá trị này bằng $0$ với $n \geq -1$, và bằng $1, 2, 3, \dots$ với $n = -2, -3, -4, \dots$.
2. Không gian $\Omega(-3 [0])$ gồm các vi phân chỉ có thể có cực điểm tại $0$, với cấp nhiều nhất $3$. Với $w = 1/z$, ta có $dz/z^m = -w^{m - 2} \, dw$, chỉnh hình tại $\infty$ đúng khi $m \geq 2$. Vậy một cơ sở là $dz/z^2$, $dz/z^3$, khớp với $h^1(-3 [0]) = 2$. Cho $r$ và $s$ là các họ có mầm $z$ và $z^2$ tại $0$ và bằng $0$ ở những nơi khác. Khi đó $\langle r, dz/z^2 \rangle = 1$, $\langle r, dz/z^3 \rangle = 0$, $\langle s, dz/z^2 \rangle = 0$ và $\langle s, dz/z^3 \rangle = 1$. Vậy $r$ và $s$ biểu diễn cơ sở đối ngẫu.
:::

::: solution exr:rroc-base-points
1. Nếu $\deg D > 2g - 2$ thì $\deg(K - D) < 0$, nên $l(K - D) = 0$.
2. Theo phần 1, $l(D) = g \geq 1$. Điểm $p$ là một điểm cơ sở khi và chỉ khi $l(D - p) = g$. Vì $\deg(D - p) = 2g - 2$, định lý cho $l(D - p) = g - 1 + l(K - D + p)$, trong đó $K - D + p$ có bậc $0$. Vậy $l(D - p) = g$ khi và chỉ khi $K - D + p$ là ước chính, nghĩa là $D \sim K + p$.
3. Ước $K + p$ có bậc $2g - 1$ và có điểm cơ sở $p$.
:::

::: solution exr:rroc-genus-one-degree-two
1. Theo @prop:rroc-large-degree, $l(p + q) = 2$, nên $L(p + q)$ chứa một hàm khác hằng $f$. Các cực điểm của nó bị chặn bởi $p + q$. Nếu nó chỉ có một cực điểm, cấp $1$, thì $g = 0$ theo @cor:brc-simple-pole. Vậy ước các cực điểm là $p + q$, và $f$ có bậc $2$.
2. Theo công thức Riemann-Hurwitz, $0 = 2 \cdot (-2) + b$. Mỗi điểm phân nhánh có bội $2$, nên có $b = 4$ điểm như vậy. Trên một xuyến với $p = q = 0$, hàm đó là $a \wp + c$ với $a \neq 0$, và các điểm phân nhánh là bốn điểm có cấp nhiều nhất $2$.
:::

::: solution exr:rroc-degree-one
Các hàm $1, f, f^2, \dots, f^n$ nằm trong $L(np)$, và các cấp của chúng tại $p$ khác nhau. Vậy $l(np) \geq n + 1$. Với $n > 2g - 2$, @prop:rroc-large-degree cho $l(np) = n + 1 - g$. Vậy $g \leq 0$, và $g = 0$. Chứng minh của @prop:rroc-large-degree không dùng @cor:brc-simple-pole cho phần 1.
:::

::: solution exr:rroc-gaps-seven
1. Các cấp cực điểm của $x$ và $y$ là $2$ và $7$. Theo @prop:divl-hyperelliptic-basis, các cấp cực điểm là $0, 2, 4, 6, 7, 8, \dots$, nên các khoảng trống là $1, 3, 5$. Trọng số là $9 - 6 = 3$.
2. Vi phân $dx/y$ có ước $4 \infty$, vì tại $\infty$, $dx$ có cấp $-3$ và $y$ có cấp $-7$. Vậy $x^2 \, dx/y$, $x \, dx/y$ và $dx/y$ có cấp lần lượt $0$, $2$ và $4$ tại $\infty$.
3. Điểm $(1, 0)$ là một điểm phân nhánh của $x$, nên các khoảng trống của nó là $1, 3, 5$. Điểm $(0, i)$ thì không, nên nó không phải điểm Weierstrass, và các khoảng trống của nó là $1, 2, 3$.
:::

::: solution exr:rroc-genus-two-pairs
1. Với $D = p + q$, định lý cho $l(D) = 1 + l(K - D)$, với $\deg(K - D) = 0$. Vậy $l(D) = 2$ nếu $K - D$ là ước chính, nghĩa là nếu $D$ là một ước chính tắc, và $l(D) = 1$ trong trường hợp ngược lại.
2. Các ước chính tắc hữu hiệu là các phần tử của $|2 \infty|$. Theo @ex:divl-genus-two-map, chúng là các thớ $P + \sigma(P)$ của $x$, với $\sigma(x, y) = (x, -y)$. Vậy $q = \sigma(p)$, và trường hợp $p = q$ xảy ra đúng tại $\infty$ và tại năm điểm với $y = 0$.
:::

::: solution exr:rroc-torus-principal-parts
1. Không gian $\Omega(\mathbb{C}/\Lambda)$ được sinh bởi $dz$. Theo @cor:rroc-mittag-leffler, điều kiện là $\sum_i \operatorname{Res}_{a_i}(c_i \, dz/(z - a_i)) = \sum_i c_i = 0$.
2. Tại $0$, ta có $\wp' = -2 z^{-3} + O(z)$ và $\wp = z^{-2} + O(z^2)$, nên thương là $-2/z + O(z)$. Phần chính là $-2/z$. Mẫu số có các không điểm khác tại $\pm a$. Chúng khác nhau, và là không điểm đơn, vì mẫu số có bậc $2$. Tại $a$, tử số bằng $2 \wp'(a) \neq 0$ và mẫu số là $\wp'(a)(z - a) + \cdots$, nên phần chính là $2/(z - a)$. Tại $-a$, tử số bằng $\wp'(-a) + \wp'(a) = 0$, nên không có cực điểm. Tổng các hệ số bằng $0$.
:::

::: solution exr:rroc-exact-sequence
1. Ánh xạ thứ nhất là phép bao hàm. Ánh xạ thứ hai gửi $f$ tới lớp của nó. Ánh xạ thứ ba gửi lớp của $r$ tới lớp của nó trong $H^1(D)$, và ánh xạ này được xác định tốt vì $\mathcal{R}(D)$ được gửi tới $0$. Ánh xạ cuối là ánh xạ tự nhiên. *Tại $L(E)$:* phần tử $f \in L(E)$ có lớp $0$ đúng khi $f \in \mathcal{R}(D) \cap \mathcal{M}(X) = L(D)$. *Tại $\mathcal{R}(E)/\mathcal{R}(D)$:* phần tử $r \in \mathcal{R}(E)$ được gửi tới $0$ đúng khi $r = s + f$ với $s \in \mathcal{R}(D)$ và $f \in \mathcal{M}(X)$. Khi đó $f = r - s \in L(E)$, nên $r$ và $f$ có cùng lớp. Ngược lại, các lớp của $f \in L(E)$ được gửi tới $0$. *Tại $H^1(D)$:* lớp của $r$ được gửi tới $0$ trong $H^1(E)$ đúng khi $r = s + f$ với $s \in \mathcal{R}(E)$, nghĩa là khi nó là lớp của một phần tử của $\mathcal{R}(E)$. *Tại $H^1(E)$:* mỗi $r \in \mathcal{R}$ có một lớp trong $H^1(D)$, nên ánh xạ là toàn ánh.
2. Không gian thứ ba có số chiều $\deg E - \deg D$. Nếu một trong hai số $h^1(D)$, $h^1(E)$ hữu hạn thì mọi không gian đều hữu hạn chiều, và tổng đan dấu của các số chiều bằng $0$:
$$ l(D) - l(E) + (\deg E - \deg D) - h^1(D) + h^1(E) = 0 . $$
Vậy $l - h^1 - \deg$ có cùng giá trị tại $D$ và $E$. Bắt đầu tại $0$, nơi giá trị đó là $1 - g$, đi lên tới $\max(D, 0)$, rồi đi xuống tới $D$.
:::

::: solution exr:rroc-period-proof
1. Lấy $\sigma = \theta_2 \in \Omega(X) \subseteq W(D)$. Khi đó $\tilde\sigma$ và $\theta_2$ sai khác một dạng khớp. Vì $\beta$ đóng nên $\int_X \tilde\sigma \wedge \beta = \int_X \theta_2 \wedge \beta$. Vì $\theta_2 \wedge \theta_1 = 0$, điều này cho $0 = \int_X \theta_2 \wedge \bar\theta_2$. Với $\theta_2 = h \, dz$, dạng này là $-2i |h|^2 \, dx \wedge dy$, nên $\theta_2 = 0$.
2. Cho $X_\varepsilon$ là $X$ bỏ đi các đĩa nhỏ $|z_i| < \varepsilon$, trên đó $\tilde\sigma = 0$. Trên $X_\varepsilon$, ta có $\sigma \wedge \theta = 0$, vì cả hai đều có kiểu $(1, 0)$. Vậy $\tilde\sigma \wedge \theta = - \sum_i d(\chi_i G_i \theta)$. Các đường tròn chạy cùng chiều kim đồng hồ trong $\partial X_\varepsilon$, nên định lý Stokes cho $\int_X \tilde\sigma \wedge \theta = + \sum_i \int_{|z_i| = \varepsilon} G_i \theta = 2 \pi i \sum_i \operatorname{Res}_{p_i}(G_i \theta)$, với các đường tròn ngược chiều kim đồng hồ.
3. Dạng song tuyến tính $([\alpha], [\beta]) \mapsto \int_X \alpha \wedge \beta$ trên $H^1(X; \mathbb{C})$ không suy biến: với một vi phân điều hòa $\alpha \neq 0$, dạng $\beta = \star \bar\alpha$ đóng và $\int_X \alpha \wedge \star \bar\alpha > 0$. Vậy đối chiều của ảnh của $W(D)$ bằng số chiều của không gian các lớp $[\beta]$ với $\int_X \tilde\sigma \wedge \beta = 0$ với mọi $\sigma \in W(D)$. Theo @thm:hodg-dimension, ta có thể lấy $\beta = \theta_1 + \bar\theta_2$, và theo phần 1, $\beta = \theta$ chỉnh hình. Cho $D = \sum n_i p_i$. Với $\sigma = \sigma_{i, m}$, $1 \leq m \leq n_i$, nguyên hàm là $G_i = - z_i^{-m}/m$ cộng một hàm chỉnh hình gần $p_i$, và nó chỉnh hình gần các điểm khác. Vậy theo phần 2, điều kiện nói rằng hệ số của $z_i^{m - 1}$ trong $\theta$ bằng $0$ với $1 \leq m \leq n_i$. Với mọi $i$ và $m$, điều này có nghĩa là $\theta \in \Omega(D)$. Vậy $2g - r(D) = \dim \Omega(D) = l(K - D)$, và @eq:rroc-inequality-rank trở thành định lý.
:::

::: solution exr:rroc-genus-two-equation
1. Các khoảng trống tại $p$ là $1$ và $3$ theo @prop:rroc-genus-two. Vậy có các hàm $x$ và $y$ với cực điểm cấp $2$ và $5$ tại $p$ và không có cực điểm nào khác. Theo @prop:rroc-large-degree, $l(10 p) = 9$. Mười hàm $1, x, x^2, x^3, x^4, x^5, y, xy, x^2 y, y^2$ nằm trong $L(10p)$. Các cấp cực điểm của chúng là $0, 2, 4, 6, 8, 10, 5, 7, 9, 10$. Vậy có một hệ thức không tầm thường, và vì chỉ có $x^5$ và $y^2$ có cùng cấp, cả hai đều xuất hiện trong hệ thức. Sau khi chia, ta được $y^2 + q(x) \, y = k(x)$ với $\deg q \leq 2$ và $\deg k = 5$. Thay $y$ bằng $y + \frac{1}{2} q(x)$, hàm này vẫn có cực điểm cấp $5$. Khi đó $y^2 = h(x)$ với $h = k + \frac{1}{4} q^2$ bậc $5$.
2. Giả sử $h = (x - a)^2 k_1(x)$, và đặt $w = y/(x - a)$. Khi đó $w^2 = k_1(x)$ với $\deg k_1 = 3$, nên $w$ chỉ có một cực điểm tại $p$, cấp $3$. Nhưng $3$ là một khoảng trống.
3. Cho $Y$ là mặt compact của $y^2 = h(x)$. Ánh xạ $q \mapsto (x(q), y(q))$ chỉnh hình từ $X \setminus \{ p \}$ vào đường cong afin, vì tại mỗi điểm của đường cong này, $x$ hoặc $y$ là một bản đồ. Khi $q \to p$, ta có $x(q) \to \infty$, nên ánh xạ mở rộng liên tục với $p \mapsto \infty$, và theo định lý Riemann về điểm kỳ dị bỏ được, ánh xạ mở rộng $\Phi \colon X \to Y$ là chỉnh hình. Hàm $x$ trên $X$ bằng $x_Y \circ \Phi$, với $x_Y$ là hàm trên $Y$. Cả hai đều có bậc $2$, và bậc thì nhân với nhau. Vậy $\Phi$ có bậc $1$, và nó là song chỉnh hình.
:::

::: solution exr:rroc-clifford-cases
1. Nếu $l(D) = 0$ thì không có gì phải chứng minh. Nếu $l(D) > 0$ và $l(K - D) > 0$, hãy dùng @prop:rroc-clifford. Nếu $l(K - D) = 0$ thì $l(D) = \deg D + 1 - g$. Số này nhiều nhất bằng $\frac{1}{2} \deg D + 1$, vì $\deg D \leq 2g$.
2. Theo @prop:rroc-hyperelliptic-weierstrass, các số từ $0$ đến $2k \leq 2g - 2$ không phải khoảng trống là $0, 2, \dots, 2k$. Có $k + 1$ số như vậy.
3. Nếu $X$ siêu eliptic, cho $f$ là một ánh xạ chỉnh hình bậc $2$ vào $\mathbb{P}^1$ và $D$ là ước các cực điểm của nó. Khi đó $1, f \in L(D)$, nên $l(D) \geq 2$, và $l(D) = 2$ theo phần 1. Ngược lại, cho $\deg D = 2$ và $l(D) = 2$. Với một phần tử khác không $h \in L(D)$, ước $E = \operatorname{div} h + D$ hữu hiệu, có bậc $2$ và $l(E) = 2$. Một hàm khác hằng $f \in L(E)$ có nhiều nhất hai cực điểm, tính cả bội. Nó không có đúng một cực điểm, vì $g \neq 0$. Vậy bậc của nó là $2$.
4. Trên một mặt siêu eliptic giống $3$, có các điểm Weierstrass trọng số $3$, với các khoảng trống $1, 3, 5$. Trên một đường bậc bốn phẳng trơn, mỗi điểm có các khoảng trống $1, 2, m + 1$ theo @eq:rroc-quartic-weight.
:::

::: solution exr:rroc-weil
1. Nếu $\varphi_1$ và $\varphi_2$ bằng $0$ trên $\mathcal{R}(D_1)$ và $\mathcal{R}(D_2)$ thì cả hai đều bằng $0$ trên $\mathcal{R}(\min(D_1, D_2))$, và tổng của chúng cũng vậy. Nếu $\varphi = 0$ trên $\mathcal{R}(D)$ và $f \in L(A)$ thì $f \varphi = 0$ trên $\mathcal{R}(D - A)$, và $f \varphi = 0$ trên $\mathcal{M}(X)$. Vậy $\mathcal{W}$ là một không gian vectơ trên $\mathcal{M}(X)$. Nó khác $0$: khi $\deg D < \min(0, g - 1)$, dạng thứ nhất cho $h^1(D) = - \deg D - 1 + g > 0$. Với hai phần tử khác không, chọn $D$ sao cho cả hai đều bằng $0$ trên $\mathcal{R}(D)$. Theo @lem:rroc-functionals, chúng phụ thuộc.
2. Với $f \in L(D)$, phiếm hàm $f \varphi$ bằng $0$ trên $\mathcal{R}(D - D) = \mathcal{R}(0)$, nên nó là một phiếm hàm trên $H^1(0)$. Nếu $f \neq 0$ thì $f \varphi \neq 0$, vì mọi họ đều có dạng $f r$ với một $r$ nào đó. Vậy $f \mapsto f \varphi$ là đơn ánh, và $l(D) \leq h^1(0) = g$. Theo dạng thứ nhất, $\deg D \leq l(D) - 1 + g \leq 2g - 1$.
3. Ta có $\mathcal{R}(D) + \mathcal{R}(E) = \mathcal{R}(\max(D, E))$, như ta thấy tại từng điểm. Vậy cùng với $D$ và $E$, ước $\max(D, E)$ cũng thuộc tập đó. Theo phần 2, các bậc bị chặn. Cho $W$ là một phần tử có bậc lớn nhất. Với mọi phần tử khác $E$, ước $\max(W, E) \geq W$ không có bậc lớn hơn, nên nó bằng $W$, và $E \leq W$. Ngược lại, $\varphi = 0$ trên $\mathcal{R}(E)$ với mỗi $E \leq W$. Giờ $f \varphi = 0$ trên $\mathcal{R}(E)$ khi và chỉ khi $\varphi = 0$ trên $f \mathcal{R}(E) = \mathcal{R}(E - \operatorname{div} f)$, nghĩa là $E - \operatorname{div} f \leq W$. Vậy $\operatorname{div}(f \varphi) = \operatorname{div} f + W$.
4. Các phiếm hàm trên $H^1(D)$ là các phần tử của $\mathcal{W}$ bằng $0$ trên $\mathcal{R}(D)$. Theo phần 1, chúng là các $f \varphi$ với $f \in \mathcal{M}(X)$, và theo phần 3, điều kiện là $f = 0$ hoặc $\operatorname{div} f + W \geq D$. Điều này có nghĩa là $f \in L(W - D)$. Vậy $h^1(D) = l(W - D)$. Với $D = 0$, ta được $l(W) = h^1(0) = g$. Với $D = W$, ta được $h^1(W) = l(0) = 1$, và dạng thứ nhất cho $g - 1 = \deg W + 1 - g$.
:::

::: solution exr:rroc-brill-noether
1. Vi phân $\sum_j c_j \omega_j$ thuộc $\Omega(D)$ khi và chỉ khi $\sum_j h_{ij}(p_i) c_j = 0$ với mỗi $i$. Vậy $l(K - D) = g - \operatorname{rank} B$, và định lý cho $l(D) = d + 1 - g + g - \operatorname{rank} B$.
2. Vì $K - D \sim D'$ nên $l(D) - l(D') = \deg D + 1 - g$. Từ $\deg D + \deg D' = 2g - 2$, ta được $\frac{1}{2} (\deg D - \deg D') = \deg D - (g - 1)$.
3. Chọn tọa độ sao cho các điểm nằm trong $Z \neq 0$. Theo @prop:rroc-plane-differentials, một cơ sở của $\Omega(C)$ là $dx/f_y$, $x \, dx/f_y$, $y \, dx/f_y$, và $dx/f_y$ không có không điểm ở đó. Vậy hàng $i$ của $B$ là một bội khác không của $(1, x(p_i), y(p_i))$. Hạng bằng $2$ với các điểm nằm trên một đường thẳng, và bằng $3$ với ba điểm không nằm trên một đường thẳng. Ba giá trị của $l(D)$ là $3 + 1 - 2 = 2$, $3 + 1 - 3 = 1$ và $4 + 1 - 2 = 3$.
:::

::: solution exr:rroc-compute
1. Chương trình gọi `Table(g, 4*g)`. Các hàng của $l(n \infty)$ là $1, 1, 2, 3, 4$ với $g = 1$, rồi $1, 1, 2, 2, 3, 4, 5, 6, 7$ với $g = 2$, rồi $1, 1, 2, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10$ với $g = 3$, và $1, 1, 2, 2, 3, 3, 4, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13$ với $g = 4$. Phép kiểm thử `TestTable` kiểm tra định lý ở mỗi hàng.
2. Một khoảng trống là một $n$ tại đó hàng không tăng. Đó là các số $1, 3, \dots, 2g - 1$.
3. Số đó là $l(K - n \infty)$, tức là số các khoảng trống lớn hơn $n$. Nó lớn nhất tại $n = 0$, nơi nó bằng $4$, và nó bằng $0$ lần đầu tiên tại $n = 7 = 2g - 1$.
:::

::: solution exr:rroc-lean-count
```lean
import Mathlib.Data.Finset.Prod

example : ((Finset.range 6 ×ˢ Finset.range 2).filter
    (fun p => 2 * p.1 + 5 * p.2 ≤ 10)).card = 9 := by
  decide
```

Phép đếm gồm sáu đơn thức $1, x, \dots, x^5$ và ba đơn thức $y, xy, x^2 y$.
:::
