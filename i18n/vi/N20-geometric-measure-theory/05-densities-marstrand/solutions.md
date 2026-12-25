---
title: "Lời giải"
source: content/N20-geometric-measure-theory/05-densities-marstrand/solutions.md
source_hash: "bfa8362e"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:mdns-opening
1. Ta có $q(0, 1) = 2^{-s} = 0.6458$, và $q(0, \frac23) = \frac12 (\frac34)^s = 4^{-s} = 0.4170$.
2. Phần của $C$ trong $[0, \frac13]$ là $\frac13 C$, và nó mang một nửa khối lượng. Mẫu số cũng giảm một nửa, vì $3^{-s} = \frac12$.
3. Với $r > 1$, hình cầu chứa toàn bộ $C$, nên $q(0, r) = (2r)^{-s}$. Mật độ là một giới hạn khi $r \to 0$, và chỉ các bán kính nhỏ mới quan trọng.
:::

::: answer chk:mdns-density
1. Mật độ đó là $1$. Một hình cầu nhỏ quanh đỉnh chứa hai đoạn thẳng có độ dài $r$, nên thương là $\frac{2r}{2r}$.
2. Ở chỗ chọn các chỉ số $i_1, i_2, \dots$ có $x \in F_k$. Khi đó $F_k$ nằm trong hình cầu quanh $x$.
3. Không. Mật độ trên không quá $1$ tại hầu hết mọi điểm theo @cor:hcov-density-bounds, và mật độ dưới không lớn hơn mật độ trên.
:::

::: answer chk:mdns-tangent-measures
1. Ta có $\operatorname{Tan}(\mu, x) = \{ c \, \delta_0 : c > 0 \}$, trong đó $\delta_0$ là khối lượng điểm tại $0$. Mọi ảnh phóng to tại $x$ là cùng một bội của $\delta_0$.
2. Giới hạn $\nu$ có thể là $0$. Khi đó nó không phải là một độ đo tiếp xúc, và cách chọn $c_j = r_j^{-s}$ không phải là cách chọn đúng cho dãy này.
3. Các điểm $a_j$ có các độ đo xấu riêng của chúng, phụ thuộc vào $j$. Trong một tập nhỏ $\mathcal{D}_l$, tất cả các độ đo này đều gần $\nu_{y,1}$. Điều này cho một mâu thuẫn chung cho mọi $j$ lớn.
:::

::: answer chk:mdns-marstrand
1. Ở bước khởi đầu của phép quy nạp. Trong $\mathbb{R}^0$, mọi hình cầu có cùng khối lượng, và khối lượng này chỉ có dạng $c r^s$ khi $s = 0$. Hai bổ đề cũng có giả thiết này.
2. Phép thứ nhất được thực hiện tại một điểm $y$ mà một hình cầu nằm ngoài giá chạm vào. Nó cho một độ đo đều ở một phía của một siêu phẳng. Phép thứ hai đưa giá vào trong siêu phẳng.
3. Vế trái. Với $|y|$ nhỏ, một bội của $|y|$ lớn hơn một bội của $|y|^2$. Vậy điều như thế bị loại trừ.
:::

::: answer chk:mdns-uniform
1. Giá trị đó là $\frac{4\pi}{3} r^3$, chừng nào hình cầu chưa chạm đến tầng kia.
2. Với $r \ge \sqrt2$. Bình phương khoảng cách đến một điểm của tầng dưới là $2(\varrho - 1)^2 + 2 \varrho v + 4 \varrho = 2 \varrho^2 + 2 + 2 \varrho v \ge 2$, với đẳng thức chỉ tại đỉnh.
3. Tập bốn góc với $m = 1$. Độ đo của nó có mật độ dưới dương theo @prop:mdns-self-similar và mật độ trên hữu hạn, và nó thuần túy không khả trường theo @thm:rcfb-four-corner.
:::

::: answer chk:mdns-frostman
1. Với $0 < s \le \frac{\log 2}{\log 3}$. Với trường hợp dấu bằng, xem @exr:mdns-cantor-energy, và các số mũ nhỏ hơn cho các cận yếu hơn khi $r \le 1$. Một $s$ lớn hơn là không thể theo @thm:mdns-frostman.
2. Một tập mở bị chặn có khoảng cách dương đến $A$ có độ đo $0$ với mọi $k$ lớn, và do đó cũng có độ đo không đối với giới hạn. Phần bù của tập đóng $A$ là một hợp đếm được của các tập như vậy.
3. Với $x = L u$ ta được $I_{1/2} = L^2 L^{-1/2} \cdot \frac83 = \frac83 L^{3/2}$.
:::

::: answer chk:mdns-projections
1. Ở khẳng định $c_t < \infty$. Hàm $|\cos \theta|^{-t}$ chỉ khả tích ở gần $\frac{\pi}{2}$ khi $t < 1$.
2. Chỉ hướng $\theta$ trực giao với đoạn thẳng là ngoại lệ, và hình chiếu theo hướng này là một điểm. Tập các hướng ngoại lệ có số chiều $0$. Mệnh đề cho cận $u$ với mọi $u > 0$, và ở đây điều này kéo theo $0$, vì tập này là như nhau với mọi $u \in (0, 1]$.
3. Không. Nó nói rằng độ dài là dương. Một tập compact có độ dài dương không nhất thiết chứa một khoảng.
:::

::: answer chk:mdns-furstenberg
1. Nếu $\dim_H A \le 1$ thì với $u = \dim_H A$, cả hai cận đều là $u$. Với $u > 0$ nhỏ hơn, cận tốt nhất nhỏ hơn cận kia, vì $2u - \dim_H A < u$. Nếu $\dim_H A > 1$ thì chúng không bằng nhau với $u > 0$ nào.
2. Các số hạng là $1.5$, $1.25$ và $1.5$. Số hạng ở giữa là nhỏ nhất.
3. Mặt phẳng chứa mọi đường thẳng, và họ này có số chiều $2$. Vậy $\mathbb{R}^2$ thỏa mãn định nghĩa với mọi $s \le 1$ và $t \le 2$. Một đường thẳng $E$ gặp mỗi đường thẳng khác tại không quá một điểm. Chỉ họ có một phần tử duy nhất $E$ cho $\dim_H(E \cap \ell) > 0$, và họ này có số chiều $0$. Vậy $E$ không thỏa mãn định nghĩa với $t > 0$ nào.
:::

::: answer chk:mdns-computing
1. Các phần dư là $\frac{5}{36}, \frac{5}{12}, \frac14, \frac34$, rồi lại là $\frac14$. Vậy có $4$ phần dư khác nhau.
2. Các phần dư là $\frac{1}{10}, \frac{3}{10}, \frac{9}{10}, \frac{7}{10}, \frac{1}{10}$, với các chữ số $0, 0, 2, 2$. Vậy $F(\frac{1}{10}) = \frac18 + \frac{1}{16} + \frac{1}{16} F(\frac{1}{10})$, và $F(\frac{1}{10}) = \frac15$.
3. Các cặp này cho $\infty$, vì mỗi đầu mút có khối lượng dương. Độ đo $\nu$ không có khối lượng điểm, nên các cặp $x = y$ tạo thành một tập có độ đo không đối với $\nu \times \nu$.
:::

## Bài tập

::: solution exr:mdns-three-radii
Các khối lượng là $F(\frac19) = \frac14$, $F(\frac29) = \frac14$ và $F(\frac13) = \frac12$. Với $9^s = 4$ và $3^s = 2$ ta được
$$ \begin{gathered} q(0, \tfrac19) = \tfrac14 \big( \tfrac92 \big)^s = 2^{-s} = 0.6458 , \quad q(0, \tfrac29) = \tfrac14 \big( \tfrac94 \big)^s = 4^{-s} = 0.4170 , \\ q(0, \tfrac13) = \tfrac12 \big( \tfrac32 \big)^s = 2^{-s} = 0.6458 . \end{gathered} $$
Đây là hai giá trị cực trị của @eq:mdns-extremes.
:::

::: solution exr:mdns-three-segments
Tại đầu mút chung, một hình cầu nhỏ chứa ba đoạn thẳng có độ dài $r$, nên mật độ là $\frac{3r}{2r} = \frac32$. Tại ba đầu mút còn lại, mật độ là $\frac12$. Tại mọi điểm khác của $E$, một hình cầu nhỏ chứa một đoạn thẳng có độ dài $2r$, và mật độ là $1$. Bốn điểm ngoại lệ tạo thành một tập có độ đo không đối với $\mathcal{H}^1$. Vậy $E$ chính quy.
:::

::: solution exr:mdns-point-mass
Cho $\mu = m \, \delta_a$ với $m > 0$. Độ đo tích $\mu \times \mu$ là khối lượng $m^2$ đặt tại cặp $(a, a)$, và ở đó $|x - y|^{-s} = \infty$. Vậy $I_s(\mu) = \infty$ với mọi $s > 0$. Với $\mu = m \, \delta_a + \rho$, năng lượng ít nhất bằng phần đến từ cặp $(a, a)$, nên nó cũng là $\infty$. Năng lượng hữu hạn loại trừ các khối lượng điểm.
:::

::: solution exr:mdns-segment-projection
Các điểm của $A$ là $x_0 + t (\cos \alpha, \sin \alpha)$ với $0 \le t \le 1$. Vậy $p_\theta(x) = p_\theta(x_0) + t \cos(\theta - \alpha)$, và $p_\theta(A)$ là một đoạn có độ dài $|\cos(\theta - \alpha)|$. Số chiều là $1$ nếu $\cos(\theta - \alpha) \ne 0$. Với hướng duy nhất $\theta \in [0, \pi)$ trực giao với $A$, hình chiếu là một điểm, với độ dài $0$ và số chiều $0$.
:::

::: solution exr:mdns-square-corner
*Diện tích.* Độ đo $r^{-2} \mu_{0,r}$ là độ đo Lebesgue trên $[0, \frac1r]^2$. Khi $r \to 0$, nó hội tụ tới độ đo Lebesgue trên góc phần tư $W = [0, \infty)^2$. Theo @prop:mdns-tangent-exists, $\operatorname{Tan}(\mu, 0) = \{ c \, \mathcal{L}^2 \llcorner W : c > 0 \}$, trong đó $\mathcal{L}^2$ là độ đo Lebesgue. Nó không đều: một hình cầu quanh $0$ có khối lượng $\frac{\pi}{4} r^2$, và một hình cầu nhỏ quanh một điểm trong của $W$ có khối lượng $\pi r^2$.

*Độ dài.* Ở gần $0$, biên gồm hai đoạn thẳng trên các trục. Như trong @ex:mdns-corner, $\operatorname{Tan}(\mu, 0) = \{ c \, \mathcal{H}^1 \llcorner V : c > 0 \}$ với $V$ là hợp của hai tia $[0, \infty) \times \{ 0 \}$ và $\{ 0 \} \times [0, \infty)$. Nó không đều. Hình cầu bán kính $\sqrt2$ quanh $0$ có độ dài $2\sqrt2 = 2.83$. Hình cầu cùng bán kính quanh $(1, 0)$ có độ dài $(\sqrt2 + 1) + 1 = 3.41$.
:::

::: solution exr:mdns-line-uniform
Cho $\nu$ là $1$-đều trên $\mathbb{R}$ với hằng số $c$. Giả sử $\operatorname{supp} \nu \ne \mathbb{R}$. Khi đó trường hợp thứ hai trong chứng minh của @thm:mdns-marstrand cho một độ đo $1$-đều trên một điểm, và độ đo như vậy không tồn tại. Vậy $\operatorname{supp} \nu = \mathbb{R}$, và mỗi đoạn $[a, b]$ với $a < b$ là một hình cầu quanh một điểm của giá. Do đó $\nu([a, b]) = \frac c2 (b - a)$, và $\nu$ bằng $\frac c2$ lần độ đo Lebesgue.

Với độ đo đếm của $\mathbb{Z}$, hình cầu $\overline{B}(k, r)$ quanh một số nguyên $k$ có khối lượng $2 \lfloor r \rfloor + 1$. Khối lượng này không phụ thuộc vào $k$, nên độ đo phân bố đều. Với $r < 1$, khối lượng là $1$. Nó không có dạng $c r^s$ với $s > 0$.
:::

::: solution exr:mdns-uniform-support
Cho $c$ là hằng số của $\nu$ và $t = c/\omega_s$. Với $x \in S$, thương $\nu(\overline{B}(x, r))/(\omega_s r^s)$ là $t$ với mọi $r$, nên $\Theta^s(\nu, x) = t$. Tập $A = S \cap \overline{B}(x, r)$ compact, và nó có khối lượng $c r^s \in (0, \infty)$. Theo @thm:hcov-density-comparison ta có
$$ t \, \mathcal{H}^s(A) \le \nu(A) \le 2^s t \, \mathcal{H}^s(A) . $$
Vậy $0 < \mathcal{H}^s(A) < \infty$, và $\dim_H A = s$. Tập $S$ là hợp của các tập $S \cap \overline{B}(x, k)$ với $k \ge 1$. Theo @prop:haus-countable-stability, $\dim_H S = s$.
:::

::: solution exr:mdns-lower-upper
Theo @sec:mdns-opening, mật độ dưới là $\liminf_{r \to 0} q(x, r)$. Cho $L \ge 1$. Ta chứng minh rằng hầu hết mọi $x \in C$ có vô số vị trí $m$ mà ngay sau đó là $L$ chữ số $0$. Lấy các khối rời nhau gồm các vị trí $M + (i - 1)L + 1, \dots, M + iL$ với $i = 1, \dots, J$. Xét các đoạn ở bước $M + JL$ mà không khối nào trong các khối này gồm toàn chữ số không. Chúng có tổng khối lượng $(1 - 2^{-L})^J$. Số này tiến tới $0$ khi $J \to \infty$. Vậy với mỗi $M$, hầu hết mọi $x$ có một khối như vậy, gồm toàn chữ số không, ở sau vị trí $M$. Hợp của các tập có độ đo không ứng với mọi $M$ và $L$ là một tập có độ đo không.

Cho $x$ có các chữ số $0$ tại các vị trí $m + 1, \dots, m + L$. Gọi $a$ là đầu mút trái của đoạn ở bước $m$ chứa $x$. Khi đó $0 \le x - a \le 3^{-m-L}$. Đặt
$$ r = \tfrac23 \cdot 3^{-m} - 3^{-m-L} . $$
Ở bên phải, $x + r \le a + \frac23 \cdot 3^{-m}$. Vậy hình cầu gặp nửa bên phải của đoạn tại không quá một điểm. Ở bên trái $a$ có một khoảng trống có độ dài ít nhất $3^{-m} > r$. Vậy hình cầu có khối lượng không quá $\frac12 \cdot 2^{-m}$. Với $(3^{-m})^s = 2^{-m}$ ta được
$$ q(x, r) \le \frac{2^{-m}/2}{(2r)^s} = \frac12 \Big( \frac43 - 2 \cdot 3^{-L} \Big)^{-s} . $$
Điều này đúng với vô số $m$, nên nó cho một cận trên của mật độ dưới. Cho $L \to \infty$. Cận này tiến tới $\frac12 (\frac34)^s = 4^{-s}$.

Theo @exr:hcov-cantor-densities, mật độ trên là $(\frac34)^s = 2 \cdot 4^{-s}$ tại hầu hết mọi điểm. Vậy hai mật độ khác nhau ít nhất một nhân tử là $2$.
:::

::: solution exr:mdns-sum-uniform
1. Cho $S$ là giá chung, và cho $c_1$, $c_2$ là các hằng số. Giá của tổng là $S$, và với $x \in S$, hình cầu $\overline{B}(x, r)$ có khối lượng $(c_1 + c_2) r^s$.
2. Một hình cầu quanh một điểm của một trong hai đường thẳng có khối lượng $2r$ với $r < 1$. Với $r \ge 1$, nó có khối lượng $2r + 2 \sqrt{r^2 - 1}$. Khối lượng này không phụ thuộc vào điểm, nên tổng phân bố đều. Nó không $1$-đều, vì thương với $r$ không phải là hằng số.
3. Quanh giao điểm, hình cầu có khối lượng $4r$. Quanh một điểm khác, nó có khối lượng $2r$ với $r$ nhỏ. Vậy tổng không phân bố đều, và không $1$-đều.
:::

::: solution exr:mdns-energy-levels
Với mọi $x, y$ ta có $|x - y|^{-s} = s \int_{|x - y|}^\infty r^{-s-1} \, dr$, cả khi $x = y$, vì khi đó hai vế đều là $\infty$. Theo @thm:fub-tonelli, ta có thể đổi thứ tự các tích phân theo $r$ và $y$:
$$ \int \frac{d\mu(y)}{|x - y|^s} = s \int_0^\infty \mu \{ y : |x - y| \le r \} \, \frac{dr}{r^{s+1}} . $$
Lấy tích phân theo $x$. Ta được công thức cần chứng minh.

Cho $I_s(\mu) < \infty$. Khi đó với $\mu$-hầu hết mọi $x$, tích phân bên trong hữu hạn. Với một $x$ như vậy, tích phân trên $[r, 2r]$ tiến tới $0$ khi $r \to 0$. Khối lượng của hình cầu tăng theo bán kính, nên
$$ s \int_r^{2r} \frac{\mu(\overline{B}(x, \varrho))}{\varrho^{s+1}} \, d\varrho \ge \mu(\overline{B}(x, r)) \, \big( r^{-s} - (2r)^{-s} \big) = (1 - 2^{-s}) \, \frac{\mu(\overline{B}(x, r))}{r^s} . $$
Do đó $r^{-s} \mu(\overline{B}(x, r)) \to 0$.
:::

::: solution exr:mdns-product-energy
Với $z = (x, y) \in \mathbb{R}^n \times \mathbb{R}^k$ ta có $|z| \ge |x|$ và $|z| \ge |y|$. Vậy $|z|^{-(s+t)} = |z|^{-s} |z|^{-t} \le |x|^{-s} |y|^{-t}$, trong đó một số không ở mẫu số cho $\infty$. Theo @thm:fub-tonelli ta có
$$ I_{s+t}(\mu \times \nu) \le \int \int \int \int \frac{d\mu(x) \, d\mu(x') \, d\nu(y) \, d\nu(y')}{|x - x'|^s \, |y - y'|^t} = I_s(\mu) \, I_t(\nu) . $$

Cho $A$ và $B$ compact và khác rỗng. Nếu cả hai số chiều đều dương, cho $0 < s < \dim_H A$ và $0 < t < \dim_H B$. Theo @cor:mdns-energy-dimension, có các độ đo hữu hạn $\mu \ne 0$ trên $A$ và $\nu \ne 0$ trên $B$ với các năng lượng $I_s(\mu)$ và $I_t(\nu)$ hữu hạn. Độ đo $\mu \times \nu$ tập trung trên tập compact $A \times B$ và có năng lượng bậc $s + t$ hữu hạn. Vậy $\dim_H(A \times B) \ge s + t$. Bây giờ cho $s$ và $t$ tăng tới hai số chiều. Nếu một số chiều là $0$, chẳng hạn $\dim_H B = 0$, thì bản sao đẳng cự $A \times \{ b \}$ của $A$ trong $A \times B$ cho bất đẳng thức.
:::

::: solution exr:mdns-infinite-measure
Theo @exr:mdns-energy-levels, có một tập Borel $A' \subset A$ với $\mu(A') = \mu(A) > 0$ và $\Theta^{*s}(\mu, x) = 0$ với mọi $x \in A'$. Với mọi $t > 0$, phần thứ hai của @thm:hcov-density-comparison cho $\mu(A') \le 2^s t \, \mathcal{H}^s(A')$. Vậy $\mathcal{H}^s(A') \ge \frac{\mu(A')}{2^s t}$ với mọi $t > 0$. Cho $t \to 0$. Khi đó $\mathcal{H}^s(A) \ge \mathcal{H}^s(A') = \infty$.
:::

::: solution exr:mdns-four-corner
1. Với $r < 3$, hình tròn $\overline{B}(0, \frac r4)$ có bán kính nhỏ hơn $\frac34$. Vậy nó chỉ gặp hình vuông mức một tại $0$. Ở đó $F$ là $\frac14 F$ với một phần tư khối lượng. Do đó $\lambda(\overline{B}(0, \frac r4)) = \frac14 \lambda(\overline{B}(0, r))$, và thương với $2 \cdot \frac r4$ là $Q(r)$.

2. Hình vuông $[0, \frac14]^2$ nằm trong hình tròn bán kính $\frac34$. Các hình vuông khác gặp hình tròn này nhiều nhất là tại hai điểm $(\frac34, 0)$ và $(0, \frac34)$, và hai điểm này không có khối lượng. Vậy $Q(\frac34) = \frac14/\frac32 = \frac16$. Số $\frac{\sqrt{17}}{4} = 1.0308$ là khoảng cách từ $0$ đến $(1, \frac14)$, điểm xa $0$ nhất của hình vuông $[\frac34, 1] \times [0, \frac14]$. Vậy hình tròn này chứa ba hình vuông, và $Q(\frac{\sqrt{17}}{4}) \ge \frac34 / \frac{\sqrt{17}}{2} = \frac{3}{2\sqrt{17}} = 0.3638$.

   Theo phần 1, cả hai giá trị trở lại tại các bán kính chia cho $4^k$. Độ đo $\mathcal{H}^1 \llcorner F$ là $\mathcal{H}^1(F) \, \lambda$ với $0 < \mathcal{H}^1(F) < \infty$. Vậy mật độ dưới của nó tại $0$ không quá $\frac16 \mathcal{H}^1(F)$, và mật độ trên của nó ít nhất là $0.3638 \, \mathcal{H}^1(F)$. Mật độ không tồn tại.

3. Hàm `Corner` trong `examples/N20/densities` bắt đầu với hình vuông đơn vị. Nếu một hình vuông nằm trong hình tròn thì hàm cộng khối lượng của nó. Nếu đường tròn cắt hình vuông thì hàm tiếp tục với bốn hình vuông nhỏ hơn. Ở mức cuối cùng, các hình vuông bị cắt cho hiệu giữa cận dưới và cận trên. Một lưới các bán kính trong một chu kỳ cho giá trị nhỏ nhất $0.167$ và giá trị lớn nhất $0.364$. Đó là hai giá trị của phần 2.
:::

::: solution exr:mdns-cantor-energy
Với $r \ge 1$, khối lượng không quá $1 \le 4 r^s$. Cho $3^{-k-1} \le r < 3^{-k}$ với $k \ge 0$. Các đoạn ở bước $k$ có độ dài $3^{-k}$, và các khoảng trống giữa chúng dài ít nhất bằng độ dài này. Một đoạn gặp ba đoạn trong số đó có độ dài ít nhất $3 \cdot 3^{-k}$. Hình cầu có độ dài $2r < 2 \cdot 3^{-k}$, nên nó gặp không quá hai đoạn trong số đó. Do đó
$$ \nu(\overline{B}(x, r)) \le 2 \cdot 2^{-k} = 4 \cdot (3^{-k-1})^s \le 4 r^s . $$

Với $0 < t < s$, phần thứ nhất của @lem:mdns-energy với $M = 1$ và $b = 4$ cho $I_t(\nu) \le 1 + \frac{4t}{s - t} < \infty$. Nếu $I_s(\nu)$ hữu hạn thì $\mathcal{H}^s(C) = \infty$ theo @exr:mdns-infinite-measure. Nhưng $\mathcal{H}^s(C)$ hữu hạn.
:::

::: solution exr:mdns-plane-lines
1. Với $y \in S$, khối lượng của một hình cầu quanh $y$ chỉ phụ thuộc vào bán kính. Theo công thức bánh nhiều tầng, $\int e^{-t|z - y|^2} d\nu(z) = \int_0^\infty 2tr \, e^{-tr^2} c r \, dr = I(t)$ với mọi $y \in S$, và $0 < I(t) < \infty$. Với $|z - y|^2 = |z|^2 - 2 z \cdot y + |y|^2$, đây là công thức cần chứng minh.

   Cho $P_t$ là độ đo xác suất $e^{-t|z|^2} \nu/I(t)$ và $E$ là trung bình theo nó. Khối lượng của $\overline{B}(0, r)$ là $cr$. Vậy với một hàm của $|z|$, ta có thể lấy tích phân theo $c \, dr$, và phép thế $u = \sqrt{t} \, r$ cho thấy phân phối của $\sqrt{t} \, |z|$ không phụ thuộc vào $t$. Nó có mật độ $\frac{2}{\sqrt{\pi}} e^{-u^2}$ trên $[0, \infty)$, và $E|z|^2 = \frac{1}{2t}$. Bây giờ dùng $|e^h - 1 - h - \frac{h^2}{2}| \le |h|^3 e^{|h|}$ với $h = 2t z \cdot y$. Với $y$ cố định và $t \le 1$, trung bình của sai số không quá
$$ 8 t^{3/2} |y|^3 \, E \big[ (\sqrt{t} |z|)^3 e^{2 \sqrt{t} |z| |y|} \big] = O(t^{3/2}) . $$
Đặt $b_t = E z$, và cho $M_t$ là ma trận với các phần tử $2t \, E(z_i z_j)$. Nó đối xứng với $M_t \ge 0$ và có vết $2t \, E|z|^2 = 1$. Công thức trở thành
$$ 1 + 2t \, b_t \cdot y + t \, y \cdot M_t y + O(t^{3/2}) = e^{t|y|^2} = 1 + t|y|^2 + O(t^2) , $$
nên $2 b_t \cdot y + y \cdot M_t y \to |y|^2$ với mỗi $y \in S$. Các ma trận $M_t$ bị chặn. Vậy $b_t \cdot y$ bị chặn với mỗi $y \in S$. Tập $S$ chứa hai vectơ độc lập, vì nó chứa $0$ và không nằm trong đường thẳng nào. Vậy $b_t$ bị chặn. Một dãy $t_j \to 0$ cho các giới hạn $b$ và $M$ thỏa mãn phương trình.

2. Trong các tọa độ mà $M$ là ma trận đường chéo, với các phần tử $1 - \kappa$ và $\kappa$, phương trình là $\kappa y_1^2 + (1 - \kappa) y_2^2 = 2 b \cdot y$. Nếu $0 < \kappa < 1$ thì $S$ bị chặn. Điều này không thể xảy ra, vì $\nu(\overline{B}(0, r)) = cr$ không bị chặn. Nếu không, có thể giả sử $\kappa = 1$, sau khi đổi chỗ các tọa độ nếu cần. Khi đó $y_1^2 = 2 b_1 y_1 + 2 b_2 y_2$. Với $b_2 \ne 0$, đây là một parabol. Với $b_2 = 0$, phương trình nói rằng $y_1 \in \{ 0, 2b_1 \}$, và $S$ nằm trong một hoặc hai đường thẳng song song. Trường hợp một đường thẳng bị loại trừ ở đây.

3. Cho $\Gamma$ là parabol hoặc cặp đường thẳng. Mật độ $\Theta^1(\nu, y)$ là $\frac c2$ với mọi $y \in S$. Theo @thm:hcov-density-comparison, $\nu$ bằng không trên các tập con của $S$ có độ dài $0$. Theo @thm:rcfb-tangent, $\mathcal{H}^1 \llcorner S$ có mật độ $1$ tại hầu hết mọi điểm của $S$. Vậy đạo hàm của $\nu$ theo $\mathcal{H}^1 \llcorner S$ là $\frac c2$ hầu khắp nơi, và @thm:hcov-differentiation cho $\nu = \frac c2 \mathcal{H}^1 \llcorner S$. Do đó $\mathcal{H}^1(S \cap \overline{B}(y, r)) = 2r$ với mọi $y \in S$ và $r > 0$.

   Giả sử một thành phần liên thông của $\Gamma$ chứa các điểm của $S$ và cũng chứa các điểm khác. Khi đó có một đầu mút $y \in S$ của một cung mở của $\Gamma \setminus S$. Với $r$ nhỏ, hình cầu quanh $y$ chứa hai cung của $\Gamma$ xuất phát từ $y$, mỗi cung có độ dài không quá $\frac32 r$. Một trong hai cung không có điểm nào của $S$ ngoài $y$. Vậy $2r \le \frac32 r$, một mâu thuẫn. Do đó $S$ là một hợp các thành phần liên thông của $\Gamma$, và vì nó không nằm trong đường thẳng nào, $S = \Gamma$. Trước hết cho $\Gamma$ là một cặp đường thẳng cách nhau một khoảng $d$. Khi đó một hình cầu bán kính $r > d$ quanh một điểm của $S$ có độ dài $2r + 2\sqrt{r^2 - d^2} > 2r$. Nếu $\Gamma$ là một parabol thì cả hai nhánh từ $y$ đều ra khỏi hình cầu. Mỗi nhánh có độ dài ít nhất $r$ trong hình cầu, và lớn hơn $r$ vì nó cong. Cả hai đều mâu thuẫn với độ dài $2r$.

   Vậy $S$ nằm trong một đường thẳng. Các hình cầu của mặt phẳng quanh các điểm của đường thẳng này cắt nó theo các đoạn, và $\nu$ là một độ đo $1$-đều trên đường thẳng đó. Theo @exr:mdns-line-uniform, $S$ là cả đường thẳng và $\nu = \frac c2 \mathcal{H}^1 \llcorner S$.
:::

::: solution exr:mdns-frostman-line
Đặt $h = \mathcal{H}^s_\infty(A)$. Hàm $\varphi$ tăng, bằng $0$ ở bên trái $A$ và bằng $h$ ở bên phải $A$. Với $a < b$, tính dưới cộng tính của dung tích cho
$$ 0 \le \varphi(b) - \varphi(a) \le \mathcal{H}^s_\infty(A \cap (a, b]) \le \frac{\omega_s}{2^s} (b - a)^s . $$
Vậy $\varphi$ liên tục. Theo @thm:omeas-stieltjes, có một độ đo Borel $\mu$ với $\mu((a, b]) = \varphi(b) - \varphi(a)$. Nó không có khối lượng điểm, và tổng khối lượng của nó là $h$.

Phần bù của $A$ là một hợp đếm được của các khoảng mở $(a, b)$. Với $a < a' < b' < b$, tập $A \cap (a', b']$ rỗng, nên $\mu((a', b']) = 0$. Do đó $\mu(\mathbb{R} \setminus A) = 0$. Với một hình cầu ta có
$$ \mu(\overline{B}(x, r)) = \varphi(x + r) - \varphi(x - r) \le \frac{\omega_s}{2^s} (2r)^s = \omega_s r^s . $$

Độ đo $\mu/\omega_s$ thỏa mãn @eq:mdns-frostman với khối lượng $h/\omega_s$. Cận của @thm:mdns-frostman với $n = 1$ là $h/(2^{1+s} \omega_s)$. Vậy thứ tự trên đường thẳng cho một hằng số tốt hơn với nhân tử $2^{1+s}$, và nó không cần giới hạn nào của các độ đo.
:::

::: solution exr:mdns-lean
```lean
import Mathlib.Topology.MetricSpace.HausdorffDimension

open MeasureTheory MeasureTheory.Measure
open scoped NNReal ENNReal

variable {X : Type*} [MetricSpace X] [MeasurableSpace X] [BorelSpace X]

theorem mass_le {μ : Measure X} {d : ℝ} {b ε : ℝ≥0∞} (hb0 : b ≠ 0) (hb : b ≠ ⊤)
    (hε : 0 < ε) (h : ∀ U : Set X, Metric.ediam U ≤ ε → μ U ≤ b * Metric.ediam U ^ d)
    (E : Set X) : μ E ≤ b * μH[d] E := by
  have h1 : b⁻¹ • μ ≤ μH[d] := by
    refine le_hausdorffMeasure d _ ε hε fun U hU => ?_
    calc b⁻¹ * μ U ≤ b⁻¹ * (b * Metric.ediam U ^ d) := by gcongr; exact h U hU
      _ = Metric.ediam U ^ d := by
        rw [← mul_assoc, ENNReal.inv_mul_cancel hb0 hb, one_mul]
  have h2 : b⁻¹ * μ E ≤ μH[d] E := h1 E
  calc μ E = b * (b⁻¹ * μ E) := by
        rw [← mul_assoc, ENNReal.mul_inv_cancel hb0 hb, one_mul]
    _ ≤ b * μH[d] E := by gcongr

theorem le_dim {μ : Measure X} {d : ℝ≥0} {b ε : ℝ≥0∞} (hb0 : b ≠ 0) (hb : b ≠ ⊤)
    (hε : 0 < ε)
    (h : ∀ U : Set X, Metric.ediam U ≤ ε → μ U ≤ b * Metric.ediam U ^ (d : ℝ))
    {E : Set X} (hE : μ E ≠ 0) : (d : ℝ≥0∞) ≤ dimH E := by
  refine le_dimH_of_hausdorffMeasure_ne_zero fun h0 => hE ?_
  have h1 := mass_le hb0 hb hε h E
  rw [h0, mul_zero] at h1
  exact le_antisymm h1 zero_le
```

Định lý thứ nhất là @thm:haus-mass-distribution. Thư viện có định lý `le_hausdorffMeasure` cho hằng số `1`: nếu `μ U ≤ ediam U ^ d` với mọi tập có đường kính nhỏ thì `μ ≤ μH[d]`. Ta dùng nó cho độ đo `b⁻¹ • μ` và nhân với `b` ở cuối. Ở đây `b ≠ 0` và `b ≠ ⊤` cho `b * b⁻¹ = 1` trong `ℝ≥0∞`. Trong định lý thứ hai, `μH[d] E = 0` sẽ kéo theo `μ E = 0`. Vậy độ đo Hausdorff của `E` khác `0`, và `d` không quá số chiều.

Độ đo của thư viện là độ đo của N6, không có nhân tử $\omega_s 2^{-s}$. Vậy hằng số ở đây là `b`, còn trong cuốn sách này nó là $b \, 2^s/\omega_s$.
:::

::: solution exr:mdns-lines-in-space
1. Cho $z \ne 0$, và gọi $\beta$ là góc giữa $z$ và $e$. Trong tọa độ cầu quanh trục $z$, độ đo mặt là $\sin \beta \, d\beta \, d\varphi$. Với $u = \cos \beta$ ta có
$$ \int_{S^2} \frac{d\sigma(e)}{|z \cdot e|^t} = \frac{2\pi}{|z|^t} \int_{-1}^1 \frac{du}{|u|^t} = \frac{4\pi}{1 - t} \cdot \frac{1}{|z|^t} . $$

2. Ánh xạ $p_e$ có hằng số Lipschitz $1$ và có giá trị trong $\mathbb{R}$, nên $\dim_H p_e(A) \le \min(\dim_H A, 1)$. Cho $0 < t < \min(\dim_H A, 1)$, và lấy một độ đo hữu hạn $\mu \ne 0$ trên $A$ với $I_t(\mu) < \infty$ (@cor:mdns-energy-dimension). Cho $\mu_e$ là ảnh của nó qua $p_e$. Theo @thm:fub-tonelli và phần 1 ta có
$$ \int_{S^2} I_t(\mu_e) \, d\sigma(e) = \frac{4\pi}{1 - t} \, I_t(\mu) < \infty . $$
Vậy $I_t(\mu_e) < \infty$ và $\dim_H p_e(A) \ge t$ với hầu hết mọi $e$. Hãy lấy một dãy các $t$ tăng tới $\min(\dim_H A, 1)$.

3. Lấy $\mu \ne 0$ trên $A$ với $I_1(\mu) < \infty$. Phép tính của phần 1 cho thấy $\sigma \{ e : |z \cdot e| \le r \} \le 4\pi r/|z|$. Như trong phần thứ hai của chứng minh của @thm:mdns-projections, bổ đề Fatou cho
$$ \int_{S^2} \int \liminf_{j \to \infty} \frac{\mu_e(\overline{B}(u, 1/j))}{2/j} \, d\mu_e(u) \, d\sigma(e) \le 2\pi \, I_1(\mu) < \infty . $$
Với hầu hết mọi $e$, đạo hàm dưới của $\mu_e$ hữu hạn $\mu_e$-hầu khắp nơi. Theo @lem:hcov-derivative-bounds, $\mu_e$ bằng không trên các tập có độ đo không. Vì $\mu_e(p_e(A)) > 0$, tập $p_e(A)$ có độ dài dương.

4. Cho $A$ là một đoạn thẳng có độ dài $1$ theo hướng $v \in S^2$. Số chiều của nó là $1$. Hình chiếu $p_e(A)$ là một đoạn có độ dài $|v \cdot e|$. Nó là một điểm khi và chỉ khi $e$ trực giao với $v$. Các $e$ này tạo thành một đường tròn lớn, có số chiều $1$.
:::
