---
title: "Công thức đơn điệu"
source: content/N20-geometric-measure-theory/10-varifolds-allard/04-vrfd-monotonicity.md
source_hash: "5b82a803"
translator: agent
reviewed_by: ""
---

Cho $V$ là dừng, và hãy xem khối lượng trong các hình cầu quanh một điểm $x$. Với một mặt phẳng qua $x$, nó là $\omega_m r^m$. Với một varifold dừng, thương của khối lượng và $r^m$ không giảm khi $r$ tăng. Chỉ một sự kiện này kiểm soát các mật độ, các cận dưới cho diện tích, và các giới hạn. Chứng minh dịch chuyển không gian dọc theo các tia từ $x$.

::: theorem thm:vrfd-monotonicity (Công thức đơn điệu) {lean="none: Mathlib has no varifolds"}
Cho $V$ là một varifold trong $U$ với độ cong trung bình bị chặn bởi $\Lambda$, cho $x \in U$ và $B(x, R) \subset U$. Khi đó
$$ r \mapsto e^{\Lambda r} \, r^{-m} \, \lVert V \rVert(B(x, r)) $$ {#eq:vrfd-quotient}
không giảm trên $(0, R)$. Với $0 < \rho < \sigma < R$, độ tăng của nó từ $\rho$ tới $\sigma$ ít nhất là
$$ \int_{(B(x, \sigma) \setminus B(x, \rho)) \times \mathbf{G}(n, m)} \frac{|P_{S^\perp}(y - x)|^2}{|y - x|^{m + 2}} \, dV(y, S) . $$ {#eq:vrfd-increase}
Nếu $V$ là dừng thì độ tăng của $r^{-m} \lVert V \rVert(B(x, r))$ bằng @eq:vrfd-increase.
:::

Ta gọi đây là **công thức đơn điệu cho diện tích**. Hàm dưới dấu tích phân bằng $0$ ở nơi mặt phẳng tiếp xúc chứa hướng tới $x$. Vậy thương là hằng khi mặt gồm các tia từ $x$.

::: proof
Cho $x = 0$ và $\mu = \lVert V \rVert$. Cho $\gamma \colon \mathbb{R} \to [0, 1]$ thuộc lớp $C^1$ và không tăng, với $\gamma = 1$ trên $(-\infty, \frac12]$ và $\gamma = 0$ trên $[1, \infty)$. Với $0 < r < R$, lấy trường $X(y) = \gamma(\frac{|y|}{r}) y$. Nó thuộc lớp $C^1$, và giá của nó nằm trong $\overline{B}(0, r) \subset U$. Cho
$$ q(y, S) = \frac{|P_{S^\perp} y|^2}{|y|^2} \quad (q = 0 \text{ với } y = 0) , \qquad I(r) = \int \gamma \Big( \frac{|y|}{r} \Big) d\mu , \qquad J(r) = \int \gamma \Big( \frac{|y|}{r} \Big) q \, dV . $$

*Divergence.* Ta có $\operatorname{div}_S y = m$ và $y \cdot P_S y = |P_S y|^2 = |y|^2(1 - q)$. Vậy
$$ \operatorname{div}_S X = m \gamma \Big( \frac{|y|}{r} \Big) + \gamma' \Big( \frac{|y|}{r} \Big) \frac{|y|}{r} (1 - q) = m \gamma \Big( \frac{|y|}{r} \Big) - (1 - q) \, r \, \frac{\partial}{\partial r} \gamma \Big( \frac{|y|}{r} \Big) . $$
Đạo hàm theo $r$ bị chặn khi $r$ thuộc một đoạn compact, nên ta có thể lấy tích phân:
$$ \delta V(X) = m I(r) - r I'(r) + r J'(r) . $$ {#eq:vrfd-derivative-identity}

*Bất đẳng thức.* Từ @eq:vrfd-derivative-identity ta được $(r^{-m} I)' = r^{-m} J' - r^{-m-1} \delta V(X)$. Theo @eq:vrfd-bounded-curvature, $|\delta V(X)| \le \Lambda \int \gamma(\frac{|y|}{r}) |y| \, d\mu \le \Lambda r I(r)$. Do đó
$$ \big( e^{\Lambda r} r^{-m} I(r) \big)' \ge e^{\Lambda r} r^{-m} J'(r) \ge r^{-m} J'(r) \ge 0 , $$ {#eq:vrfd-smooth-monotone}
vì $\gamma(\frac{|y|}{r})$ không giảm theo $r$. Nếu $\delta V = 0$ thì $(r^{-m} I)' = r^{-m} J'$.

*Lấy tích phân.* Lấy tích phân @eq:vrfd-smooth-monotone từ $\rho$ tới $\sigma$. Vế phải là $\int g \, q \, dV$ với
$$ g(y) = \int_\rho^\sigma r^{-m} \frac{\partial}{\partial r} \gamma \Big( \frac{|y|}{r} \Big) dr = \Big[ r^{-m} \gamma \Big( \frac{|y|}{r} \Big) \Big]_{r = \rho}^{r = \sigma} + m \int_\rho^\sigma r^{-m-1} \gamma \Big( \frac{|y|}{r} \Big) dr . $$

*Giới hạn.* Lấy một dãy hàm $\gamma$ tăng tới hàm chỉ thị của $(-\infty, 1)$. Ta chỉ dùng tính chất $\gamma = 1$ ở gần $0$, nên đoạn chuyển tiếp có thể nằm sát $1$. Khi đó $I(r) \to \mu(B(0, r))$ với *mỗi* $r \in (0, R)$. Các hàm $g$ bị chặn bởi $3 \rho^{-m}$ và bằng $0$ ở ngoài $B(0, \sigma)$. Giới hạn của chúng là $0$ với $|y| < \rho$ và với $|y| \ge \sigma$. Với $\rho \le |y| < \sigma$, nó là $\sigma^{-m} + (|y|^{-m} - \sigma^{-m}) = |y|^{-m}$. Vậy $\int g q \, dV$ tiến tới @eq:vrfd-increase theo hội tụ bị trội.
:::

@fig:vrfd-monotonicity cho thấy thương này cho ba mặt.

::: figure fig:vrfd-monotonicity {fig=n20-vrfd-monotonicity width=0.95}
Thương $\frac{\lVert V \rVert(B(x, r))}{\pi r^2}$ cho ba mặt dừng trong không gian. Với một mặt phẳng, nó là $1$. Với mặt dây xích và một điểm ở cổ của nó, thương tăng từ $1$ tới $2$. Với ba nửa mặt phẳng và một điểm cách cạnh chung một khoảng $1$, thương là $1$ cho tới $r = 1$, rồi nó tăng tới $\frac32$.
:::

::: corollary cor:vrfd-density (Mật độ và giá) {lean="none: Mathlib has no varifolds"}
Cho $V$ có độ cong trung bình bị chặn bởi $\Lambda$ trong $U$.

1. Tại mỗi $x \in U$, mật độ $\Theta^m(\lVert V \rVert, x)$ tồn tại và hữu hạn. Nếu $B(x, r) \subset U$ thì $\lVert V \rVert(B(x, r)) \ge e^{-\Lambda r} \, \Theta^m(\lVert V \rVert, x) \, \omega_m r^m$.
2. Mật độ nửa liên tục trên: $x_j \to x$ trong $U$ kéo theo $\limsup_j \Theta^m(\lVert V \rVert, x_j) \le \Theta^m(\lVert V \rVert, x)$.
3. Giả sử $\Theta^m(\lVert V \rVert, x) \ge 1$ với $\lVert V \rVert$-hầu hết mọi $x$, chẳng hạn khi $V$ là một varifold nguyên. Khi đó điều này đúng tại mỗi điểm $x$ của giá của $\lVert V \rVert$, và
$$ \lVert V \rVert(B(x, r)) \ge e^{-\Lambda r} \omega_m r^m \qquad \text{nếu } B(x, r) \subset U . $$ {#eq:vrfd-lower-mass}
Giá $M$ có độ đo $\mathcal{H}^m$ hữu hạn trên các tập con compact của $U$, và một $V$ nguyên là $\mathbf{v}(M, \Theta^m(\lVert V \rVert, \cdot))$.
:::

::: proof
Cho $\mu = \lVert V \rVert$. *Phần 1.* Thương @eq:vrfd-quotient có giới hạn khi $r \to 0$, và $e^{\Lambda r} \to 1$. Vậy $\frac{\mu(B(x, r))}{\omega_m r^m}$ có cùng giới hạn, sai khác nhân tử $\omega_m$. Các hình cầu đóng cho cùng giới hạn, vì $B(x, r) \subset \overline{B}(x, r) \subset B(x, (1 + \varepsilon) r)$ với mỗi $\varepsilon > 0$. Giới hạn này không quá thương tại $r$. Với $B(x, r) \subset U$, hãy dùng các bán kính tăng tới $r$.

*Phần 2.* Cho $B(x, 2r) \subset U$ và $|x_j - x| < r$. Theo phần 1, ta có
$$ \Theta^m(\mu, x_j) \, \omega_m r^m \le e^{\Lambda r} \mu(B(x_j, r)) \le e^{\Lambda r} \mu \big( B(x, r + |x_j - x|) \big) . $$
Khi $j \to \infty$, vế phải tiến tới một số không quá $e^{\Lambda r} \mu(\overline{B}(x, r))$. Chia cho $\omega_m r^m$ rồi cho $r \to 0$.

*Phần 3.* Các điểm có mật độ ít nhất $1$ trù mật trong giá, vì mỗi hình cầu quanh một điểm của giá có trọng lượng dương. Theo phần 2, mọi điểm của giá có mật độ ít nhất $1$, và phần 1 cho @eq:vrfd-lower-mass. Theo @thm:hcov-density-comparison, $\mathcal{H}^m(M \cap K) \le \mu(K) < \infty$ với $K$ compact. Cho $V = \mathbf{v}(M', \theta)$ là nguyên. Sai khác một tập có độ đo không, $M'$ là tập các điểm có mật độ dương. Vậy nó là một tập con của $M$, sai khác một tập có độ đo không, và mọi điểm của $M$ có mật độ dương.
:::

Một varifold khả trường có thể trù mật mà không lấp đầy gì cả, như trong @ex:rcfb-dense. Phần 3 loại trừ điều này cho một varifold nguyên với độ cong trung bình bị chặn: nó sống trên một tập đóng có diện tích hữu hạn địa phương. Phần 3 cũng nói về một mặt dừng với số bội nguyên, đi qua tâm của một hình cầu và không có biên ở bên trong. Mặt đó có diện tích ít nhất bằng diện tích của một hình tròn phẳng.

::: example ex:vrfd-three-halves (Ba nửa mặt phẳng)
Cho $V$ gồm ba nửa mặt phẳng trong $\mathbb{R}^3$ với một cạnh chung và với các góc $120°$. Nó là dừng theo @ex:vrfd-rays. Một hình cầu quanh một điểm của cạnh chung chứa ba nửa hình tròn, nên mật độ ở đó là $\frac32$. Ở ngoài cạnh chung, mật độ là $1$ trên các tấm.

Đây không phải là một số nguyên, nhưng $V$ vẫn là một varifold nguyên. Định nghĩa chỉ đòi hỏi các số nguyên tại hầu hết mọi điểm, và cạnh chung có độ đo $\mathcal{H}^2$ bằng không. Mật độ $\frac32$ tại cạnh chung ít nhất bằng giới hạn của các mật độ $1$ ở gần đó. Vậy ví dụ này cho thấy một bước nhảy theo chiều mà phần 2 của @cor:vrfd-density cho phép.
:::

::: example ex:vrfd-catenoid (Thương cho một mặt dây xích)
Mặt dây xích $x_1^2 + x_2^2 = \cosh^2 x_3$ có $\vec H = 0$. Lấy điểm $p = (1, 0, 0)$ ở cổ. Trong tọa độ trụ, phần tử diện tích là $\cosh^2 z \, d\omega \, dz$. Điểm $(\cosh z \cos \omega, \cosh z \sin \omega, z)$ nằm trong $B(p, r)$ nếu $\cosh^2 z - 2 \cosh z \cos \omega + 1 + z^2 < r^2$. Chương trình `CatenoidRatio` của gói `varifolds` giải bất đẳng thức này theo $\omega$ rồi lấy tích phân theo $z$:

| $r$ | $0.1$ | $1$ | $2$ | $5$ | $10$ | $20$ |
| --- | --- | --- | --- | --- | --- | --- |
| thương | $1.001$ | $1.113$ | $1.455$ | $1.749$ | $1.875$ | $1.948$ |

Khi $r \to 0$, mặt trông giống mặt phẳng tiếp xúc của nó. Khi $r \to \infty$, hai nửa trông giống hai mặt phẳng song song, và chúng tiến lại gần nhau sau khi chia cho $r$: độ cao chỉ tăng cỡ $\log r$. Vậy giới hạn là $2$.
:::

::: check chk:vrfd-monotonicity
1. Trong chứng minh, tính chất nào của $\gamma$ cho $J' \ge 0$?
2. Một varifold nguyên dừng trong $B(0, 1)$ có khối lượng $1.9 \, \omega_m$. Điểm $0$ có thể có những mật độ nào?
3. Cho $V = \mathcal{H}^2 \llcorner D \otimes \delta_S$ với một hình tròn $D \subset \mathbb{R}^2$ và một đường thẳng $S$, với $n = 2$ và $m = 1$. Tại các điểm của $D$, $V$ có mật độ nào? Trong phần trong của $D$, $V$ có dừng không?
:::
