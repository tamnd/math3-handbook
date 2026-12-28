---
title: "Lời giải"
source: content/N15-several-complex-variables/12-ohsawa-takegoshi/solutions.md
source_hash: "f58c2568"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:otex-opening
1. Thác triển không phụ thuộc vào $z_n$ cho ta $C = \lambda(D) = 4\pi$. Với $F = f(z') g(z_n)$, hằng số là $\lVert g \rVert^2$, và giá trị nhỏ nhất của số này là $1 / K_D(0, 0)$. Mỗi hàm thuộc $A^2(D)$ thác triển được qua điểm 1. Vậy $K_D$ là nhân của đĩa $D(1, 2)$, và $K_D(0, 0) = \frac{1}{\pi} \cdot \frac{4}{(4 - 1)^2} = \frac{4}{9\pi}$. Từ đó ta được $C = \frac94 \pi$. Không có số $C$ nhỏ hơn nào dùng được: với hầu hết mọi $z'$, ta có $\lvert f(z') \rvert^2 \le K_D(0, 0) \int_D \lvert F(z', \cdot) \rvert^2 \, d\lambda$, và ta lấy tích phân theo $z'$.
2. Nếu tích phân của $\lvert F \rvert^2$ hữu hạn thì $F(z', \cdot) \in A^2(\mathbb{C})$ với hầu hết mọi $z'$. Theo @eq:hsev-l2-mean trên các đĩa lớn, không gian này là $\{0\}$. Vậy $f = F(\cdot, 0) = 0$. Với $f \ne 0$, không có thác triển nào có chuẩn hữu hạn.
:::

::: answer chk:otex-statement
1. Tồn tại $F \in \mathcal{O}(D)$ thỏa mãn $F(0) = 1$ và $\int_D \lvert F \rvert^2 \, d\lambda \le \pi / c_D(0)^2$.
2. Gọi $V$ là hàm đã cho trên $D \setminus \{0\}$. Hàm này điều hòa dưới trên tập đó. Tại $\frac12$, hàm $V$ dần đến $-\infty$, vì $v \le 0$. Tại 0, hàm $V$ không vượt quá một hằng số cộng với $\varepsilon \log \lvert z \rvert$, nên $V$ cũng dần đến $-\infty$. Trên đường tròn $\lvert z \rvert = 1$, các giới hạn trên của $V$ không vượt quá 0, vì $\lvert z - \frac12 \rvert \le \frac32$. Vậy $V \le 0$ theo nguyên lý cực đại, và khi $\varepsilon \to 0$ ta được $v \le \log \lvert z \rvert$ với $z \ne 0$. Tại 0, giá trị của $v$ là $-\infty$, như trong phần 1 của @prop:otex-green.
3. Nói chung thì không. Trên hình cầu của @ex:otex-ball, các hàm $1 + \varepsilon w$ với $\varepsilon$ nhỏ cũng có bình phương chuẩn nhỏ hơn $\pi^2$. Nếu cận là chuẩn nhỏ nhất có thể thì $F$ là duy nhất, vì các thác triển lập thành một không gian con afin đóng.
:::

::: answer chk:otex-functions
1. Ta có $s(2) = 1 + e^{-2} = 1.13534$. Vậy $h(2) = -0.1269$ và $g(2) = -0.1269 + \log(1 - e^{-2}) = -0.2723$.
2. Ta có $h(t) \to \infty$ và $s'(t) \to 0$. Chứng minh chỉ dùng các giá trị với $t \ge t_0$, và với các $t$ này, mọi hàm đều bị chặn trên mỗi khoảng bị chặn.
3. Hàm $h_T$ không đổi với $t \ge T + 1$, nên ở đó hàm dưới dấu tích phân là một hằng số dương. Đối với $h$, hàm dưới dấu tích phân là $s(t)$, và hàm này dần đến $\infty$. Vậy tích phân này cũng vô hạn.
:::

::: answer chk:otex-two-weights
1. Tích phân của $\lvert \alpha \rvert_\varphi^2 e^{-\varphi}$ hữu hạn, và $L^2(\Omega, \varphi) = L^2(\Omega, \varphi - \psi)$. Chỗ thứ ba là $N < \infty$, điều cho phép ta trừ đi $N$.
2. Khi đó bình phương $\lvert \alpha + u \, \bar\partial \psi \rvert_\varphi^2$ có số hạng hỗn hợp $2 \operatorname{Re} \langle \alpha, u \, \bar\partial \psi \rangle_\varphi$. Khi chặn số hạng này, ta buộc phải chấp nhận một cận yếu hơn, và khi đó hằng số không phải là hằng số tốt nhất.
3. Ta có $u = \chi - P \chi$, trong đó $P$ là phép chiếu trực giao từ $L^2(\Omega, \varphi)$ lên không gian con các hàm chỉnh hình của nó.
:::

::: answer chk:otex-proof
1. Trên $S$, ta có $G = -\infty$ và $t = \infty$, nên $\Phi = -\infty$ trên đó. Trong khi đó, @thm:otex-two-weight cần một trọng trơn.
2. Hàm $h_T$ không đổi với $t$ lớn. Vậy trọng trong @eq:otex-left chứa toàn bộ thừa số $e^t$, và thừa số này không nhỏ hơn $C \lvert z_n \rvert^{-2}$.
3. Trong thừa số thứ hai của $E_T$: phép đổi biến từ $\zeta$ sang $\omega$ cho ta $\lvert \zeta'(0) \rvert^2 = c_D(0)^{-2}$.
4. Số nhỏ nhất là $\pi^n$, tức thể tích. Hệ quả cần $R \ge 2 \sqrt n$ và cho ta $(4 \pi n)^n$. Các bước trong chứng minh của hệ quả với $D = \Delta$ cho ta $\pi^n$.
:::

::: answer chk:otex-suita
1. Ta đã định nghĩa $G_D$ là một supremum. Chứng minh của định lý dùng $G \le 0$ và dáng điệu tại cực điểm, nhưng không dùng giá trị biên nào.
2. Có. Như trong câu hỏi tự kiểm tra về $\Delta \setminus \{ \frac12 \}$, việc bỏ đi một điểm không làm thay đổi hàm Green, và cũng không làm thay đổi nhân. Vậy cả hai vế đều giống như đối với $\Delta$.
3. Đặt $T(z) = r/z$. Đây là một ánh xạ song chỉnh hình từ $A$ lên chính nó, và ánh xạ $v \mapsto v \circ T$ đi từ $\mathcal{G}_{T(a)}$ lên $\mathcal{G}_a$. Vậy $G_A(z, a) = G_A(T(z), T(a))$ và $c_A(a) = \lvert T'(a) \rvert \, c_A(r/a)$ với $\lvert T'(a) \rvert = r / \lvert a \rvert^2$.
:::

::: answer chk:otex-siu
1. Số này là $\frac2m \lfloor \frac m2 \rfloor$. Từ đó ta được $0, 1, \frac23, 1$.
2. Ta có $E_0(\varphi) = \Omega$, vì $\nu \ge 0$. Tập $\{ \nu(\varphi, x) > 0 \}$ không nhất thiết là tập giải tích: trong @ex:otex-dense, tập này chứa mọi $a_j$, nhưng không phải là $\Delta$.
3. Trong @eq:otex-siu-sets. Lượng mất đi trong các số Lelong là $\frac{2n}{m}$, và lượng này phải dần đến 0. Các hằng số trong @eq:otex-demailly không làm thay đổi số Lelong, nhưng bán kính $r$ của hình cầu xuất hiện với thừa số $\frac{2n}{m}$.
:::

::: answer chk:otex-multiplier
1. Đó là iđêan $(z_1^2)$. Theo các tích phân của @ex:otex-phi-m đối với $z_1$ và theo định lý Tonelli, $z_1^2$ thuộc iđêan. Nếu $f$ thuộc iđêan thì $f(\cdot, z_2)$ chia hết cho $z_1^2$ với hầu hết mọi $z_2$ ở gần 0, và do đó với mọi $z_2$ ở gần 0.
2. Hàm $\log(\lvert z_1 \rvert^2 + \lvert z_2 \rvert^2)$ có $e^{-\varphi} = \lvert z \rvert^{-2}$ khả tích. Đối với $2 \log \lvert z_1 \rvert$, hàm $e^{-\varphi} = \lvert z_1 \rvert^{-2}$ không khả tích.
3. Trọng này buộc mầm của $u$ tại $x$ phải thuộc $\mathfrak{m}_x^{k+1}$. Vậy $F$ và $f$ có cùng đa thức Taylor bậc $k$ tại $x$.
:::

::: answer chk:otex-variation
1. Với $C r^2$, trung bình của $\log N$ không vượt quá $\log(C/\pi)$. Số này không dần đến 0 khi $r \to 0$, và bất đẳng thức cho các trung bình có một sai số.
2. Mặt cắt $\Omega_t$ là đĩa có bán kính $e^{\operatorname{Re} t}$. Vậy giá trị cần tính là $-\log \pi - 2 \operatorname{Re} t$, một hàm điều hòa.
3. Hàm này là $-\log(\pi (1 + \lvert t \rvert^2))$. Theo @eq:plsh-levi-chi hoặc bằng cách tính trực tiếp, $\partial_t \bar\partial_t$ của hàm này là $-(1 + \lvert t \rvert^2)^{-2} < 0$. Vậy hàm này không điều hòa dưới, và theo @thm:otex-berndtsson, $\Omega$ không phải là tập giả lồi.
:::

## Bài tập

::: solution exr:otex-disc-two
Ở đây $D = D(0, 2)$, nên $c_D(0) = \frac12$ theo @ex:otex-disc, và hằng số là $4 \pi$. Cho $\Omega = \Delta^{n-1} \times D(0, 2)$ và $f = 1$. Theo @ex:otex-product, mỗi thác triển $F$ có $\int_\Omega \lvert F \rvert^2 \, d\lambda \ge 4 \pi \int_{\Omega'} \lvert f \rvert^2 \, d\lambda$. Vậy không có số nhỏ hơn nào dùng được.
:::

::: solution exr:otex-capacity-disc
Ánh xạ $T(z) = (z - b) / R$ đi từ $D$ lên $\Delta$. Các hàm $v$ trong tập $\mathcal{G}_{T(a)}$ của $\Delta$ và các hàm $v \circ T$ trong tập $\mathcal{G}_a$ của $D$ tương ứng với nhau. Vậy $G_D(z, a) = G_\Delta(T(z), T(a))$. Vì $\lvert T(z) - T(a) \rvert = \lvert z - a \rvert / R$ nên @eq:otex-disc-capacity cho ta
$$ c_D(a) = \frac1R \, c_\Delta \Bigl( \frac{a - b}{R} \Bigr) = \frac{1}{R} \cdot \frac{1}{1 - \lvert a - b \rvert^2 / R^2} = \frac{R}{R^2 - \lvert a - b \rvert^2} . $$
Với $b = \frac12$ và $R = 1$, ta được $c_D(0) = \frac43$ và $\pi / c_D(0)^2 = \frac{9}{16} \pi$. Số này nhỏ hơn $\lambda(D) = \pi$. Vậy ở đây thác triển không phụ thuộc vào $z_n$ không phải là thác triển tốt nhất.
:::

::: solution exr:otex-lelong-three
Theo @ex:otex-lelong, số thứ nhất là cấp của $z^2 w$ tại 0, tức là 3. Đối với hàm thứ hai, cho $\lvert z \rvert^2 + \lvert w \rvert^2 \le r^2$ với $r \le 1$. Giá trị lớn nhất của $\lvert z \rvert^2 + \lvert w \rvert^4$ là $r^2$, nên $S(r) = 2 \log r$, và số Lelong là 2. Hàm thứ ba có giá trị 0 tại 0, nên số Lelong của hàm này là 0.

Tại một điểm $(0, w)$ với $w \ne 0$, cấp của $z^2 w$ là 2. Tại $(z, 0)$ với $z \ne 0$, cấp là 1. Tại các điểm có $z w \ne 0$, cấp là 0. Vậy $E_1 = \{ z w = 0 \}$, $E_2 = \{ z = 0 \}$ và $E_3 = \{ 0 \}$. Cả ba tập đều là tập giải tích, đúng như @thm:otex-siu khẳng định.
:::

::: solution exr:otex-three-log
Với $x \ne 0$, hàm $\lvert z \rvert^{-3}$ bị chặn ở gần $x$, nên iđêan là $\mathcal{O}_x$. Tại 0, một mầm $f \not\equiv 0$ có cấp $k$ thỏa mãn $c \lvert z \rvert^k \le \lvert f \rvert \le C \lvert z \rvert^k$ với $c > 0$. Trong tọa độ cực, tích phân
$$ \int_{\lvert z \rvert < s} \lvert z \rvert^{2k - 3} \, d\lambda = 2 \pi \int_0^s \varrho^{2k - 2} \, d\varrho $$
hữu hạn khi và chỉ khi $k \ge 1$. Vậy $\mathcal{I}(3 \log \lvert z \rvert)_0 = (z)$. Kết quả này phù hợp với số $\lfloor \frac32 \rfloor = 1$ của Mục 12.8.
:::

::: solution exr:otex-conformal
Cho $v$ thuộc tập $\mathcal{G}_{\Phi(a)}$ của $D'$. Theo phần 5 của @prop:plsh-calculus, $v \circ \Phi$ điều hòa dưới, và hàm này không vượt quá 0. Với $z \ne a$ ở gần $a$, ta có
$$ v(\Phi(z)) - \log \lvert z - a \rvert = \bigl( v(\Phi(z)) - \log \lvert \Phi(z) - \Phi(a) \rvert \bigr) + \log \Bigl\lvert \frac{\Phi(z) - \Phi(a)}{z - a} \Bigr\rvert . $$
Số hạng thứ nhất bị chặn trên. Số hạng thứ hai dần đến $\log \lvert \Phi'(a) \rvert$, và $\Phi'(a) \ne 0$. Vậy $v \circ \Phi \in \mathcal{G}_a$. Ánh xạ ngược cho ta chiều kia. Do đó $G_D(z, a) = G_{D'}(\Phi(z), \Phi(a))$. Ta trừ đi $\log \lvert z - a \rvert$ và cho $z \to a$. Cùng cách tách này cho ta $c_D(a) = c_{D'}(\Phi(a)) \, \lvert \Phi'(a) \rvert$.

Theo @thm:berg-transform, $K_D(a, a) = \lvert \Phi'(a) \rvert^2 \, K_{D'}(\Phi(a), \Phi(a))$. Vậy thương $c^2 / (\pi K)$ tại $a$ và tại $\Phi(a)$ bằng nhau. Nếu $D$ đơn liên thì @thm:rmt-riemann-mapping cho ta một ánh xạ song chỉnh hình từ $D$ lên $\Delta$. Theo @ex:otex-disc-equality, thương này bằng 1 trên $\Delta$.
:::

::: solution exr:otex-ellipsoid
Mặt cắt $w = 0$ là $\Delta$. Tập $\Omega$ và hàm 1 không thay đổi dưới các phép quay $w \mapsto e^{i\theta} w$. Như trong @ex:otex-ball, trung bình của một thác triển theo các phép quay này là một thác triển có chuẩn không lớn hơn, và không chứa lũy thừa nào của $w$. Vậy thác triển tốt nhất là 1, và bình phương chuẩn của thác triển này là $\lambda(\Omega)$. Với $z$ cố định, biến $w$ chạy trên một đĩa có diện tích $\pi (1 - \lvert z \rvert^2)^{1/m}$. Với $x = \lvert z \rvert^2$, ta được
$$ \lambda(\Omega) = \pi^2 \int_0^1 (1 - x)^{1/m} \, dx = \frac{m}{m + 1} \, \pi^2 . $$
Trên $\Omega$, ta có $\lvert w \rvert < 1$, nên ta lấy $D = \Delta$. Cận của định lý là $\pi \int_\Delta d\lambda = \pi^2$. Thương là $\frac{m}{m+1}$, và thương này dần đến 1 khi $m \to \infty$. Khi đó các miền lớn dần đến $\Delta^2$, và trên $\Delta^2$ cận trở thành đẳng thức.
:::

::: solution exr:otex-ball-center
Hai điểm bất kỳ của $B_n$ có khoảng cách nhỏ hơn 2, và 2 là số $R$ nhỏ nhất có thể. Vậy cận là $(4 \pi)^n$. Theo @ex:otex-centers, số nhỏ nhất có thể là thể tích $\lambda(B_n) = \pi^n / n!$. Thương là $4^n \, n!$. Thừa số $4^n$ bắt nguồn từ cách chọn $R$ còn thô, vì ở đây các đĩa $D(0, 1)$ là đủ. Thừa số $n!$ bắt nguồn từ hình dạng: hình cầu nhỏ hơn nhiều so với đa đĩa $\Delta^n$.
:::

::: solution exr:otex-codimension
*Phát biểu.* Đặt $\Omega' = \{ x \in \mathbb{C}^{n-k} : (x, 0) \in \Omega \}$ và cho $\varphi \in \operatorname{PSH}(\Omega)$. Cho $f \in \mathcal{O}(\Omega')$, và giả sử $\lvert f \rvert^2 e^{-\varphi(x, 0)}$ có tích phân hữu hạn trên $\Omega'$. Khi đó tồn tại $F \in \mathcal{O}(\Omega)$ sao cho $F(x, 0) = f(x)$ và
$$ \int_\Omega \lvert F \rvert^2 e^{-\varphi} \, d\lambda \le \prod_{j=1}^k \frac{\pi}{c_{D_j}(0)^2} \int_{\Omega'} \lvert f(x) \rvert^2 e^{-\varphi(x, 0)} \, d\lambda(x) . $$

*Chứng minh.* Với $0 \le i \le k$, gọi $\Omega^{(i)}$ là tập tất cả các $y \in \mathbb{C}^{n-k+i}$ sao cho $(y, 0) \in \Omega$, và đặt $\varphi^{(i)}(y) = \varphi(y, 0)$. Theo phần 4 của @prop:plsh-operations, $\Omega^{(i)}$ là giả lồi, và theo phần 5 của @prop:plsh-calculus, $\varphi^{(i)}$ là đa điều hòa dưới. Hơn nữa, $\Omega^{(i)} \subseteq \mathbb{C}^{n-k+i-1} \times D_i$, và mặt cắt của $\Omega^{(i)}$, nơi tọa độ cuối bằng 0, là $\Omega^{(i-1)}$. Ta áp dụng @thm:otex-extension với $i = 1, \ldots, k$. Bước $i$ đóng góp vào cận thừa số $\pi / c_{D_i}(0)^2$.

*Hằng số.* Với các đĩa $D_j = D(0, R_j)$, hằng số là $\prod \pi R_j^2$, và đây là số tốt nhất. Đặt $E = D_1 \times \cdots \times D_k$ và $\Omega = \Delta^{n-k} \times E$. Đối với một thác triển $F$ có chuẩn hữu hạn, @eq:hsev-l2-mean trên đa đĩa $E$ cho ta $\lvert f(x) \rvert^2 \prod \pi R_j^2 \le \int_E \lvert F(x, \cdot) \rvert^2 \, d\lambda$ với hầu hết mọi $x$. Ta lấy tích phân theo $x$.
:::

::: solution exr:otex-monomial
Cho $f \in \mathcal{I}(\varphi)_0$, và viết $f = \sum c_{ij} z^i w^j$ trên một song đĩa nhỏ $P$ quanh 0 mà trên đó $\lvert f \rvert^2 e^{-\varphi}$ khả tích. Trọng chỉ phụ thuộc vào $\lvert z \rvert$ và $\lvert w \rvert$. Các đơn thức khác nhau trực giao với nhau trên mỗi hình xuyến, nên theo công thức Parseval đối với các góc
$$ \int_P \lvert f \rvert^2 e^{-\varphi} \, d\lambda = \sum_{i,j} \lvert c_{ij} \rvert^2 \int_P \lvert z^i w^j \rvert^2 e^{-\varphi} \, d\lambda . $$
Vậy mỗi đơn thức có $c_{ij} \ne 0$ đều thuộc iđêan.

*Những đơn thức nào?* Với $x = \lvert z \rvert^2$ và $y = \lvert w \rvert^2$, ta xét tích phân của $x^i y^j / (x^a + y^b)$ ở gần 0 trong góc phần tư. Đặt $Q = (0, 1)^2$ và $\delta(x, y) = (2^{-1/a} x, 2^{-1/b} y)$. Ánh xạ $\delta$ chia $x^a + y^b$ cho 2. Vậy tích phân trên $\delta^k(Q \setminus \delta(Q))$ là
$$ 2^{-k \kappa} \int_{Q \setminus \delta(Q)} \frac{x^i y^j}{x^a + y^b} \, dx \, dy , \qquad \kappa = \frac{i + 1}{a} + \frac{j + 1}{b} - 1 . $$
Trên $Q \setminus \delta(Q)$, mẫu số không nhỏ hơn $\frac12$, nên tích phân cuối cùng hữu hạn và dương. Các tập này với $k \ge m$ phủ $\delta^m(Q)$. Do đó $z^i w^j \in \mathcal{I}(\varphi)_0$ khi và chỉ khi $\kappa > 0$.

*Các phần tử sinh.* Gọi $N$ là tập tất cả các cặp $(i, j)$ có $\kappa > 0$. Nếu $(i, j) \in N$ thì $(i + 1, j)$ và $(i, j + 1)$ thuộc $N$. Chọn $i_0$ sao cho $(i_0, 0) \in N$, và với $i < i_0$, gọi $j_i$ là số $j$ nhỏ nhất sao cho $(i, j) \in N$. Ta gộp các số hạng của $f$:
$$ f = \sum_{i < i_0} z^i w^{j_i} f_i(w) + z^{i_0} f_{i_0}(z, w) $$
với các chuỗi hội tụ $f_i$. Vậy các đơn thức có $\kappa > 0$ sinh ra iđêan. Với $a = 2$ và $b = 3$, cặp $(0, 0)$ có $\frac12 + \frac13 < 1$, nhưng $(1, 0)$ và $(0, 1)$ thuộc $N$. Vậy iđêan là $\mathfrak{m}_0$.
:::

::: solution exr:otex-max-ideal
Vì $\varphi \ge \varphi_j$ nên $\lvert f \rvert^2 e^{-\varphi} \le \lvert f \rvert^2 e^{-\varphi_j}$. Vậy $\mathcal{I}(\varphi_j) \subseteq \mathcal{I}(\varphi)$ với $j = 1, 2$, và tổng của hai iđêan là tập con của iđêan $\mathcal{I}(\varphi)_x$ tại mỗi $x$.

Đối với ví dụ, ta xét điểm 0. Mầm $z$ thuộc $\mathcal{I}(2 \log \lvert z \rvert)_0$. Nếu $f$ không chia hết cho $z$ thì $f(0, w) \not\equiv 0$. Vậy ở gần 0 có các điểm $(0, w)$ với $f(0, w) \ne 0$, và $\lvert f \rvert^2 / \lvert z \rvert^2$ không khả tích ở gần các điểm này. Do đó hai iđêan là $(z)$ và $(w)$, và tổng của chúng là $\mathfrak{m}_0$. Nhưng đối với hàm $\max$ của hai hàm này, ta có
$$ e^{-\varphi} = \frac{1}{\max(\lvert z \rvert^2, \lvert w \rvert^2)} \le \frac{2}{\lvert z \rvert^2 + \lvert w \rvert^2} , $$
và trong tọa độ cực của $\mathbb{C}^2$, vế phải có tích phân hữu hạn $2 \int_0^s \varrho^{-2} \, 2 \pi^2 \varrho^3 \, d\varrho$ trên một hình cầu. Vậy $\mathcal{I}(\varphi)_0 = \mathcal{O}_0$, và không có đẳng thức.
:::

::: solution exr:otex-product-integral
Các số $a_j / A$ dương và có tổng bằng 1. Theo bất đẳng thức giữa trung bình nhân và trung bình cộng có trọng số,
$$ \prod_{j=1}^N \lvert z - z_j \rvert^{-a_j} = \prod_{j=1}^N \bigl( \lvert z - z_j \rvert^{-A} \bigr)^{a_j / A} \le \sum_{j=1}^N \frac{a_j}{A} \, \lvert z - z_j \rvert^{-A} . $$
Vậy ta chỉ cần chứng minh cận này cho một thừa số $\lvert z - \zeta \rvert^{-A}$ với $\zeta \in \mathbb{C}$. Các đĩa $\Delta$ và $\Delta' = D(\zeta, 1)$ có cùng diện tích, nên $\Delta \setminus \Delta'$ và $\Delta' \setminus \Delta$ cũng có cùng diện tích. Trên tập thứ nhất, $\lvert z - \zeta \rvert^{-A} \le 1$, và trên tập thứ hai, hàm này không nhỏ hơn 1. Do đó
$$ \int_\Delta \lvert z - \zeta \rvert^{-A} \, d\lambda \le \int_{\Delta'} \lvert z - \zeta \rvert^{-A} \, d\lambda = 2 \pi \int_0^1 \varrho^{1 - A} \, d\varrho = \frac{2 \pi}{2 - A} . $$
Nếu mọi $z_j$ đều bằng 0 thì hai vế bằng nhau. Đây là bước dùng bất đẳng thức Jensen trong chứng minh của @lem:otex-one, đối với một độ đo tập trung tại hữu hạn điểm.
:::

::: solution exr:otex-line-restriction
Gọi $S(r)$ và $S_L(r)$ là các giá trị lớn nhất của $\varphi$ trên $\lvert z - x \rvert \le r$ trong $\mathbb{C}^n$ và trong $L$. Khi đó $S_L(r) \le S(r)$. Với $r < 1$, số $\log r$ âm, nên $S_L(r) / \log r \ge S(r) / \log r$. Khi $r \to 0$, ta được khẳng định.

Với $f = z^2 - w^3$, số Lelong tại 0 là 2. Trên đường thẳng gồm tất cả các điểm $(\alpha \tau, \beta \tau)$ với $(\alpha, \beta) \ne 0$, ta có $f = \alpha^2 \tau^2 - \beta^3 \tau^3$. Cấp tại $\tau = 0$ là 2 với $\alpha \ne 0$, và là 3 với $\alpha = 0$. Vậy bất đẳng thức này là ngặt chỉ đối với đường thẳng $z = 0$, tiếp tuyến của điểm lùi.
:::

::: solution exr:otex-constants
*Phần 1.* Cho đến bước cuối cùng, chứng minh của @lem:otex-ode không dùng công thức nào của $s$. Ở đây $h'' = ((s')^2 - s s'') / s^2 > 0$ và $g' = s''/s' - s'/s = -h'' s / s'$. Vậy
$$ 1 - \frac{(g')^2}{h''} = \frac{s s''}{(s')^2} , \qquad e^{2g - h + t} = \frac{(s')^2}{s^2} \cdot s \, e^t = \frac{(s')^2 e^t}{s} . $$
Tích là $s'' e^t$. Tích này bằng 1 với mọi $t$ khi và chỉ khi $s'' = e^{-t}$, và điều này có nghĩa là $s = e^{-t} + A t + B$. Khi đó $s' = A - e^{-t}$ và $s'' + s' = A$.

*Phần 2.* Trong chứng minh của @lem:otex-tail, tích phân không vượt quá $1/q$. Khi $\eta \to 0$, cận dưới của $q$ dần đến
$$ \lvert h'(T) \rvert \, e^{h(T) - 2 g(T)} = \frac{s'}{s} \cdot \frac1s \cdot \frac{s^2}{(s')^2} = \frac{1}{s'(T)} . $$
Vậy với mỗi $\varepsilon > 0$, có các hàm cho tích phân không vượt quá $s'(T) + \varepsilon = A - e^{-T} + \varepsilon$. Khi $T \to \infty$, cận trở thành $A$, và khi đó $A$ là một thừa số của hằng số trong @eq:otex-extension.

*Phần 3.* Từ $s'(t) = A - e^{-t} > 0$ với mọi $t > 0$, ta được $A \ge 1$ khi $t \to 0$. Cho $A = 1$. Vì $s$ dương nên giới hạn $1 + B$ của $s$ tại 0 không nhỏ hơn 0. Vậy $B \ge -1$. Ngoài ra,
$$ (s')^2 - s s'' = (1 - e^{-t})^2 - (e^{-t} + t + B) \, e^{-t} = 1 - (2 + B + t) \, e^{-t} $$
dương với mọi $t > 0$. Khi $t \to 0$, ta được $1 - (2 + B) \ge 0$, nên $B \le -1$. Do đó $B = -1$. Đây là hàm $s$ của @eq:otex-hg.
:::

::: solution exr:otex-annulus-numbers
Chương trình dùng tích @eq:otex-annulus-capacity và chuỗi @eq:berg-annulus với $t = \lvert a \rvert^2$.

```go file=examples/N15/extension/extension.go region=annulus
// Capacity2 is the square of the logarithmic capacity of the annulus
// r < |z| < 1 with respect to a point with |a| = x.
func Capacity2(r, x float64) float64 {
    q, y := r*r, x*x
    num, den := 1.0, 1-y
    for p := q; p > 1e-18*y; p *= q {
        num *= (1 - p) * (1 - p)
        den *= (1 - p*y) * (1 - p/y)
    }
    c := math.Exp(math.Log(x)*math.Log(x)/-math.Log(r)) * num / den
    return c * c
}

// PiKernel is π times the Bergman kernel of the annulus at such a point.
func PiKernel(r, x float64) float64 {
    q, y := r*r, x*x
    sum := -1 / (2 * math.Log(r))
    for k := 1.0; ; k++ {
        term := k / (1 - math.Pow(q, k)) * (math.Pow(y, k) + math.Pow(q/y, k))
        if sum += term; term < 1e-17*sum {
            return sum / y
        }
    }
}
```

Với $r = 0.2$ và $\lvert a \rvert = \sqrt r$, chương trình cho ta $c_A(a)^2 = 4.76261$ và $\pi K_A(a, a) = 4.76297$, nên thương là $0.99992$.

*Giới hạn.* Cho $\lvert a \rvert^2 = r$ và $q = r^2$. Thừa số chứa hàm mũ trong @eq:otex-annulus-capacity là $\exp \bigl( \frac14 \log \frac1r \bigr) = r^{-1/4}$, và tích ở tử số không vượt quá 1. Các thừa số của $P(r)$ là $1 - r$, $1 - r^{2k+1}$ và $1 - r^{2k-1}$ với $k \ge 1$, nên
$$ P(r) = \prod_{k=0}^\infty (1 - r^{2k+1})^2 \ge \Bigl( 1 - \sum_{k=0}^\infty r^{2k+1} \Bigr)^2 = \Bigl( 1 - \frac{r}{1 - r^2} \Bigr)^2 . $$
Với $r \le \frac14$, số này không nhỏ hơn $(\frac{11}{15})^2 > \frac12$. Vậy $c_A(a)^2 \le 4 r^{-1/2}$. Trong @eq:berg-annulus, mọi số hạng đều dương, và số hạng thứ nhất cho ta $\pi K_A(a, a) \ge \frac{1}{2 r \log(1/r)}$. Kết hợp lại, ta được
$$ \frac{c_A(a)^2}{\pi K_A(a, a)} \le 8 \sqrt r \, \log \frac1r \to 0 \qquad \text{khi } r \to 0 . $$
Với $r = 10^{-6}$, chương trình cho ta thương xấp xỉ $0.0276$.
:::

::: solution exr:otex-lean
Trong Lean, `log` và phép chia có giá trị với mọi số thực, nên ba hàm này được định nghĩa trên $\mathbb{R}$. Đồng nhất thức cần $t > 0$. Ta theo chứng minh của @lem:otex-ode. Bổ đề `two_weights` trước hết tính hai đạo hàm, sau đó tính thừa số chứa hàm mũ, và dùng $h'' > 0$ vì có phép chia cho `deriv (deriv h) t`.

```lean
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

open Real

/-- The function `s`, with `s'' = exp (-t)`. -/
noncomputable def s (t : ℝ) : ℝ := t + exp (-t) - 1
noncomputable def h (t : ℝ) : ℝ := -log (s t)
noncomputable def g (t : ℝ) : ℝ := h t + log (1 - exp (-t))

theorem s_pos {t : ℝ} (ht : 0 < t) : 0 < s t := by
  have := add_one_lt_exp (neg_ne_zero.mpr ht.ne')
  unfold s; linarith

theorem one_sub_pos {t : ℝ} (ht : 0 < t) : 0 < 1 - exp (-t) := by
  have : exp (-t) < 1 := by simpa using ht
  linarith

theorem hasDerivAt_e (t : ℝ) : HasDerivAt (fun x => exp (-x)) (-exp (-t)) t := by
  simpa using (hasDerivAt_neg t).exp

theorem hasDerivAt_s (t : ℝ) : HasDerivAt s (1 - exp (-t)) t := by
  rw [sub_eq_add_neg]
  exact ((hasDerivAt_id' t).add (hasDerivAt_e t)).sub_const 1

theorem hasDerivAt_h {t : ℝ} (ht : 0 < t) : HasDerivAt h (-((1 - exp (-t)) / s t)) t :=
  ((hasDerivAt_s t).log (s_pos ht).ne').neg

theorem two_weights {t : ℝ} (ht : 0 < t) :
    (1 - deriv g t ^ 2 / deriv (deriv h) t) * exp (2 * g t - h t + t) = 1 := by
  have hs := s_pos ht
  have hu := one_sub_pos ht
  have hu' : HasDerivAt (fun x => 1 - exp (-x)) (exp (-t)) t := by
    simpa using (hasDerivAt_e t).const_sub 1
  -- the derivatives of `g` and of `h'`
  have hg : deriv g t = -((1 - exp (-t)) / s t) + exp (-t) / (1 - exp (-t)) :=
    ((hasDerivAt_h ht).add (hu'.log hu.ne')).deriv
  have hh : deriv (deriv h) t
      = -((exp (-t) * s t - (1 - exp (-t)) * (1 - exp (-t))) / s t ^ 2) := by
    have heq : deriv h =ᶠ[nhds t] fun x => -((1 - exp (-x)) / s x) := by
      filter_upwards [eventually_gt_nhds ht] with x hx using (hasDerivAt_h hx).deriv
    rw [heq.deriv_eq]
    exact ((hu'.div (hasDerivAt_s t) hs.ne').neg).deriv
  -- the exponential factor
  have he : exp (2 * g t - h t + t) = (1 - exp (-t)) ^ 2 / (s t * exp (-t)) := by
    have : 2 * g t - h t + t
        = log (1 - exp (-t)) + log (1 - exp (-t)) - log (s t) - (-t) := by
      unfold g h; ring
    rw [this, exp_sub, exp_sub, exp_add, exp_log hu, exp_log hs]
    field_simp
  -- `h'' > 0`, from `1 + t < exp t`
  have hn : 0 < (1 - exp (-t)) ^ 2 - exp (-t) * s t := by
    have h1 := add_one_lt_exp ht.ne'
    have h2 : exp t * exp (-t) = 1 := by rw [← exp_add]; simp
    have h3 := mul_lt_mul_of_pos_right h1 (exp_pos (-t))
    unfold s; nlinarith
  rw [hg, hh, he]
  have hpos := exp_pos (-t)
  generalize exp (-t) = e at *
  generalize s t = S at *
  rw [show -((1 - e) / S) + e / (1 - e) = -((1 - e) ^ 2 - e * S) / (S * (1 - e)) by
      field_simp; ring,
    show -((e * S - (1 - e) * (1 - e)) / S ^ 2) = ((1 - e) ^ 2 - e * S) / S ^ 2 by ring]
  generalize hD : (1 - e) ^ 2 - e * S = D at *
  have h1 := hs.ne'
  have h2 := hu.ne'
  have h3 := hpos.ne'
  have h4 := hn.ne'
  field_simp
  linear_combination hD
```

Bước `heq.deriv_eq` là cần thiết vì ta chỉ biết `deriv h` tại các số dương. Công thức của đạo hàm này đúng trong một lân cận của $t$, và như vậy là đủ để tính đạo hàm cấp hai.
:::

::: solution exr:otex-prekopa
*Miền.* Gọi $\Omega$ là tập tất cả các $(z, \tau) \in \mathbb{C}^n \times \mathbb{C}$ có $z_j \ne 0$ với mọi $j$ và $\operatorname{Re} \tau \in I$. Đó là giao của các nghịch ảnh của các tập mở phẳng qua các hàm tọa độ, nên $\Omega$ là giả lồi theo @prop:plsh-operations. Đặt
$$ \Phi(z, \tau) = \varphi(\log \lvert z_1 \rvert, \ldots, \log \lvert z_n \rvert, \operatorname{Re} \tau) + 2 \sum_{j=1}^n \log \lvert z_j \rvert . $$
Hàm lồi $\varphi$ liên tục, và là supremum của tất cả các hàm afin không vượt quá $\varphi$. Đối với một hàm afin, số hạng thứ nhất là $\sum p_j \log \lvert z_j \rvert + p_0 \operatorname{Re} \tau + C$, và về mặt địa phương đó là phần thực của một hàm chỉnh hình. Vậy $\Phi$ là đa điều hòa dưới theo phần 2 của @prop:plsh-calculus.

*Các mặt cắt.* Mọi mặt cắt đều là $\Omega_\tau = (\mathbb{C} \setminus \{0\})^n$. Với $z_j = e^{x_j + i \theta_j}$, độ đo Lebesgue là $\prod e^{2 x_j} \, dx_j \, d\theta_j$. Thừa số này khử với số hạng thứ hai của $\Phi$. Vậy
$$ \int_{\Omega_\tau} e^{-\Phi(z, \tau)} \, d\lambda(z) = (2\pi)^n J(\operatorname{Re} \tau) . $$

*Thác triển.* Đặt $v(\tau) = - \log J(\operatorname{Re} \tau)$, với giá trị trong $[-\infty, \infty)$. Theo @thm:mct-fatou, $J$ nửa liên tục dưới, nên $v$ nửa liên tục trên. Ta chỉ ra bất đẳng thức của @lem:otex-area-means tại $\tau_0$. Nếu $v(\tau_0) = -\infty$ thì bất đẳng thức đúng. Vậy giả sử $J(\operatorname{Re} \tau_0) < \infty$, và lấy $r > 0$ đủ nhỏ sao cho $\operatorname{Re} \tau \in I$ trên $\overline{D}(\tau_0, r)$. Ta áp dụng @thm:otex-extension cho phần của $\Omega$ ở trên $D(\tau_0, r)$, với $\tau - \tau_0$ là tọa độ cuối và $f = 1$. Kết quả là một hàm $F$ thỏa mãn $F(z, \tau_0) = 1$ và
$$ \int \lvert F \rvert^2 e^{-\Phi} \, d\lambda \le \pi r^2 \, (2\pi)^n J(\operatorname{Re} \tau_0) . $$

*Trung bình theo các phép quay.* Miền và $\Phi$ không thay đổi dưới các phép biến đổi $z_j \mapsto e^{i\theta_j} z_j$. Vậy trung bình của $F$ theo tất cả các phép quay này thỏa mãn cùng một cận, theo bất đẳng thức Cauchy-Schwarz, và bằng 1 trên mặt cắt. Trung bình này chỉnh hình và chỉ phụ thuộc vào $\lvert z_1 \rvert, \ldots, \lvert z_n \rvert$ và $\tau$. Một hàm chỉnh hình một biến chỉ phụ thuộc vào giá trị tuyệt đối là hàm hằng. Do đó trung bình này là một hàm $F_0(\tau)$ thỏa mãn $F_0(\tau_0) = 1$, và
$$ \frac{1}{\pi r^2} \int_{D(\tau_0, r)} \lvert F_0(\tau) \rvert^2 J(\operatorname{Re} \tau) \, d\lambda(\tau) \le J(\operatorname{Re} \tau_0) . $$

*Các lôgarit.* Ta lấy lôgarit và dùng bất đẳng thức Jensen, như trong Bước 4 của chứng minh của @thm:otex-berndtsson. Hàm $F_0$ chỉ chỉnh hình trên đĩa mở, nên trước hết ta chỉ ra rằng các lôgarit khả tích. Hàm $\varphi$ liên tục, nên $\varphi(x, \operatorname{Re} \tau) \le C$ với $x \in [0, 1]^n$ và $\tau \in \overline{D}(\tau_0, r)$. Do đó $J(\operatorname{Re} \tau) \ge e^{-C}$ trên đĩa, và $\lvert F_0 \rvert^2$ khả tích. Như trong Bước 4, $\log \lvert F_0 \rvert^2$ khả tích. Hàm $\log J$ cũng vậy, vì
$$ -C \le \log J \le \lvert F_0 \rvert^2 J - \log \lvert F_0 \rvert^2 . $$
Như trong Bước 4, trung bình của $\log \lvert F_0 \rvert^2$ trên đĩa không nhỏ hơn $\log \lvert F_0(\tau_0) \rvert^2 = 0$. Vậy trung bình của $\log J(\operatorname{Re} \tau)$ không vượt quá $\log J(\operatorname{Re} \tau_0)$, và đây là bất đẳng thức cho $v$. Theo @lem:otex-area-means, $v$ là điều hòa dưới.

*Tính lồi.* Nếu $v = -\infty$ tại mọi điểm thì $J = \infty$ trên $I$. Trong trường hợp còn lại, các hàm đã làm trơn $v_\varepsilon$ là trơn, điều hòa dưới và chỉ phụ thuộc vào $t = \operatorname{Re} \tau$. Đối với một hàm như vậy, $4 \, \partial \bar\partial v_\varepsilon$ là đạo hàm cấp hai theo $t$. Vậy $v_\varepsilon$ lồi theo $t$, và giảm dần về $v$ theo phần 6 của @prop:plsh-subharmonic. Do đó $-\log J$ là một giới hạn của các hàm lồi, nên là hàm lồi. Nếu hàm này có giá trị $-\infty$ tại một điểm của $I$ thì theo tính lồi, hàm này bằng $-\infty$ trên toàn bộ $I$. Vậy $J$ hữu hạn trên $I$.
:::

::: solution exr:otex-openness
*Phần 1.* Trên một đĩa thủng nhỏ, đặt $\psi = \varphi - \nu \log \lvert z \rvert$. Hàm này điều hòa dưới trên đĩa thủng đó, vì $\log \lvert z \rvert$ điều hòa. Theo phần 2 của @lem:otex-lelong, $\psi$ bị chặn trên ở gần 0. Gọi $\psi(0)$ là giới hạn trên của $\psi(z)$ khi $z \to 0$. Khi đó $\psi$ nửa liên tục trên.

Cho $\overline{D}(0, s)$ là một đĩa nhỏ. Cho $h$ là một hàm liên tục trên đĩa này, điều hòa ở bên trong, và $h \ge \psi$ trên đường tròn. Với $\varepsilon > 0$, hàm $\psi - h + \varepsilon \log(\lvert z \rvert / s)$ điều hòa dưới với $0 < \lvert z \rvert < s$. Hàm này dần đến $-\infty$ tại 0, và các giới hạn trên của hàm trên đường tròn không vượt quá 0. Vậy hàm này không vượt quá 0, và khi $\varepsilon \to 0$ ta được $\psi \le h$ với $z \ne 0$. Khi đó $\psi(0) \le h(0)$, và $h(0)$ là trung bình của $h$ trên đường tròn. Theo @eq:plsh-regular, ta có thể cho $h$ giảm dần về $\psi$ trên đường tròn. Vậy $\psi(0)$ không vượt quá trung bình của $\psi$, và $\psi$ điều hòa dưới ở gần 0.

Theo nguyên lý cực đại, giá trị lớn nhất của $\varphi$ hoặc của $\psi$ trên $\lvert z \rvert \le r$ cũng là giá trị lớn nhất trên đường tròn. Vậy $S_\psi(r) = S_\varphi(r) - \nu \log r$, và ta chia cho $\log r$. Ta được $\nu(\psi, 0) = \nu - \nu = 0$.

*Phần 2.* Ta có $0 \le \nu - 2k < 2$. Chọn $p > 1$ sao cho $p \, (\nu - 2k) < 2$, và cho $\frac1p + \frac1{p'} = 1$. Theo bất đẳng thức Hölder trên một đĩa nhỏ,
$$ \int \lvert z^k \rvert^2 e^{-\varphi} \, d\lambda = \int \lvert z \rvert^{-(\nu - 2k)} e^{-\psi} \, d\lambda \le \Bigl( \int \lvert z \rvert^{-p(\nu - 2k)} \, d\lambda \Bigr)^{1/p} \Bigl( \int e^{-p' \psi} \, d\lambda \Bigr)^{1/p'} . $$
Tích phân thứ nhất hữu hạn do cách chọn $p$. Hàm $p' \psi$ có số Lelong 0, nên tích phân thứ hai hữu hạn theo @lem:otex-one. Do đó $z^k \in \mathcal{I}(\varphi)_0$.

Bây giờ cho $f$ có cấp $j < k$ tại 0. Ở gần 0, ta có $\lvert f \rvert^2 \ge c \lvert z \rvert^{2j}$ và $e^{-\varphi} \ge c \lvert z \rvert^{-\nu}$ với $c > 0$. Vì $2j - \nu \le 2k - 2 - \nu \le -2$ nên tích của hai hàm này không khả tích ở gần 0. Vậy $\mathcal{I}(\varphi)_0$ gồm các mầm có cấp không nhỏ hơn $k$, và $z^k$ sinh ra iđêan này.

*Phần 3.* Hàm $(1 + \varepsilon) \varphi$ có số Lelong $(1 + \varepsilon) \nu$. Vì $\nu/2 < k + 1$ nên với $\varepsilon$ nhỏ ta cũng có $(1 + \varepsilon) \nu / 2 < k + 1$. Vậy $\lfloor (1 + \varepsilon) \nu / 2 \rfloor = k$, và theo phần 2, hai iđêan bằng nhau.
:::

::: solution exr:otex-sublevel
*Phần 1.* Tập $\Omega \times \mathbb{C}$ là giả lồi, và $G(z) + \operatorname{Re} \tau$ đa điều hòa dưới trên tập này. Theo phần 5 của @prop:plsh-operations, tập $\hat\Omega$ gồm tất cả các $(z, \tau)$ thỏa mãn $G(z) + \operatorname{Re} \tau < 0$ là giả lồi. Với $\operatorname{Re} \tau = \sigma \ge 0$, mặt cắt của tập này là $\Omega_\sigma$, và với $\operatorname{Re} \tau < 0$, mặt cắt là $\Omega$. Từ cận của $G$ ở gần $a$, ta được $G(a) = -\infty$, nên $(a, \tau) \in \hat\Omega$ với mọi $\tau$. Theo @thm:otex-berndtsson với trọng 0, lôgarit của nhân của mặt cắt tại $a$ là một hàm điều hòa dưới của $\tau \in \mathbb{C}$. Hàm này chỉ phụ thuộc vào $\operatorname{Re} \tau$. Hàm này khác $-\infty$, vì hằng số 1 bình phương khả tích trên tập bị chặn $\Omega$. Như trong @exr:otex-prekopa, đó là một hàm lồi của $\operatorname{Re} \tau$, và trên $[0, \infty)$ hàm này là $\kappa$.

*Phần 2.* Cho $G(z) \le \log \lvert z - a \rvert + C$ trên $B(a, \varrho)$. Nếu $e^{-C-\sigma} \le \varrho$ thì $\Omega_\sigma$ chứa hình cầu $B(a, e^{-C-\sigma})$. Theo phần 5 của @thm:berg-kernel, nhân của $\Omega_\sigma$ tại $a$ không vượt quá nhân của hình cầu này tại tâm, tức là 1 chia cho thể tích. Vậy
$$ \kappa(\sigma) \le \log \frac{n!}{\pi^n} + 2n (C + \sigma) \qquad \text{với giá trị lớn của } \sigma . $$
Trên mỗi khoảng bị chặn, $\kappa$ bị chặn trên, vì hàm này lồi trên $\mathbb{R}$ khi coi là hàm của $\operatorname{Re} \tau$. Vậy trên $[0, \infty)$, hàm $\kappa(\sigma) - 2n\sigma$ bị chặn trên và lồi. Nếu một hàm lồi tăng từ $\sigma_1$ đến $\sigma_2 > \sigma_1$ thì ở bên phải $\sigma_2$, hàm đó không nhỏ hơn hàm bậc nhất đi qua hai điểm tương ứng của đồ thị, nên dần đến $\infty$. Vậy hàm $\kappa(\sigma) - 2n\sigma$ không tăng.

*Phần 3.* Vì $G < 0$ nên $\Omega_0 = \Omega$. Hằng số 1 cho ta $K_{\Omega_\sigma}(a, a) \ge 1/\lambda(\Omega_\sigma)$. Theo phần 2,
$$ \log K_\Omega(a, a) = \kappa(0) \ge \kappa(\sigma) - 2 n \sigma \ge - \log \lambda(\Omega_\sigma) - 2 n \sigma . $$

*Phần 4.* Theo @prop:otex-green, $G$ thỏa mãn giả thiết, và $G \ge \log(\lvert z - a \rvert / R)$ cho ta $\Omega_\sigma \subseteq D(a, R e^{-\sigma})$. Gọi $H$ là hàm điều hòa trong phần 3 của mệnh đề đó, với $e^{H(a)} = c = c_\Omega(a)$. Khi đó $\Omega_\sigma$ là tập tất cả các $z$ thỏa mãn $\lvert z - a \rvert \, e^{H(z)} < e^{-\sigma}$, và với $\sigma$ lớn, $H(z)$ gần với $H(a)$ trên tập này. Vậy với mỗi $\varepsilon > 0$ và với $\sigma$ lớn, tập $\Omega_\sigma$ nằm giữa hai đĩa tâm $a$ có các bán kính $(1 \pm \varepsilon) e^{-\sigma} / c$. Do đó $e^{2\sigma} \lambda(\Omega_\sigma) \to \pi / c^2$. Phần 3 trở thành $K_\Omega(a, a) \ge c^2 / \pi$. Đây lại là bất đẳng thức Suita của @cor:otex-suita.
:::
