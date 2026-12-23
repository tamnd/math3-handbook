---
title: "Lời giải"
source: content/N16-ergodic-theory/05-invariant-measures/solutions.md
source_hash: "55c25ad7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:uqe-opening
1. Lấy $F(x, y) = (x + \alpha, y + x + \alpha)$ và điểm $(0, 0)$. Nếu $F^n(0, 0) = (n\alpha, \frac{n(n+1)}{2}\alpha)$, thì tọa độ thứ hai tiếp theo là $\frac{n(n+1)}{2}\alpha + (n + 1)\alpha = \frac{(n+1)(n+2)}{2} \alpha$.
2. Số $\alpha = \log_{10} 2$ là số vô tỉ, nhưng $\log_{10} 10 = 1$. Với $\alpha = 1$ quỹ đạo của $(0, 0)$ là một điểm, và $F$ bảo toàn nhiều độ đo.
3. Chẳng hạn $\frac12(\delta_0 + \delta_{1/2})$ và $m$.
:::

::: answer chk:uqe-measures
1. Với $Tx = \frac x2$ ta có $T^n x \to 0$ với mỗi $x$, nên $\int f \, d\mu = \int f \circ T^n \, d\mu \to f(0)$. Vậy $M(X, T) = \{\delta_0\}$. Ánh xạ đồng nhất bảo toàn mỗi độ đo, nên $M(X, T)$ gồm mọi bộ trọng số $(p_1, p_2, p_3)$ với $p_i \ge 0$ và có tổng $1$, một tam giác.
2. Không, đó không phải là một điểm cực biên. Cho $E$ là tập trong @thm:uqe-extreme, gồm các điểm mà tại đó các trung bình của $1_B$ dần tới $\mu(B)$. Tập này bất biến, $T^{-1}E = E$, và nó có độ đo $\frac12$.
3. Tập các số chuẩn tắc trong cơ số $2$, hoặc $\mathbb{T} \setminus \{0\}$.
:::

::: answer chk:uqe-generic
1. Tỉ lệ của ký hiệu $0$ dần tới $0$, vì có nhiều nhất $1 + \log_2 N$ vị trí trong số $1, 2, 4, \dots$ không vượt quá $N$. Một từ có độ dài $l$ chứa một $0$ cũng có tỉ lệ giới hạn $0$. Vậy $x$ là điểm điển hình của $\delta_{111\ldots}$. Không dãy đã dịch $\sigma^n x$ nào là $111\ldots$, nên quỹ đạo luôn ở trong $U$, còn $\delta_{111\ldots}(U) = 0$. Biên của $U$ là điểm $111\ldots$, và nó có độ đo $1$. Vậy giả thiết của bổ đề không đúng.
2. Ở @cor:sw-separable: không gian $C(X)$ có một tập đếm được trù mật. Cận đều của các hàm cũng dùng tính compact.
3. Lấy chu kỳ $0^n 1^n$, với $n$ chữ số bằng không rồi đến $n$ chữ số bằng một. Với một từ $w$ có độ dài $l$ là $0^l$ hoặc $1^l$, độ đo của $[w]$ là $\frac{n - l + 1}{2n}$ với $l \le n$, và số này dần tới $\frac12$. Mỗi từ khác có độ dài $l$ xuất hiện nhiều nhất $2(l - 1)$ lần trong một chu kỳ, và độ đo của nó dần tới $0$.
:::

::: answer chk:uqe-groups
1. Nhóm này không phải là nhóm abel. Theo @thm:uqe-group-rotation, nếu một nhóm có một phép quay ergodic thì nhóm đó là nhóm abel. Hoặc trực tiếp: các lũy thừa của một phần tử gồm nhiều nhất ba phần tử.
2. Ta có $\tau(2201\ldots) = 0011\ldots$, vì hai chữ số $2$ trở thành $0$ và nhớ sang chữ số thứ ba. Điểm $222\ldots$ được đưa tới $000\ldots$
3. Không. Với $k = (-2, 2)$ ta được $k \cdot \alpha = 1$. Hàm $e_k(x) = e^{2\pi i(2x_2 - 2x_1)}$ liên tục, bất biến và không phải là hằng số.
:::

::: answer chk:uqe-skew
1. Khi đó $c$ là một vectơ hằng, và $F$ là phép quay của $\mathbb{T}^d$ theo vectơ ấy. Định lý nói rằng một phép quay của xuyến mà ergodic đối với $m$ thì ergodic duy nhất. Đây là một phần của @thm:uqe-group-rotation.
2. Ở bước thứ hai: ảnh $\pi_*\rho$ nằm trong $M(X, T)$, và tập này chỉ có một phần tử $\nu$.
3. Có, với $T = R_{\sqrt2}$ và hằng số $c = \sqrt3$. Nó là ergodic duy nhất theo @ex:uqe-torus.
:::

::: answer chk:uqe-weyl
1. Đó là $\alpha = 3! \cdot \frac{\sqrt2}{6} = \sqrt2$.
2. Có, hệ số $\sqrt5$ của $n$ là số vô tỉ. Chứng minh lấy $j = 1$ và $s = 3$.
3. Các số $n! \, e$ không phải là các giá trị của một đa thức theo $n$.
:::

::: answer chk:uqe-substitutions
1. Không. Chữ cái $0$ không xuất hiện trong $\zeta^n(1) = 1$. Ngôn ngữ gồm các từ $1^l$ và $01^l$. Trong một dãy hai phía, một $0$ sẽ có một chữ cái đứng trước nó, mà không từ nào của ngôn ngữ có $0$ ở một vị trí sau vị trí đầu tiên. Vậy chỉ dãy hằng $\dots 111 \dots$ có mọi từ hữu hạn của nó nằm trong ngôn ngữ.
2. Sau mỗi $b$ là một $a$, nên $\mu([ba]) = \mu([b]) = 1 - \frac1r = \frac{1}{r^2}$, và theo cùng cách đó $\mu([ab]) = \frac{1}{r^2}$. Phần còn lại là $\mu([aa]) = \mu([a]) - \mu([ab]) = \frac1r - \frac{1}{r^2} = \frac{1}{r^3} = 0.2360\ldots$
3. Từ $0111$ không xuất hiện, nên sau mỗi $011$ là một $0$. Do đó $\mu([0110]) = \frac16$.
:::

::: answer chk:uqe-not-unique
1. Tập $T^{-1}K$ là đóng, và $\mu(T^{-1}K) = \mu(K) = 1$, nên $K \subseteq T^{-1}K$ và $T(K) \subseteq K$. Một tập cực tiểu $Y$ mang một độ đo bất biến theo @prop:uqe-set, và đó là $\mu$. Vậy $\mu(Y) = 1$ và $K \subseteq Y$. Vì $Y$ là cực tiểu và $K$ khác rỗng, đóng và bất biến, $K = Y$.
2. Từ $A_1 = 0001$ có tỉ lệ $\frac14$ và $B_1 = 0111$ có tỉ lệ $\frac34$. Tỉ lệ trong $A_2$ là $\frac14(3 \cdot \frac14 + \frac34) = \frac38$, và trong $B_2$ là $\frac14(\frac14 + 3 \cdot \frac34) = \frac58$.
3. Đồ thị của $g$ là một tập đóng với $F(x, g(x)) = (x + \alpha, g(x + \alpha))$. Vậy nó bất biến, khác rỗng và không phải là cả xuyến.
:::

::: answer chk:uqe-computing
1. Từ $ab$ ta được $\zeta(ab) = aba$ với các từ $ab, ba$ ở hai vị trí đầu tiên, nên bảng thứ nhất có $ab$ và $ba$, mỗi từ một lần. Từ $ba$ ta được $\zeta(ba) = aab$ với từ $aa$ ở vị trí đầu tiên. Vậy bảng thứ hai có $ab$, $ba$ và $aa$, mỗi từ một lần. Đây là tất cả các từ có độ dài $2$.
2. Có $6$ từ, mỗi từ có một hàng gồm $2$ từ, và $10$ lần lặp lại. Tổng cộng nhiều nhất là $120$ từ, so với $1024$ ký hiệu của $\zeta^{10}(0)$.
3. Quỹ đạo này là quỹ đạo chính xác của $F$ với một số hữu tỉ $\alpha'$ có $\lvert \alpha' - \alpha \rvert < 2^{-64}$. Các điểm thứ $n \le 10^6$ của nó cách các điểm thật một khoảng nhỏ hơn $10^{-7}$. Chu kỳ chỉ lộ ra ở những thời điểm lớn hơn nhiều.
:::

## Lời giải

::: solution exr:uqe-permutation
Một độ đo được cho bởi các trọng số $p_x \ge 0$ có tổng $1$. Nó bất biến khi và chỉ khi $p_{Tx} = p_x$ với mỗi $x$, tức là khi $p$ là hằng số trên mỗi chu trình của $T$. Gọi $C_1, \dots, C_r$ là các chu trình và $\nu_i$ là độ đo có khối lượng $\frac{1}{\lvert C_i \rvert}$ tại mỗi điểm của $C_i$. Khi đó $M(X, T)$ là tập các $\sum s_i \nu_i$ với $s_i \ge 0$ và $\sum s_i = 1$. Các số $s_i = \mu(C_i)$ được xác định bởi $\mu$, nên đây là một đơn hình với $r$ đỉnh $\nu_i$. Đó là các độ đo ergodic. Vậy $T$ là ergodic duy nhất khi và chỉ khi nó chỉ có một chu trình.
:::

::: solution exr:uqe-three-ergodic
Chẳng hạn $\delta_0$, $\frac12(\delta_{1/3} + \delta_{2/3})$ và $m$. Mỗi độ đo trong hai độ đo đầu nằm trên một chu trình, nên một tập bất biến chứa cả chu trình ấy hoặc không gặp nó, và hai độ đo này là ergodic. Với $m$ xem @prop:mps-doubling. Hai độ đo bất kỳ trong ba độ đo này là kỳ dị lẫn nhau, theo @thm:uqe-extreme. Trực tiếp: các tập $\{0\}$, $\{\frac13, \frac23\}$ và phần còn lại của đường tròn rời nhau, và mỗi độ đo có khối lượng $1$ trên một trong các tập đó.
:::

::: solution exr:uqe-fibonacci-word
Ta có $\zeta^5(a) = abaababaabaab$, và các từ dài hơn bắt đầu bằng từ này. Mười chữ cái đầu là $abaababaab$. Sáu trong số đó là $a$, nên tỉ lệ là $0.6$. Giới hạn là $\frac1r = 0.6180\ldots$
:::

::: solution exr:uqe-torus-rotation
Không. Với $k = (2, -1)$ ta có $k \cdot \alpha = 2\sqrt2 - 2\sqrt2 = 0$. Hàm $e_k(x) = e^{2\pi i (2x_1 - x_2)}$ liên tục, bất biến và không phải là hằng số. Theo @ex:uqe-torus phép quay này không ergodic đối với $m$ và không ergodic duy nhất. Mỗi quỹ đạo ở lại trên một đường cong đóng $2x_1 - x_2 = \text{const}$.
:::

::: solution exr:uqe-constant-limit
Cho $T$ là ergodic duy nhất. Theo @thm:erg-unique-uniform các trung bình hội tụ, thậm chí hội tụ đều, tới $c(f) = J(f)$.

Ngược lại, cho $A_N f(x) \to c(f)$ với mỗi $x$. Cho $\mu \in M(X, T)$. Khi đó $\int A_N f \, d\mu = \int f \, d\mu$ với mỗi $N$, và $\lvert A_N f \rvert \le \lVert f \rVert_\infty$. Theo định lý hội tụ bị trội $\int f \, d\mu = c(f)$. Vậy các tích phân của mọi $f \in C(X)$ được xác định, và $\mu$ là phần tử duy nhất của $M(X, T)$, một tập khác rỗng theo @prop:uqe-set. Theo phần thứ nhất, sự hội tụ là đều. Vậy nếu các trung bình của mọi hàm liên tục hội tụ tại mỗi điểm tới các hằng số, thì chúng hội tụ đều.
:::

::: solution exr:uqe-no-limit
Cho $x_n = 1$ nếu $4^j \le n + 1 < 2 \cdot 4^j$ với một $j \ge 0$ nào đó, và $x_n = 0$ nếu không. Hàm $f = 1_{[1]}$ liên tục trên $\Sigma_2$. Theo @ex:bkh-blocks các trung bình của nó tại $x$ có giới hạn $\frac13$ dọc theo $N = 4^{j+1} - 1$ và giới hạn $\frac23$ dọc theo $N = 2 \cdot 4^j - 1$. Vậy $x$ không phải là điểm điển hình của độ đo nào.

Số lần đổi giữa $0$ và $1$ trong $N$ ký hiệu đầu tiên nhiều nhất là $2 + 2\log_4 N$. Vậy một từ không phải là từ hằng có tỉ lệ dần tới $0$, còn từ $1^l$ có cùng tỉ lệ giới hạn với $1$ dọc theo mỗi dãy con. Do đó hai giới hạn là $\frac23 \delta_{000\ldots} + \frac13 \delta_{111\ldots}$ và $\frac13 \delta_{000\ldots} + \frac23 \delta_{111\ldots}$.
:::

::: solution exr:uqe-odometer-mixing
Máy đếm cộng một có nhớ là cực tiểu theo @prop:uqe-odometer. Cho $f(x) = (-1)^{x_0}$. Ánh xạ $\tau$ luôn đổi chữ số đầu tiên, nên $f \circ \tau = -f$. Hàm $f$ này là một hàm riêng cho trị riêng $-1$, và nó không phải là hằng số hầu khắp nơi, vì cả hai tập trụ $[0]$ và $[1]$ có độ đo $\frac12$. Theo @thm:wmx-eigenfunctions $\tau$ không trộn yếu.

Với $e^{2\pi i/8}$ lấy $f(x) = e^{2\pi i r_3(x) / 8}$ với $r_3(x) = x_0 + 2x_1 + 4x_2$. Hàm này được xác định tốt, vì $r_3(x)$ là một số modulo $8$, và $r_3(\tau(x)) = r_3(x) + 1$ modulo $8$.
:::

::: solution exr:uqe-powers-of-three
Số $3$ không phải là một lũy thừa của $10$. Theo @cor:uqe-leading-digits tỉ lệ giới hạn của chữ số $1$ là $\log_{10} 2 = 0.3010\ldots$ Với $1000$ số, luật cho $301.0, 176.1, 124.9, 96.9, 79.2, 66.9, 58.0, 51.2, 45.8$. Các hiệu là $8.0, -3.1, 7.1, -8.9, -8.2, 7.1, 6.0, -0.2, -7.8$ sau khi làm tròn đến một chữ số thập phân. Hiệu có giá trị tuyệt đối lớn nhất thuộc về chữ số $4$.
:::

::: solution exr:uqe-thue-morse-matrix
1. Mỗi chữ cái xuất hiện một lần trong $\zeta(0) = 01$ và một lần trong $\zeta(1) = 10$. Vậy cả bốn phần tử của $Q$ đều bằng $1$. Các trị riêng là $2$ và $0$, và vectơ Perron có tổng $1$ là $(\frac12, \frac12)$. Cả hai chữ cái có tần suất $\frac12$.
2. Ta lấy các từ ở các vị trí $0$ và $1$ của $\zeta(w)$:
$$ 001 \to 010, 101 \qquad 010 \to 011, 110 \qquad 011 \to 011, 110 $$
$$ 100 \to 100, 001 \qquad 101 \to 100, 001 \qquad 110 \to 101, 010 . $$
Mỗi từ trong sáu từ xuất hiện đúng hai lần ở vế phải. Vậy mỗi hàng của $Q_3$ có tổng $2$, và vectơ có mọi tọa độ bằng $\frac16$ thỏa mãn $Q_3 p = 2p$. Nó dương và có tổng $1$, nên nó là vectơ Perron, và theo chứng minh của @thm:uqe-substitution các tọa độ của nó là các tần suất.
:::

::: solution exr:uqe-uncountable
Với $0 < p < 1$ cho $\beta_p$ là độ đo trên $\Sigma_2$ làm cho các chữ số độc lập, trong đó chữ số $1$ có xác suất $p$. Phép dịch là ergodic đối với $\beta_p$ (@prop:mps-bernoulli-ergodic). Cho $\pi(x) = \sum_{i \ge 0} x_i 2^{-i-1} \bmod 1$. Ánh xạ $\Sigma_2 \to \mathbb{T}$ này liên tục, và $\pi \sigma = T \pi$ với ánh xạ nhân đôi $T$. Cho $\mu_p = \pi_* \beta_p$.

Ánh xạ $T$ bảo toàn $\mu_p$, vì $\mu_p(T^{-1}A) = \beta_p(\sigma^{-1}\pi^{-1}A) = \beta_p(\pi^{-1}A) = \mu_p(A)$. Nếu $T^{-1}A = A$, thì $\sigma^{-1}(\pi^{-1}A) = \pi^{-1}A$, nên $\mu_p(A) = \beta_p(\pi^{-1}A)$ là $0$ hoặc $1$. Vậy $\mu_p$ là ergodic. Tập $\pi^{-1}[\frac12, 1)$ chỉ khác $[1]$ ở hai điểm, và mỗi điểm có độ đo $0$ đối với $\beta_p$. Vậy $\mu_p([\frac12, 1)) = p$, và các $p$ khác nhau cho các độ đo khác nhau. Tập các độ đo như vậy là không đếm được.
:::

::: solution exr:uqe-circle-homeo
1. Cho $\mu(\{x\}) = s > 0$. Vì $f$ là đơn ánh và bảo toàn $\mu$, mỗi điểm $f^n(x)$ có khối lượng $s$. Tổng khối lượng là $1$, nên quỹ đạo của $x$ hữu hạn, và $f$ có một điểm tuần hoàn. Khi đó số quay của nó là số hữu tỉ theo @thm:rotn-rational, mâu thuẫn.
2. Hàm $x \mapsto \mu([0, x))$ liên tục trên $[0, 1)$ vì mỗi điểm có độ đo $0$. Nó dần tới $1$ khi $x \to 1$, nên $h$ liên tục trên đường tròn. Vì $f$ bảo toàn định hướng, nó đưa cung $[0, x)$ tới cung $[f(0), f(x))$, một cung có cùng độ đo. Vậy $h(f(x)) - h(f(0)) = \mu([f(0), f(x))) = h(x)$ modulo $1$. Do đó $h \circ f = R_\beta \circ h$ với $\beta = h(f(0))$. Ta chỉ ra rằng $\beta = \rho$. Cho $\tilde f$ là một phép nâng của $f$ lên $\mathbb{R}$ và $\tilde h$ là phép nâng của $h$ có $\tilde h(0) = 0$. Hàm này không giảm với $\tilde h(x + 1) = \tilde h(x) + 1$, nên $\lvert \tilde h(x) - x \rvert \le 1$. Có một số $\tilde\beta$ với $\tilde h(\tilde f(x)) = \tilde h(x) + \tilde\beta$ với mỗi $x$ và $\tilde\beta \equiv \beta$ modulo $1$. Vậy $\tilde f^n(0) = n\tilde\beta$ với sai số nhiều nhất $1$, và $\frac1n \tilde f^n(0) \to \tilde\beta$. Giới hạn này modulo $1$ là số quay.
3. Nếu $h$ là một đồng phôi, thì $f = h^{-1} R_\rho h$. Các quỹ đạo của $R_\rho$ trù mật, nên các quỹ đạo của $f$ cũng trù mật, và $f$ là cực tiểu. Nếu $h$ không phải là đồng phôi, thì nó không đơn ánh, vì nó liên tục và toàn ánh trên một không gian compact. Vì $\tilde h$ không giảm, nó là hằng số trên một cung mở $I$ nào đó, và $\mu(I) = 0$. Cho $K$ là tập đóng nhỏ nhất có $\mu(K) = 1$. Nó không gặp $I$. Vì $\mu(f^{-1}K) = 1$, ta có $K \subseteq f^{-1}K$, nên $f(K) \subseteq K$. Vậy $f$ không cực tiểu.
:::

::: solution exr:uqe-linear-term
Nếu $\alpha$ là số hữu tỉ, thì $n^2\alpha$ chỉ nhận hữu hạn giá trị modulo $1$ và không phân bố đều. Vậy $\alpha$ là số vô tỉ. Theo @ex:uqe-squares-again ánh xạ $F(x, y) = (x + \alpha, y + 2x + \alpha)$ là ergodic duy nhất. Theo quy nạp $F^n(x, y) = (x + n\alpha, y + 2nx + n^2\alpha)$. Ta xuất phát tại $(\frac\beta2, 0)$ và được tọa độ thứ hai $n^2\alpha + n\beta$. Cho $f(x, y) = e^{2\pi i l y}$ với $l \ne 0$. Khi đó
$$ \frac1N \sum_{n < N} e^{2\pi i l(n^2\alpha + n\beta)} = A_N f(\tfrac\beta2, 0) . $$
Theo @thm:erg-unique-uniform $A_N f \to \int f \, dm = 0$ đều trên xuyến. Vậy cận trên đúng theo $\beta$ dần tới $0$. Theo tiêu chuẩn Weyl (@thm:erg-weyl) $n^2\alpha + n\beta$ phân bố đều modulo $1$ với mỗi $\beta$.
:::

::: solution exr:uqe-word-count
Mỗi từ của ngôn ngữ có độ dài $l$ xuất hiện trong $\zeta^i(a)$ với mọi $i$ lớn và với cả hai chữ cái $a$, theo bước thứ nhất trong chứng minh của @thm:uqe-substitution.

1. Chọn $n \ge 0$ với $2^n \ge l$ và $2^n < 2l$. Một từ $u$ có độ dài $l$ xuất hiện trong $\zeta^i(a) = \zeta^n(\zeta^{i-n}(a))$, một hàng các khối có độ dài $2^n$. Mỗi từ của ngôn ngữ có thể được kéo dài sang phải trong ngôn ngữ, nên ta có thể giả sử rằng $u$ không bắt đầu trong khối cuối cùng. Vậy $u$ nằm trong $\zeta^n(bc)$ với một từ $bc$ của ngôn ngữ và bắt đầu trong khối thứ nhất. Có nhiều nhất $4$ từ $bc$ và $2^n$ vị trí. Do đó $P(l) \le 4 \cdot 2^n < 8l$.
2. Cho $l \ge 4$. Một từ $u$ có độ dài $l$ xuất hiện trong một $\zeta(z)$ nào đó với $z$ thuộc ngôn ngữ, và nó bắt đầu ở một vị trí chẵn hoặc lẻ. Giả sử cả hai đều có thể xảy ra. Nếu nó bắt đầu ở một vị trí chẵn, thì $u_0 \ne u_1$ và $u_2 \ne u_3$. Nếu nó bắt đầu ở một vị trí lẻ, thì $u_1 \ne u_2$. Vậy $u$ bắt đầu bằng $0101$ hoặc $1010$. Ở một vị trí lẻ, các từ này đến từ $\zeta(111)$ hoặc $\zeta(000)$, nhưng $111$ và $000$ không nằm trong ngôn ngữ. Vậy mỗi $u$ chỉ có một tính chẵn lẻ.
Cho $l = 2j$. Các từ bắt đầu ở vị trí chẵn là các $\zeta(z)$ với $\lvert z \rvert = j$, và có $P(j)$ từ như vậy. Các từ bắt đầu ở vị trí lẻ là các từ $\zeta(z)$ với $\lvert z \rvert = j + 1$ bỏ đi ký hiệu đầu và ký hiệu cuối. Từ $u$ xác định $z$, vì một ký hiệu của một khối xác định khối ấy. Vậy có $P(j + 1)$ từ như vậy. Cho $l = 2j + 1$. Các từ bắt đầu ở vị trí chẵn là các $\zeta(z)$ với $\lvert z \rvert = j + 1$ bỏ đi ký hiệu cuối, và các từ bắt đầu ở vị trí lẻ là các $\zeta(z)$ bỏ đi ký hiệu đầu. Mỗi loại có $P(j + 1)$ từ.
3. Ta có $P(1) = 2$, và cả bốn từ có độ dài $2$ xuất hiện trong $01101001$, nên $P(2) = 4$. Các từ $000$ và $111$ không xuất hiện còn sáu từ kia thì có, nên $P(3) = 6$. Theo phần 2, $P(4) = 4 + 6 = 10$, $P(5) = 2 \cdot 6 = 12$, $P(6) = 6 + 10 = 16$, $P(7) = 2 \cdot 10 = 20$ và $P(8) = 10 + 12 = 22$.
:::

::: solution exr:uqe-skew-k
Cho $f \in L^2(m)$ với $f \circ F = f$ và các hệ số Fourier $c_{(a, b)}$. Vì $e_{(a, b)} \circ F = e^{2\pi i a \alpha} e_{(a + kb, \, b)}$, ta được $c_{(a + kb, b)} = e^{2\pi i a \alpha} c_{(a, b)}$. Nếu $b \ne 0$, thì các vectơ $(a + jkb, b)$ với $j \ge 0$ đều khác nhau, và các hệ số của chúng có cùng môđun. Tổng các bình phương hữu hạn, nên $c_{(a, b)} = 0$. Nếu $b = 0$ và $a \ne 0$, thì $c_{(a, 0)} = e^{2\pi i a \alpha} c_{(a, 0)}$ cho $c_{(a, 0)} = 0$, vì $\alpha$ là số vô tỉ. Vậy $f$ là hằng số, và $m$ là ergodic. Phép quay $R_\alpha$ là ergodic duy nhất, nên $F$ là ergodic duy nhất theo @thm:uqe-furstenberg, và $m$ là độ đo bất biến duy nhất của nó.
:::

::: solution exr:uqe-minimal-torus
Cho $\delta_i = 100^{-i}$. Hình lều $g_i$ có các hệ số góc $\pm s_i$ với $s_i = \frac{2q_i}{\delta_i}$, và $g_i \ne 0$ trên một tập có độ đo nhiều nhất $\delta_i$. Vì $q_i$ là ước của $q_{i+1}$, số $q_i \sum_{j \le i} \frac{1}{q_j}$ là một số nguyên. Phần còn lại $\alpha_i = \sum_{j > i} \frac{1}{q_j}$ thỏa mãn $0 < \alpha_i < \frac{2}{q_{i+1}}$. Số $\alpha$ là số vô tỉ: nếu $b\alpha$ là một số nguyên với $b \ge 1$, thì $b q_i \alpha_i$ là một số nguyên với mỗi $i$, nhưng nó nằm hẳn giữa $0$ và $2b \cdot 1000^{-i-1}$.

1. Ta có $\sum_i \delta_i < \infty$, nên với hầu mọi $x$ chỉ có hữu hạn $i$ mà $g_i(x) \ne 0$ (@prop:mct-borel-cantelli). Vậy $G$ hữu hạn hầu khắp nơi. Hàm $g_i$ có chu kỳ $\frac{1}{q_i}$, nên $g_i(x + \alpha) = g_i(x + \alpha_i)$, và
$$ \lVert g_i \circ R_\alpha - g_i \rVert_\infty \le s_i \alpha_i \le \frac{2 q_i}{\delta_i} \cdot \frac{2}{q_{i+1}} = \frac{4 \cdot 100^i}{1000^{i+1}} \le 10^{-i} . $$
Vậy chuỗi hội tụ đều tới một hàm liên tục $c$, và $c(x) = G(x + \alpha) - G(x)$ hầu khắp nơi. Ta dùng $c$ modulo $1$.
2. Hàm $y - G(x) \bmod 1$ được xác định hầu khắp nơi trên xuyến, và nó bất biến dưới $F$ hầu khắp nơi. Tập mà trên đó nó nằm trong $[0, \frac12)$ có độ đo $\frac12$, khi lấy tích phân theo $y$ trước. Vậy $F$ không ergodic đối với $m$ (@thm:mps-ergodic-forms). Nếu $F$ là ergodic duy nhất, thì độ đo duy nhất của nó sẽ là $m$, và nó sẽ là ergodic theo @thm:uqe-extreme. Vậy $F$ không ergodic duy nhất.
3. Cho $Y \ne \mathbb{T}^2$ là một tập cực tiểu của $F$, một tập tồn tại theo @prop:erg-minimal-exists. Hình chiếu của nó lên tọa độ thứ nhất là đóng và bất biến dưới $R_\alpha$, nên hình chiếu ấy là $\mathbb{T}$. Cho $V_t(x, y) = (x, y + t)$ và $H = \{ t : V_t Y = Y \}$. Đây là một nhóm con đóng của $\mathbb{T}$. Vì $V_t$ giao hoán với $F$, tập $V_t Y$ cũng là cực tiểu, nên nó bằng $Y$ hoặc rời $Y$. Nếu $(x, y), (x, y') \in Y$, thì $V_{y' - y}Y$ gặp $Y$, nên $y' - y \in H$. Vậy $Y \cap (\{x\} \times \mathbb{T}) = \{x\} \times (y + H)$. Nếu $H = \mathbb{T}$, thì $Y = \mathbb{T}^2$, điều mà ta đã loại trừ. Vậy $H$ là một nhóm hữu hạn có một số $l$ phần tử nào đó, $H = \{0, \frac1l, \dots, \frac{l-1}{l}\}$. Khi đó $h(x) = l y$ với $(x, y) \in Y$ được xác định tốt. Đồ thị của nó là ảnh của tập compact $Y$ dưới $(x, y) \mapsto (x, ly)$, nên đồ thị đóng, và $h$ liên tục. Vì $F(Y) \subseteq Y$, ta có $h(x + \alpha) = h(x) + l \, c(x)$. Vậy $h - lG \bmod 1$ bất biến dưới $R_\alpha$ hầu khắp nơi, và theo @thm:mps-rotation nó là một hằng số hầu khắp nơi. Ta trừ hằng số ấy khỏi $h$.
4. Cho $\lVert t \rVert_{\mathbb{Z}}$ là khoảng cách từ $t$ đến số nguyên gần nhất. Cố định $i$, và viết $G = G_1 + g_i + G_2$ với $G_1 = \sum_{j < i} g_j$ và $G_2 = \sum_{j > i} g_j$. Tập $E$ mà trên đó $G_2 \ne 0$ có độ đo nhiều nhất $\sum_{j > i} \delta_j = \frac{\delta_i}{99}$. Đường tròn là hợp của $q_i$ cung có độ dài $\frac{1}{q_i}$, là các chu kỳ của $g_i$. Vậy có một cung $J$ trong số đó với $m(E \cap J) \le \frac{\delta_i}{99 q_i}$.
Trong $J$ cho $P$ là tập mà trên đó $\lVert l g_i(x) - \frac12 \rVert_{\mathbb{Z}} \le \frac18$. Trên mỗi sườn của hình lều, $l g_i$ chạy tuyến tính từ $0$ đến $l$ hoặc ngược lại, nên $P$ là một phần tư của hình lều và $m(P) = \frac{\delta_i}{4q_i}$. Cho $Z$ là tập mà trên đó $g_i = 0$, nên $m(Z) = \frac{1 - \delta_i}{q_i}$. Cả hai đều lớn hơn $m(E \cap J)$. Vậy có $x \in P \setminus E$ và $x' \in Z \setminus E$ với $h(x) = l G(x)$ và $h(x') = l G(x')$ modulo $1$. Khi đó
$$ \lVert h(x) - h(x') \rVert_{\mathbb{Z}} \ge \lVert l g_i(x) \rVert_{\mathbb{Z}} - l \, \lvert G_1(x) - G_1(x') \rvert \ge \frac38 - \frac{l}{q_i} \sum_{j < i} s_j . $$
Với $j < i$ ta có $s_j \le s_{i-1} = 2q_{i-1} 100^{i-1}$, nên tổng cuối chia cho $q_i$ nhiều nhất là $(i - 1) \cdot 2 \cdot 100^{i-1} \cdot 1000^{-i}$, và số này dần tới $0$. Vậy với $i$ lớn có các điểm $x, x'$ cách nhau nhiều nhất $\frac{1}{q_i}$ với $\lVert h(x) - h(x') \rVert_{\mathbb{Z}} \ge \frac14$. Nhưng $h$ liên tục đều, mâu thuẫn. Vậy $F$ là cực tiểu.
:::

::: solution exr:uqe-minimal-subshift
Cho $\ell_i$ là độ dài chung của $A_i$ và $B_i$, nên $\ell_{i+1} = (n_i + 1)\ell_i$. Với $j \ge i$ các từ $A_j$ và $B_j$ là các hàng khối, mỗi khối bằng $A_i$ hoặc $B_i$. Ngôn ngữ là tập các từ xuất hiện trong một $A_i$ hoặc $B_i$ nào đó.

*Tập $X$.* Tập này đóng và $\sigma(X) = X$. Mỗi từ trong hai từ $A_i, B_i$ xuất hiện trong $A_{i+2}$ ở một vị trí bên trong. Thật vậy, $A_{i+2}$ bắt đầu bằng $A_{i+1}A_{i+1}$, vì $n_{i+1} \ge 2$, và $A_{i+1}$ chứa $A_i$ và $B_i$. Từ $A_{i+1}$ thứ nhất kết thúc bằng $B_i$ và từ thứ hai bắt đầu bằng $A_i$, nên cả hai xuất hiện với các chữ cái ở cả hai bên. Lặp lại điều này và dùng tính compact, ta thấy mỗi từ của ngôn ngữ xuất hiện trong một điểm của $X$, và ta có thể đặt nó ở vị trí $0$.

*Cực tiểu.* Một từ $u$ của ngôn ngữ xuất hiện trong $A_i$ hoặc $B_i$ với một $i$ nào đó, nên nó xuất hiện trong cả $A_{i+1}$ và $B_{i+1}$. Một từ $z$ của ngôn ngữ có $\lvert z \rvert \ge 2\ell_{i+1}$ nằm trong một từ $A_j$ hoặc $B_j$ với $j \ge i + 1$, vì các độ dài tăng và mỗi $A_{j'}$ và $B_{j'}$ xuất hiện trong các từ sau đó. Đây là một hàng các khối $A_{i+1}, B_{i+1}$. Vậy $z$ chứa trọn một khối và do đó chứa $u$. Như trong chứng minh của @thm:uqe-substitution, mỗi tập đóng khác rỗng $Y \subseteq X$ với $\sigma(Y) \subseteq Y$ là $X$.

*Hai tỉ lệ.* Cho $a_i$ và $b_i$ là các tỉ lệ của ký hiệu $1$ trong $A_i$ và $B_i$. Khi đó $a_0 = 0$, $b_0 = 1$ và
$$ a_{i+1} = \frac{n_i a_i + b_i}{n_i + 1} , \qquad b_{i+1} = \frac{a_i + n_i b_i}{n_i + 1} , \qquad b_{i+1} - a_{i+1} = \Big( 1 - \frac{2}{n_i + 1} \Big) (b_i - a_i) . $$
Với các số $t_i \in [0, 1]$ ta có $\prod (1 - t_i) \ge 1 - \sum t_i$ theo quy nạp. Vậy $b_i - a_i \ge 1 - \sum_j \frac{2}{n_j + 1} \ge 1 - \sum_{j \ge 0} 2^{-j-2} = \frac12$ với mỗi $i$.

*Không ergodic duy nhất.* Cho $x, x' \in X$ có các từ $A_i$ và $B_i$ ở các vị trí $0, \dots, \ell_i - 1$. Các trung bình của hàm liên tục $1_{[1]}$ với $N = \ell_i$ là $a_i$ tại $x$ và $b_i$ tại $x'$. Chúng khác nhau ít nhất $\frac12$ với mỗi $i$. Vậy các trung bình không hội tụ đều tới một hằng số. Theo @thm:erg-unique-uniform $\sigma$ trên $X$ không ergodic duy nhất, và theo @cor:uqe-one-ergodic nó có ít nhất hai độ đo ergodic.
:::

::: solution exr:uqe-discrepancies
Với $n^2\alpha$, quỹ đạo của tích lệch trong các số nguyên 64 bit là đủ. Với $n^3$ và $n \le 10^6$, một sai số $2^{-64}$ của $\alpha$ sẽ trở thành $10^{18} \cdot 2^{-64} \approx 0.05$. Vậy ta lưu $\alpha \bmod 1$ dưới dạng một bội nguyên của $2^{-128}$ và nhân nó với số nguyên $n^3 < 2^{63}$ modulo $2^{128}$. Khi đó sai số nhỏ hơn $10^{-20}$.

| $N$ | $10^2$ | $10^3$ | $10^4$ | $10^5$ | $10^6$ | hệ số góc |
| --- | --- | --- | --- | --- | --- | --- |
| $n^2\sqrt2$ | $0.0748$ | $0.0195$ | $0.0064$ | $0.0029$ | $0.0006$ | $-0.50$ |
| $n^2\pi$ | $0.0848$ | $0.0570$ | $0.0100$ | $0.0024$ | $0.0006$ | $-0.57$ |
| $n^3\sqrt2$ | $0.0770$ | $0.0383$ | $0.0076$ | $0.0053$ | $0.0025$ | $-0.38$ |

Các hệ số góc là của đường thẳng bình phương tối thiểu ứng với năm điểm. Các điểm ngẫu nhiên có hệ số góc gần $-\frac12$. Với năm giá trị của $N$ hệ số góc không chắc chắn, nên bảng không cho thấy rằng ba dãy có dáng điệu khác nhau.
:::

::: solution exr:uqe-lean
```lean
import Mathlib.Dynamics.Ergodic.MeasurePreserving
import Mathlib.MeasureTheory.Measure.Typeclasses.Probability

open MeasureTheory
open scoped ENNReal

variable {X : Type*} [MeasurableSpace X]

theorem mix_invariant {T : X → X} {μ ν : Measure X}
    (hμ : MeasurePreserving T μ μ) (hν : MeasurePreserving T ν ν)
    (a b : ℝ≥0∞) :
    MeasurePreserving T (a • μ + b • ν) (a • μ + b • ν) := by
  refine ⟨hμ.measurable, ?_⟩
  rw [Measure.map_add _ _ hμ.measurable, Measure.map_smul,
    Measure.map_smul, hμ.map_eq, hν.map_eq]
  all_goals exact hμ.measurable.aemeasurable

theorem mix_probability {μ ν : Measure X} [IsProbabilityMeasure μ]
    [IsProbabilityMeasure ν] {a b : ℝ≥0∞} (h : a + b = 1) :
    IsProbabilityMeasure (a • μ + b • ν) :=
  ⟨by simp [h]⟩
```

Định lý thứ nhất không cần điều kiện nào về $a$ và $b$, và định lý thứ hai chỉ cần $a + b = 1$. Trong Mathlib, `MeasurePreserving T μ μ` nói rằng $T$ đo được và rằng độ đo ảnh của $\mu$ là $\mu$. Mã đã được kiểm tra bằng Lean 4.36.0 và Mathlib.
:::
