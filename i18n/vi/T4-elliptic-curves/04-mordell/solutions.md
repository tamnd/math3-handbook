---
title: Lời giải
source: content/T4-elliptic-curves/04-mordell/solutions.md
source_hash: "076193ea"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mord-statement
1. Trong $E(\mathbb{Q}) \cong \mathbb{Z}^r \times E(\mathbb{Q})_{\mathrm{tors}}$, điểm $P$ có một thành phần khác không trong $\mathbb{Z}^r$, vì nếu không thì nó có cấp hữu hạn. Vậy $\mathbb{Z}^r \neq 0$ và $r \geq 1$. 2. $E(\mathbb{Q})/2E(\mathbb{Q}) \cong (\mathbb{Z}/2\mathbb{Z})^2 \times \mathbb{Z}/2\mathbb{Z}$, có 8 phần tử. 3. Tính chất thứ ba: $h(2x) \leq h(x) + \log 2$, nên $h(2x) \geq 4h(x) - \kappa$ không đúng khi $h(x)$ lớn.
:::

::: answer chk:mord-heights
1. Cả hai đều bằng 5, vì $-\tfrac{10}{4} = -\tfrac52$ ở dạng tối giản. 2. $-1$, $0$ và $1$. 3. $P$, $2P$ và $3P$, với $x = 0$, $1$, $-1$. Tính chất thứ nhất cho phép có hữu hạn điểm có độ cao 0, và ở đây có hữu hạn điểm như vậy.
:::

::: answer chk:mord-descent
1. Ở đây $\kappa = 0$ và $\kappa' = 2$, nên $B = 2$. Khi đó $13 = 1 + 2 \cdot 6$, $6 = 0 + 2 \cdot 3$, $3 = 1 + 2 \cdot 1$, và $h(1) = 1 \leq 2$ thì dừng. Vậy $13 = 1 + 2 \cdot 0 + 4 \cdot 1 + 8 \cdot 1$. 2. $(n + Q)^2 \leq 2n^2 + 2Q^2$, vì $2n^2 + 2Q^2 - (n + Q)^2 = (n - Q)^2 \geq 0$. Và $h(2n) = 4n^2 = 4h(n)$. 3. Bước từ $\tfrac12 h(P_j) + \tfrac14 B$ tới $\tfrac34 h(P_j)$ dùng $\tfrac14 B < \tfrac14 h(P_j)$.
:::

::: answer chk:mord-height-lemmas
1. Ở đây $a = b = 0$, $c = -2$ và $(x_0, y_0) = (3, 5)$, nên $x(P + Q) = (-10y + 3x^2 + 9x - 4)/(x - 3)^2$. 2. $\Psi$ có thừa số $Z$, và $\Phi(1, 0) = 1$ cho thấy $Z$ không chia hết $\Phi$. 3. Với một điểm $T$ cấp 2, $h(2T) = h(O) = 0$, nên $h(2T) \geq 4h(T) - \kappa$ đòi hỏi $\kappa \geq 4h(T)$.
:::

::: answer chk:mord-weak
1. Với $b = -2$: $\phi(-1, 1) = (1/1, 1 \cdot (1 + 2)/1) = (1, 3)$, và $1 + 8 = 9 = 3^2$ trên $\bar{E} : y^2 = x^3 + 8x$. 2. $\pm 1$, $\pm 2$, $\pm 3$, $\pm 6$. 3. Đường thẳng $y = -x$ cắt đường cong tại $T$, $(-1, 1)$ và $(2, -2)$, nên $(2, 2) = (-1, 1) + T$. Vì $\alpha$ là một đồng cấu và các lớp có cấp nhiều nhất là 2, ta có $\alpha(2, 2)\,\alpha(-1, 1) = \alpha(T)\,\alpha(-1, 1)^2 = \alpha(T)$. Thật vậy, $2 \cdot (-1) = -2 = b$.
:::

::: answer chk:mord-general
1. 6. Các nghiệm là $\sqrt[3]{2}\,\zeta$ với $\zeta^3 = 1$, và $K = \mathbb{Q}(\sqrt[3]{2}, \zeta_3)$ có bậc $3 \cdot 2$. 2. $K/\mathbb{Q}$ là mở rộng Galois, nên $\sigma(K) = K$, và $\sigma$ giữ nguyên phương trình của đường cong vì các hệ số của nó là hữu tỉ. 3. $(iy)^2 = -y^2 = -x^3 + 2x = (-x)^3 - 2(-x)$.
:::

::: answer chk:mord-canonical
1. $\hat{h}(2P) = 4\hat{h}(P) = 0.2044$ và $\hat{h}(3P) = 9\hat{h}(P) = 0.4600$. 2. Dãy của $O$ toàn là 0, nên $\hat{h}(O) = 0$. Khi đó $4\hat{h}(T) = \hat{h}(2T) = \hat{h}(O) = 0$. 3. Mọi giá trị đều bị chia đôi, nên giới hạn trở thành $0.0256$.
:::

## Bài tập

::: solution exr:mord-two-heights
$H(-\tfrac32) = 3$ và $h = \log 3 = 1.0986$. Phân số $\tfrac{129}{100}$ ở dạng tối giản, vì $129 = 3 \cdot 43$. Vậy $H = 129$ và $h = \log 129 = 4.8598$.
:::

::: solution exr:mord-count-three
Chúng là $0$, $\pm 1$, $\pm 2$, $\pm 3$, $\pm \tfrac12$, $\pm \tfrac13$, $\pm \tfrac32$, $\pm \tfrac23$, tổng cộng 15 số. Cận $(2M + 1)M$ với $M = 3$ là 21. Nó còn đếm cả các cặp như $(2, 2)$ không ở dạng tối giản.
:::

::: solution exr:mord-rank-x3-plus-1
$E(\mathbb{Q}) \cong \mathbb{Z}/6\mathbb{Z}$ hữu hạn, nên $r = 0$ và nhóm con xoắn là toàn bộ $E(\mathbb{Q})$. Cho $P = (2, 3)$ là phần tử sinh. Khi đó $2E(\mathbb{Q}) = \{O, 2P, 4P\}$, nên chỉ số là $6/3 = 2$. Điểm cấp 2 duy nhất là $3P = (-1, 0)$, nên $|E(\mathbb{Q})[2]| = 2 = 2^0 \cdot 2$.
:::

::: solution exr:mord-model-heights
Với $5P$: $H(\tfrac14) = 4$ và $X = 1$, $H = 1$. Với $7P$: $H(-\tfrac59) = 9$ và $X = -\tfrac{20}{9}$, $H = 20$. Cả hai đều thỏa mãn các cận: $1 \leq 1 \leq 16$ và $\tfrac94 \leq 20 \leq 36$.

Tổng quát, cho $x = p/q$ ở dạng tối giản và $g = \gcd(4, q) \in \{1, 2, 4\}$. Khi đó $4x = (4p/g)/(q/g)$ ở dạng tối giản, nên $H(4x) = \max(4|p|, q)/g$. Giá trị này nhiều nhất là $4\max(|p|, q)$, và ít nhất là $\max(|p|, q)/4$.
:::

::: solution exr:mord-torsion-height-zero
$x(P) = 2$, $x(2P) = 0$, $x(4P) = 0$ và $8P = 2P$, nên $x(8P) = 0$. Các giá trị là $\log 2 = 0.6931$, rồi 0, 0, 0. Giới hạn bằng 0, đúng như phần (c) của @prop:mord-canonical-quadratic đòi hỏi với $P$ cấp 6.
:::

::: solution exr:mord-lean-doubling
Mỗi đồng nhất thức là một phép tính trong $\mathbb{Q}$, và `norm_num` tính giá trị cả hai vế.

```lean
import Mathlib.Tactic.NormNum

/-- The tangent slope at (3, 5) on y^2 = x^3 - 2 is 3x^2/(2y) = 27/10. -/
example : ((3 : ℚ) * 3 ^ 2) / (2 * 5) = 27 / 10 := by norm_num

/-- Then x(2P) = slope^2 - 2x = 129/100. -/
example : ((27 : ℚ) / 10) ^ 2 - 2 * 3 = 129 / 100 := by norm_num

/-- The point (129/100, -383/1000) lies on y^2 = x^3 - 2. -/
example : ((-383 : ℚ) / 1000) ^ 2 = ((129 : ℚ) / 100) ^ 3 - 2 := by norm_num
```
:::

::: solution exr:mord-alpha-x3-minus-x
Ở đây $a = 0$ và $b = -1$, nên các ứng viên là $1$ và $-1$. Cả hai đều xuất hiện: $\alpha(O) = \alpha(1, 0) = 1$ và $\alpha(T) = \alpha(-1, 0) = -1$. Vậy $\alpha(\Gamma) = \{1, -1\}$, gồm mọi ứng viên.
:::

::: solution exr:mord-double-three-five
$h(P) = \log 3$ và $h(2P) = \log 129$, nên $h(2P) - 4h(P) = \log(129/81) = 0.4654$. Tiếp theo, $\Phi(129, 100) = 129^4 + 16 \cdot 129 \cdot 100^3 = 2340922881$ và $\Psi(129, 100) = 4 \cdot 129^3 \cdot 100 - 8 \cdot 100^4 = 58675600$, với ước chung lớn nhất bằng 1. Vậy $h(4P) = \log 2340922881 = 21.5738$, và $h(4P) - 4h(2P) = 21.5738 - 19.4392 = 2.1346$. Cả hai hiệu ($0.4654$ và $2.1346$) đều nhỏ hơn $\log 17 \approx 2.8332$, đúng như phần (c) đòi hỏi.
:::

::: solution exr:mord-x3-plus-1-mod-2
(a) Đặt $x \mapsto x - 1$: $y^2 = (x - 1)^3 + 1 = x^3 - 3x^2 + 3x$, nên $a = -3$, $b = 3$. Các điểm là $T = (0, 0)$, $(1, \pm 1)$ và $(3, \pm 3)$. Đường cong đi cặp là $\bar{E} : y^2 = x^3 + 6x^2 - 3x$.

(b) Các ứng viên là $\pm 1$, $\pm 3$. Với $x < 0$, $x^2 - 3x + 3 > 0$, nên $x(x^2 - 3x + 3) < 0$ không phải là một bình phương, và các lớp âm bị bỏ lỡ. $\alpha(O) = 1$ và $\alpha(T) = 3$. Vậy $\alpha(\Gamma) = \{1, 3\}$.

(c) $\bar{\alpha}(\bar{T}) = \bar{b} = -3$. Với $d = -1$, @eq:mord-quartic có dạng $N^2 = -M^4 + 6M^2e^2 + 3e^4$, với $\gcd(M, e) = 1$ vì $\gcd(m, e) = 1$. Theo môđulô 3 phương trình này là $N^2 \equiv -M^4$. Nếu $3 \nmid M$, thì $-M^4 \equiv 2$, không phải là một bình phương theo môđulô 3. Nếu $3 \mid M$, thì $3 \mid N$, và $3e^4 = N^2 + M^4 - 6M^2e^2$ chia hết cho 9, nên $3 \mid e$, mâu thuẫn. Vậy $-1$ bị bỏ lỡ. Ảnh là một nhóm chứa $-3$ nhưng không chứa $-1$, nên nó cũng bỏ lỡ $3 = (-1)(-3)$. Do đó $\bar{\alpha}(\bar{\Gamma}) = \{1, -3\}$.

(d) $a^2 - 4b = -3$ không phải là một bình phương, nên $\varepsilon = 2$ và $[\Gamma : 2\Gamma] = 2 \cdot 2/2 = 2$. Ngoài ra $2^r = 4/4 = 1$, nên $r = 0$, phù hợp với định lý của Euler.
:::

::: solution exr:mord-x3-minus-x-rank
Theo @exr:mord-alpha-x3-minus-x, $|\alpha(\Gamma)| = 2$. Đường cong đi cặp là $\bar{E} : y^2 = x^3 + 4x$, với các ứng viên $\pm 1$, $\pm 2$. Với $\bar{x} < 0$, $\bar{x}(\bar{x}^2 + 4) < 0$, nên các lớp âm bị bỏ lỡ. $\bar{\alpha}(\bar{T}) = 4 = 1$, và $(2, 4)$ nằm trên $\bar{E}$ vì $8 + 8 = 16$, nên 2 được đạt tới. Vậy $|\bar{\alpha}(\bar{\Gamma})| = 2$ và $2^r = 2 \cdot 2/4 = 1$, nên $r = 0$. Ở đây $a^2 - 4b = 4$ là một bình phương, nên $\varepsilon = 1$ và $[\Gamma : 2\Gamma] = 4$.
:::

::: solution exr:mord-x3-plus-x-rank
Ở đây $a = 0$, $b = 1$, và các ứng viên là $\pm 1$. Với $x < 0$, $x(x^2 + 1) < 0$, nên $\alpha(\Gamma) = \{1\}$, với $\alpha(T) = 1$. Đường cong đi cặp là $\bar{E} : y^2 = x^3 - 4x$, với các ứng viên $\pm 1$, $\pm 2$. $\bar{\alpha}(\bar{T}) = -4 = -1$, và $(2, 0)$ nằm trên $\bar{E}$ với $\bar{\alpha} = 2$. Ảnh là một nhóm, nên nó là toàn bộ $\{\pm 1, \pm 2\}$. Khi đó $2^r = 1 \cdot 4/4 = 1$, và $r = 0$.
:::

::: solution exr:mord-canonical-37a
Các giá trị với $n = 0, \dots, 12$ là $0$, $0$, $0.0433217$, $0.0502949$, $0.0511006$, $0.0511008$, $0.0511014$, $0.0511034$, $0.0511106$, rồi $0.0511114$ với $n = 9$ đến 12. Vậy $\hat{h}(P) = 0.05111$ với bốn chữ số. Bốn chữ số đầu là 5111 kể từ $n = 8$. Tử số của $x(2^{12}P)$ có khoảng 372 000 chữ số.
:::

::: solution exr:mord-descent-m
Cho $Q_1, \dots, Q_k$ là các đại diện của các lớp kề của $m\Gamma$, đặt $\kappa' = \max_i \kappa_{-Q_i}$ và $B = \kappa + \kappa'$. Viết $P_j = Q_{i_j} + mP_{j+1}$. Khi đó
$$ m^2h(P_{j+1}) \leq h(mP_{j+1}) + \kappa = h(P_j - Q_{i_j}) + \kappa \leq 2h(P_j) + B . $$
Nếu $h(P_j) > B$, bất đẳng thức này cho $h(P_{j+1}) < 3h(P_j)/m^2 \leq \tfrac34 h(P_j)$. Vậy các độ cao giảm ngặt, và các $P_j$ là những điểm phân biệt của tập $\{R : h(R) \leq h(P)\}$, tập này hữu hạn theo (a). Vậy quá trình dừng tại một $P_n$ nào đó với $h(P_n) \leq B$. Khi đó $P = Q_{i_0} + mQ_{i_1} + \dots + m^{n-1}Q_{i_{n-1}} + m^nP_n$. Vậy các $Q_i$ và tập hữu hạn các điểm có độ cao nhiều nhất là $B$ sinh ra $\Gamma$.
:::

::: solution exr:mord-second-lemma
(a) Hệ số của $X^7$ bằng 0, vì $f_1$ không có số hạng $X^3$ và $Z$ chia hết $\Psi$. Hệ số của $X^6Z$ là $-12 + 3 \cdot 4 = 0$. Các hệ số từ $X^5Z^2$ đến $XZ^6$ cũng triệt tiêu khi khai triển. Hệ số của $Z^7$ là
$$ (4a^2 - 16b)(b^2 - 4ac) + 4c(2ab - 27c) = 4(a^2b^2 - 4a^3c - 4b^3 + 18abc - 27c^2) = 4D . $$

(b) Cho $g$ là ước chung lớn nhất. Theo (a), $g$ chia hết $4De^{14}$. Nếu một số nguyên tố $p$ chia hết cả $g$ và $e$, thì $\Phi(m, e^2) \equiv m^4$ theo môđulô $p$, nên $p \mid m$, trái với $\gcd(m, e) = 1$. Vậy $g$ nguyên tố cùng nhau với $e$ và chia hết $4D$.

(c) Đặt $A = 2(1 + 2|b| + 8|c| + |b^2 - 4ac|)$ và $S = s(f_1) + s(g_1)$. Cho $P = (m/e^2, n/e^3)$ với $2P \neq O$, và $H = H(P)$. Khi đó $H(2P) = \max(|\Phi|, |\Psi|)/g$, với $\Phi$ và $\Psi$ lấy tại $(m, e^2)$.

Nếu $|m| \geq Ae^2$, thì $H = |m|$. Mỗi số hạng $2|b|m^2e^4$, $8|c||m|e^6$, $|b^2 - 4ac|e^8$ nhiều nhất bằng hệ số của nó nhân với $m^4/A^2$. Tổng của chúng nhiều nhất là $m^4/2$, nên $|\Phi| \geq m^4/2$ và $H(2P) \geq H^4/(8|D|)$.

Nếu $|m| < Ae^2$, thì $H \leq Ae^2$, và (a) cho $4|D|e^{14} \leq SH^3\max(|\Phi|, |\Psi|)$. Với $e^{14} \geq H^7/A^7$ và $g \leq 4|D|$, điều này cho $H(2P) \geq H^4/(A^7S)$.

Vậy $h(2P) \geq 4h(P) - \log C$ với $C = \max(8|D|, A^7S)$.
:::

::: solution exr:mord-alpha-hom
$\bar{E}$ có dạng @eq:mord-two-torsion với $\bar{a}$ và $\bar{b}$, nên @prop:mord-alpha-hom áp dụng được cho nó. Đường cong đi cặp của nó là $y^2 = x^3 + 4ax^2 + 16bx$, và ánh xạ $\psi$ của nó, hợp với $(x, y) \mapsto (4x, 8y)$ từ $E$, chính là $\phi$:
$$ \frac{(8y)^2}{4(4x)^2} = \frac{y^2}{x^2} , \qquad \frac{8y\,(16x^2 - 16b)}{8 \cdot 16x^2} = \frac{y(x^2 - b)}{x^2} . $$
Vậy $\bar{\alpha}$ là một đồng cấu với hạt nhân $\phi(\Gamma)$.

Bây giờ đến nghịch ảnh. Đặt $u = w^2 - a$ và $s = \bar{y}/w$. Phương trình của $\bar{E}$ tại $\bar{x} = w^2$ cho $s^2 = u^2 - 4b$. Với $x = (u + s)/2$, điều này nói rằng $b/x = (u - s)/2$. Vậy $x + a + b/x = u + a = w^2$, tức là $y^2 = x^3 + ax^2 + bx$ với $y = wx$. Ngoài ra $\phi(x, y) = (w^2, w(x - b/x)) = (w^2, ws) = (\bar{x}, \bar{y})$. Cuối cùng $x \neq 0$, vì $u + s = 0$ sẽ cho $4b = u^2 - s^2 = 0$.
:::

::: solution exr:mord-index-formula
(a) Cho $P_1, \dots, P_r \in \Gamma$ độc lập. Nếu $\sum n_i\phi(P_i) = \bar{O}$, thì $\sum n_iP_i \in \ker \phi$, nên $2\sum n_iP_i = O$ và mọi $n_i = 0$. Vậy hạng của $\bar{\Gamma}$ ít nhất là $r$. Theo tính đối xứng với $\psi$, hai hạng bằng nhau.

(b) Phép đổi biến $(x, y) \mapsto (4x, 8y)$ biến $E$ lên $y^2 = x^3 + 4ax^2 + 16bx$. Lớp của $4x$ là lớp của $x$, và $16b$ thuộc lớp của $b$, nên hai ánh xạ $\alpha$ có cùng ảnh. Công thức cho $\bar{E}$ cho $2^{\bar{r}} = |\bar{\alpha}(\bar{\Gamma})|\,|\alpha(\Gamma)|/4$, cùng một giá trị.

(c) Với $\bar{E}$, vai trò của $a^2 - 4b$ do $\bar{a}^2 - 4\bar{b} = 16b$ đảm nhận, số này là một bình phương đúng khi $b$ là một bình phương. Vậy cả $\varepsilon[\Gamma : 2\Gamma]$ và $\bar{\varepsilon}[\bar{\Gamma} : 2\bar{\Gamma}]$ đều bằng $|\alpha(\Gamma)|\,|\bar{\alpha}(\bar{\Gamma})|$.
:::

::: solution exr:mord-mordell1922
(a) Nếu $2Q = P$, thì $y(Q) \neq 0$, và $x(2Q) = \Phi(X, 1)/\Psi(X, 1)$ tại $X = x(Q)$ theo @eq:mord-phi-psi. Vậy $X$ là một nghiệm của $\Phi(X, 1) - x_1\Psi(X, 1)$, một đa thức bậc bốn có hệ số cao nhất bằng 1.

(b) Đa thức bậc bốn có một nghiệm phức $X_0$. Khi đó $f(X_0) \neq 0$: tại một nghiệm $e_i$ của $f$, $\Psi(e_i, 1) = 0$ và $\Phi(e_i, 1) = f'(e_i)^2 \neq 0$. Một điểm $Q$ có $x(Q) = X_0$ thỏa mãn $x(2Q) = x_1$, nên $2Q = \pm P$, và thay $Q$ bằng $-Q$ ta được $2Q = P$. Các nghiệm là $Q + T$ với bốn điểm $T \in E[2]$. Nếu $x(Q + T) = x(Q + T')$ với $T \neq T'$, thì $Q + T = -(Q + T')$, nên $P = 2Q \in E[2]$, điều này đã bị loại trừ.

(c) Ở đây $\Phi = X^4 + 16X$ và $\Psi = 4X^3 - 8$. Nhân với 100, đa thức bậc bốn là
$$ 100X^4 - 516X^3 + 1600X + 1032 = (X - 3)(100X^3 - 216X^2 - 648X - 344) . $$
Thừa số bậc ba là $4(25X^3 - 54X^2 - 162X - 86)$, và không ứng viên nào trong $\pm 1, \pm 2, \pm 43, \pm 86$ chia cho 1, 5 hoặc 25 là nghiệm. Vậy $X = 3$ là nghiệm hữu tỉ duy nhất, với các điểm $(3, \pm 5)$. Vì $2(3, -5) = -P$, nửa hữu tỉ duy nhất là $Q = (3, 5)$.
:::

::: solution exr:mord-weil1929
(a) $[i]$ là phép đổi biến $x = u^2x'$, $y = u^3y'$ với $u = i$. Nó giữ nguyên $a_4 = -2$, vì $u^4 = 1$. Vậy nó biến $E$ thành chính nó và là một tự đẳng cấu của nhóm theo @def:glaw-change. Khi đó $[i]^2(x, y) = [i](-x, iy) = (x, -y) = -(x, y)$.

(b) Tại $P$, hệ số góc là $(3 - 2)/2 = \tfrac12$, nên $x(2P) = \tfrac14 + 2 = \tfrac94$. Theo ký hiệu của @thm:tors-nagell-lutz, đường cong là $y^2 = x^3 + ax + b$ với $a = -2$, $b = 0$, và $D = 4a^3 + 27b^2 = -32 \neq 0$. Điểm $2P$ có một tọa độ không phải là số nguyên. Theo @thm:tors-nagell-lutz, $2P$ có cấp vô hạn, nên $P$ cũng vậy.

(c) Giả sử $mP + n[i]P = O$. Áp dụng $[i]$ ta được $m[i]P - nP = O$. Khi đó $m(mP + n[i]P) - n(m[i]P - nP) = (m^2 + n^2)P = O$, nên $m = n = 0$. Vậy $P$ và $[i]P$ độc lập, và $E(K)$, hữu hạn sinh theo @thm:mord-weil, có hạng ít nhất là 2.
:::
