---
title: "Lời giải"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/solutions.md
source_hash: "1835c307"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dhol-opening
1. Với $(1, \frac12)$ lấy $\frac{1}{1 - z}$, và với $(i, -1)$ lấy $\frac{1}{1 + w}$. Cả hai hàm đều chỉnh hình trên $\Delta^2$.
2. Một đường thẳng qua $p$ gồm các điểm $p + \tau v$ với $v \ne 0$. Ta có $\lvert p + \tau v \rvert^2 = 1 + 2 \operatorname{Re}(\tau v_1) + \lvert \tau \rvert^2 \lvert v \rvert^2$. Nếu $v_1 \ne 0$ thì số này nhỏ hơn 1 với một $\tau$ nhỏ nào đó. Nếu $v_1 = 0$ thì số này không bao giờ nhỏ hơn 1. Vậy chỉ có một đường thẳng như vậy, đó là $z = 1$.
3. Câu trả lời là “không”. Khi $t \to 1$, các giá trị tại $(t, 0)$ là $h(t) + h(0) = h(t)$, và các giá trị này dần tới $\infty$.
:::

::: answer chk:dhol-definitions
1. Đó là nhánh của $\sqrt z$ trên $V$ có $g(\frac12) < 0$. Trên nửa dưới của $V$, hàm $f$ ứng với góc $\theta$ gần $2\pi$, nên ở đó $f(z)$ gần $-\frac{1}{\sqrt2}$.
2. Tập này là một tập mở trong mặt phẳng, nên là một miền chỉnh hình theo @prop:dhol-first. Tập này không liên thông, vì khoảng cách giữa hai tâm là 3 còn tổng hai bán kính là 2.
3. Hàm $\frac1w$ chỉnh hình trên $\Omega$ và không bị chặn gần $(0, 0)$.
:::

::: answer chk:dhol-hull
1. Bao là $\{a\}$. Các hàm $z_j - a_j$ bằng 0 tại $a$, nên bằng 0 trên bao.
2. Bao là đĩa $\{ (z, 0) : \lvert z \rvert \le 1 \}$. Các hàm $z$ và $w$ chỉ ra rằng bao là tập con của đĩa, và nguyên lý cực đại cho $f(\cdot, 0)$ chỉ ra rằng toàn bộ đĩa thuộc bao.
3. Với $\lvert z_0 \rvert < a$, toàn bộ đĩa $\{ (z_0, w) : \lvert w \rvert < 1 \}$ là tập con của $H$. Bao là $\{ (z_0, w) : \lvert w \rvert \le c \}$, theo nguyên lý cực đại và các hàm $z - z_0$ và $w$. Bao này compact.
:::

::: answer chk:dhol-radius
1. Đa đĩa có tâm 0 và bộ bán kính $(t, 2t)$ là tập con của $\Delta^2$ khi $2t \le 1$. Vậy $\delta_r(0, 0) = \frac12$. Với tâm $(0, \frac12)$, ta cần $\frac12 + 2t \le 1$. Vậy $\delta_r(0, \frac12) = \frac14$.
2. Hàm $h^{\lvert \nu \rvert} \partial^\nu f$ phải thuộc $\mathcal{O}(\Omega)$. Chỉ khi đó cận của hàm này trên $K$ mới đúng tại điểm $a$ của bao. Với một hàm $h$ chỉ liên tục, chứng minh không nói gì về $a$.
3. Câu trả lời là “không”. Theo @cor:dhol-radius, $\delta_r \ge 1$ trên $\hat K_\Omega$, và với $r = (1, \ldots, 1)$ thì số $\delta_r(z)$ là khoảng cách đến phần bù theo chuẩn $\max_j \lvert z_j \rvert$.
:::

::: answer chk:dhol-theorem
1. Hàm $f(z) = \frac{1}{1 - z}$ có các giá trị $f(z_k) = k$.
2. Trong bước cuối có một điểm hữu tỉ $a$ với $D_a \subseteq C$. Ta cần vô hạn điểm $z_j$ trong $D_a$ để $g$ có không điểm mọi cấp tại giới hạn của chúng.
3. Câu trả lời là “không”. Trên bao ta có $\lvert f \rvert \le \max_K \lvert f \rvert$, theo định nghĩa của bao.
:::

::: answer chk:dhol-examples
1. Lấy $\Omega = \mathbb{C}^2$, $f_1 = z$ và $f_2 = zw - 1$ trong @eq:dhol-by-functions.
2. Tập thứ nhất là một miền chỉnh hình: lấy $f = zw - 1$ và tập các điểm có $f \ne 0$. Tập thứ hai là $\mathbb{C}^2$ bỏ đi một điểm. Theo @cor:hart-isolated, mọi hàm trên tập này thác triển được đến điểm đó, nên tập này không là miền chỉnh hình.
3. Ở đây $N = \Omega$. Bao đóng của $N$ trong $\mathbb{C}^2$ là song đĩa đóng. Song đĩa đóng không là tập con của $\Omega$, nên $N$ không là khối đa diện giải tích trong $\Omega$. Theo @ex:dhol-center, $N$ cũng không là miền chỉnh hình.
:::

::: answer chk:dhol-reinhardt
1. Câu trả lời là “có”. Tập tương ứng trong mặt phẳng lôgarit là nửa mặt phẳng $2s + t < 0$. Chuỗi $\sum_k (z^2 w)^k$ hội tụ khi và chỉ khi $\lvert z \rvert^2 \lvert w \rvert < 1$.
2. Định lý tách cho ta một $\lambda$ thực nào đó và không nói gì về các số hữu tỉ. Ta có thể thay đổi $\lambda$ vì chỉ có hữu hạn bất đẳng thức ngặt cần được giữ đúng.
3. Bước $L \subseteq \Omega$ dùng giả thiết $\Omega$ đầy đủ. Ở đây $0 \in L$, nhưng $0 \notin \Omega$.
:::

::: answer chk:dhol-polynomial
1. Bao là đĩa đóng $\lvert z \rvert \le 2$. Thành phần bị chặn $\lvert z \rvert < 1$ của phần bù thuộc bao, và đa thức $z$ cho ta $\lvert z \rvert \le 2$.
2. Câu trả lời là “không”. Bao của tập này là đĩa $\{ (\zeta, 1) : \lvert \zeta \rvert \le 1 \}$, theo các đa thức $z$ và $w - 1$ và nguyên lý cực đại.
3. Ta có $M = \{ (u, 2u) : \lvert u \rvert < \frac12 \}$. Đây là phần của đường thẳng $v = 2u$ trong $\Delta^2$.
:::

## Bài tập

::: solution exr:dhol-two-points
Cho $z \in \Omega$ với $z \ne a$ và $z \ne b$. Có $i$ và $j$ với $z_i \ne a_i$ và $z_j \ne b_j$. Đặt
$$ f(\zeta) = \frac{\zeta_i - a_i}{z_i - a_i} \cdot \frac{\zeta_j - b_j}{z_j - b_j} . $$
Khi đó $f(a) = f(b) = 0$ và $f(z) = 1$. Vậy $z \notin \hat K_\Omega$, và $\hat K_\Omega = K$. Với một tập hữu hạn, lấy một thừa số cho mỗi điểm. Bao của một tập hữu hạn là chính tập đó.
:::

::: solution exr:dhol-shell
Cho $f \in \mathcal{O}(\Omega)$. Theo phần 1 của @cor:hart-isolated, $f$ có một thác triển $F \in \mathcal{O}(B(0, 1))$. Cho $\frac12 < \lvert z \rvert \le \frac34$. Theo @thm:hsev-maximum cho hình cầu bán kính $\frac34$, ta có $\lvert f(z) \rvert = \lvert F(z) \rvert \le \max_K \lvert f \rvert$. Vậy các điểm này thuộc bao. Theo phần 2 của @prop:dhol-hull, bao là tập con của hình cầu đóng bán kính $\frac34$. Vậy
$$ \hat K_\Omega = \{ z : \tfrac12 < \lvert z \rvert \le \tfrac34 \} . $$
Tập này không compact. Theo @thm:dhol-cartan-thullen, vỏ cầu không là miền chỉnh hình.
:::

::: solution exr:dhol-annulus
Trong $\mathbb{C}$, bao của $C$ là đĩa đơn vị đóng và bao của $A$ là đĩa $\lvert z \rvert \le 2$: hàm $z$ cho ta một bao hàm thức và nguyên lý cực đại cho ta bao hàm thức kia. Trong $\mathbb{C} \setminus \{0\}$ còn có hàm $\frac1z$. Hàm này cho ta $\lvert z \rvert \ge 1$ trên cả hai bao. Vậy $\hat C = C$ và $\hat A = A$ trong $\mathbb{C} \setminus \{0\}$.
:::

::: solution exr:dhol-ball-log
Với $\lvert z \rvert = e^s$ và $\lvert w \rvert = e^t$, điều kiện $e^{2s} + e^{2t} < 1$ có nghĩa là $s < 0$ và $t < \psi(s) = \frac12 \log(1 - e^{2s})$. Ta tính được
$$ \psi'(s) = - \frac{e^{2s}}{1 - e^{2s}} , \qquad \psi''(s) = - \frac{2 e^{2s}}{(1 - e^{2s})^2} < 0 . $$
Vậy $\psi$ là hàm lõm, và tập nằm dưới đồ thị của $\psi$ lồi. Với $s = t$ ta có $2 e^{2s} = 1$, nên $s = t = - \frac12 \log 2 \approx -0.347$. Tại đó hệ số góc là $- \frac{1/2}{1/2} = -1$.
:::

::: solution exr:dhol-hull-twice
1. Ta có $A \subseteq \hat A$, và $\lvert f \rvert \le \sup_A \lvert f \rvert$ trên $\hat A$. Vậy $\sup_{\hat A} \lvert f \rvert = \sup_A \lvert f \rvert$ với mỗi $f$. Các điều kiện cho bao của $\hat A$ và cho bao của $A$ là như nhau.
2. Một tập lớn hơn cho các điều kiện yếu hơn, nên các bao của $K$ và của $L$ là tập con của bao của $K \cup L$. Mỗi cạnh $S_i$ lồi và compact. Theo phần 2 của @prop:dhol-hull, bao của cạnh này là $S_i$. Hợp của các cạnh là biên của tam giác. Theo nguyên lý cực đại, phần bên trong của tam giác thuộc bao của hợp. Vậy bao này là toàn bộ tam giác, và lớn hơn $S_1 \cup S_2 \cup S_3$.
:::

::: solution exr:dhol-two-domains
1. Cho $z \in \hat K_{\Omega_1}$ và $f \in \mathcal{O}(\Omega_2)$. Hạn chế của $f$ trên $\Omega_1$ chỉnh hình, nên $\lvert f(z) \rvert \le \max_K \lvert f \rvert$.
2. Theo phần 1, vế trái là tập con của vế phải. Cho $z \in \hat K_{\Omega_2} \cap \Omega_1$ và $f \in \mathcal{O}(\Omega_1)$. Có các hàm $f_k \in \mathcal{O}(\Omega_2)$ hội tụ đều tới $f$ trên tập compact $K \cup \{z\} \subset \Omega_1$. Trong $\lvert f_k(z) \rvert \le \max_K \lvert f_k \rvert$, cho $k \to \infty$. Ta được $\lvert f(z) \rvert \le \max_K \lvert f \rvert$.
3. Cho $\Omega_1 = \mathbb{C} \setminus \{0\}$, $\Omega_2 = \mathbb{C}$ và cho $K$ là đường tròn đơn vị. Theo @exr:dhol-annulus, $\hat K_{\Omega_1} = K$, còn $\hat K_{\Omega_2} \cap \Omega_1$ là đĩa đóng bỏ đi điểm 0.
:::

::: solution exr:dhol-hyperplane
Cho $K \subset \Omega$ là tập compact khác rỗng, và đặt $m = \min_K \lvert \ell \rvert > 0$. Hàm $\frac1\ell$ cho ta $\lvert \ell \rvert \ge m$ trên $\hat K_\Omega$. Vậy bao là tập con của tập mọi điểm của bao lồi đóng của $K$ có $\lvert \ell \rvert \ge m$. Tập này đóng và bị chặn, và là tập con của $\Omega$. Theo phần 3 của @prop:dhol-hull, $\hat K_\Omega$ compact.

Giả sử $V$, $W$ và $g$ chỉ ra rằng $\Omega$ không là miền tồn tại của $f = \frac1\ell$. Lấy $C$ và $p$ từ @lem:dhol-boundary. Khi đó $\ell(p) = 0$, vì $p \notin \Omega$. Hàm $g$ bị chặn gần $p$. Nhưng $g = \frac1\ell$ trên $C$, và $\frac1\ell$ không bị chặn trên $C$ gần điểm biên $p$ của $C$. Ta gặp mâu thuẫn.
:::

::: solution exr:dhol-real-line
Dùng @thm:hart-figure cho $n = 2$ với $D = \mathbb{C}$, $D_0 = \mathbb{C} \setminus \mathbb{R}$, $b = 0$ và $R = \infty$. Tập trong định lý là
$$ \{ (z, w) \in \mathbb{C}^2 : z \notin \mathbb{R} \text{ hoặc } \lvert w \rvert > 0 \} = \mathbb{C}^2 \setminus L , $$
và mỗi hàm trên tập này thác triển được lên $D \times \mathbb{C} = \mathbb{C}^2$. Vậy $\mathbb{C}^2 \setminus L$ không là miền chỉnh hình. Phần bù của đường thẳng phức $w = 0$ thì là miền chỉnh hình theo @exr:dhol-hyperplane, với hàm $\frac1w$. Đường thẳng thực quá nhỏ để làm một hàm dừng lại.
:::

::: solution exr:dhol-increasing
1. Cho $z$ và $w$ thuộc hợp. Khi đó cả hai điểm thuộc cùng một $\Omega_k$, và đoạn thẳng nối chúng là tập con của $\Omega_k$. Vậy hợp lồi và mở. Áp dụng phần 1 của @prop:dhol-operations.
2. Lấy hai song đĩa trong @ex:hart-bidiscs. Cả hai đều lồi, và hợp $\Omega$ của chúng liên thông, vì cả hai chứa 0. Hợp này là một miền Reinhardt đầy đủ. Điểm $(1.2, 1.2)$ không thuộc $\Omega$, nhưng thuộc $\hat\Omega$, vì $1.2^2 = 1.44 < 2$. Vậy $\Omega$ không lồi lôgarit. Theo @thm:dhol-reinhardt, $\Omega$ không là miền chỉnh hình.
:::

::: solution exr:dhol-preimage
1. Tập thứ nhất là $f^{-1}(D)$ với nửa mặt phẳng $D = \{ \operatorname{Re} \zeta > 0 \}$, và tập mở này trong mặt phẳng là một miền chỉnh hình. Theo @prop:dhol-first, tích $\Omega \times \mathbb{C}$ là một miền chỉnh hình. Tập thứ hai là nghịch ảnh của $\Delta$ qua $(z, w) \mapsto w f(z)$. Cả hai lần đều áp dụng phần 4 của @prop:dhol-operations.
2. Cho $\Omega = H$ là hình Hartogs @eq:dhol-figure, $D = \Delta^2$, và cho $F \colon H \to \mathbb{C}^2$ là ánh xạ $F(z, w) = (z, w)$. Khi đó $D$ là một miền chỉnh hình, còn $F^{-1}(D) = H$ thì không.
:::

::: solution exr:dhol-zero-set
Cho $z \in \hat K_\Omega$. Các hàm $f_i$ bằng 0 trên $K$, nên $f_i(z) = 0$ với mọi $i$, và $z \in Z$. Vậy $\hat K_\Omega \subseteq Z$. Một điểm $z \in Z$ thuộc $\hat K_Z$ khi và chỉ khi $\lvert f(z) \rvert \le \max_K \lvert f \rvert$ với mọi $f \in \mathcal{O}(\Omega)$, vì chỉ các giá trị của $f$ trên $Z$ xuất hiện. Vậy $\hat K_Z = \hat K_\Omega \cap Z = \hat K_\Omega$. Tập này compact theo @thm:dhol-cartan-thullen.

Với $Z = \{ zw = 1 \}$, các điểm của $K$ là $(\zeta, \bar\zeta)$ với $\lvert \zeta \rvert = 1$. Đây là đường tròn $K_2$ trong @ex:dhol-circles, và đường tròn này là bao của chính nó.
:::

::: solution exr:dhol-times-c
Nếu $\Omega$ là một miền chỉnh hình thì $\Omega \times \mathbb{C}$ cũng vậy, theo @prop:dhol-first. Ngược lại, giả sử $\Omega \times \mathbb{C}$ là một miền chỉnh hình, và cho $K \subset \Omega$ là tập compact khác rỗng. Ta tìm bao $Q$ của $K \times \{0\}$ trong $\Omega \times \mathbb{C}$. Hàm $w$ chỉ ra rằng $w = 0$ trên $Q$. Nếu $f \in \mathcal{O}(\Omega)$ thì $(z, w) \mapsto f(z)$ chỉnh hình trên tích, nên $z \in \hat K_\Omega$ với $(z, 0) \in Q$. Nếu $z \in \hat K_\Omega$ và $F \in \mathcal{O}(\Omega \times \mathbb{C})$ thì $F(\cdot, 0) \in \mathcal{O}(\Omega)$ và $\lvert F(z, 0) \rvert \le \max_{K \times \{0\}} \lvert F \rvert$. Vậy $Q = \hat K_\Omega \times \{0\}$. Theo @thm:dhol-cartan-thullen, $Q$ compact, nên $\hat K_\Omega$ cũng compact. Theo cùng định lý đó, $\Omega$ là một miền chỉnh hình.
:::

::: solution exr:dhol-compute
1. Đặt $\alpha = \frac{2j}{2j + k}$, $\beta = \frac{k}{2j + k}$, $x = \lvert z \rvert^2$ và $y = \lvert w \rvert^4$. Khi đó $\alpha + \beta = 1$. Với $j, k > 0$, bất đẳng thức giữa các trung bình có trọng số cho ta
$$ \Bigl( \frac x\alpha \Bigr)^\alpha \Bigl( \frac y\beta \Bigr)^\beta \le \alpha \cdot \frac x\alpha + \beta \cdot \frac y\beta = x + y \le 1 . $$
Nâng lên lũy thừa $\frac{2j + k}4$. Kết quả là $x^{j/2} y^{k/4} \le \alpha^{j/2} \beta^{k/4}$, và đẳng thức xảy ra tại $x = \alpha$, $y = \beta$ trên biên của $E$. Vậy supremum trên $E$ là vế phải. Với $j = 0$ hoặc $k = 0$, supremum là 1, đúng như trong công thức.

2. Cho $(z, w) \in E$. Có $q < 1$ với $(\frac zq, \frac wq) \in E$, nên $\lvert z^j w^k \rvert \le q^{j + k} M_{jk}$. Chuỗi hội tụ trên $E$ nhờ so sánh với $\sum q^{j + k}$. Vậy $E$ là tập con của miền hội tụ $G$.

Giả sử $G \ne E$. Theo @prop:hart-log-convex, $G$ là một miền Reinhardt đầy đủ. Nếu $(z, w) \in G \setminus E$ thì ở gần điểm này có những điểm của $G$ có các môđun lớn hơn. Vậy $G$ chứa một điểm $(z, w)$ với $\lvert z \rvert^2 + \lvert w \rvert^4 > 1$ và $z, w \ne 0$. Đặt $u = (\log \lvert z \rvert, \log \lvert w \rvert)$ và $\psi(s, t) = e^{2s} + e^{4t}$. Vì $\psi(u) > 1$ nên có $\sigma > 0$ sao cho $v = u - \sigma (1, 1)$ thỏa mãn $\psi(v) = 1$. Đặt $\lambda = \nabla\psi(v)$. Cả hai thành phần của $\lambda$ đều dương. Hàm $\psi$ lồi, nên $\psi(v) + \lambda \cdot (y - v) \le \psi(y) < 1$ với $y \in \log \lvert E \rvert$. Vậy $\lambda \cdot y \le \lambda \cdot v < \lambda \cdot u$, nghĩa là
$$ \log \sup_E \lvert z \rvert^{\lambda_1} \lvert w \rvert^{\lambda_2} < \lambda \cdot u . $$
Phần 1 cũng đúng với các số mũ thực $j, k > 0$, và công thức trong phần đó liên tục theo các số mũ này. Vậy bất đẳng thức ngặt vẫn đúng với các số hữu tỉ gần $\lambda_1$ và $\lambda_2$. Nhân với một mẫu số chung. Ta được các số nguyên $j, k > 0$ với $\frac{\lvert z^j w^k \rvert}{M_{jk}} = \kappa > 1$. Theo phần 1, $M_{Nj, Nk} = M_{jk}^N$. Vậy số hạng ứng với chỉ số $(Nj, Nk)$ là $\kappa^N$, và chuỗi không hội tụ tại $(z, w)$. Điều này mâu thuẫn với $(z, w) \in G$.

3. Chương trình trong `examples/N15/hulls/` cho ta các giá trị sau.

| $d$ | $\lvert w \rvert = 0.88$ | $\lvert w \rvert = 0.91$ |
| --- | --- | --- |
| 10 | 0.874 | 1.143 |
| 20 | 0.767 | 1.306 |
| 40 | 0.603 | 1.705 |
| 80 | 0.364 | 2.953 |

Các số hạng lớn nhất dần tới 0 ở cột bên trái và tăng ở cột bên phải. Biên nằm tại $\lvert w \rvert^4 = 1 - 0.36 = 0.64$, nên $\lvert w \rvert \approx 0.8944$. Số này nằm giữa hai giá trị đã thử.
:::

::: solution exr:dhol-triangle-smooth
Theo @exr:hart-triangle, $f(z, w) = \sum_{j \ge 0} \sum_{k \in \mathbb{Z}} c_{jk} z^j w^k$ trên $T$, với sự hội tụ chuẩn tắc trên các tập con compact. Theo @thm:hsev-weierstrass, ta có thể lấy đạo hàm từng số hạng. Với $0 < \lvert w \rvert < 1$, điểm $(0, w)$ thuộc $T$, và
$$ \partial_z^j f(0, w) = j! \sum_{k \in \mathbb{Z}} c_{jk} w^k . $$
Đây là chuỗi Laurent của một hàm chỉnh hình trên $0 < \lvert w \rvert < 1$. Theo giả thiết, hàm này bị chặn. Theo @thm:laur-riemann-removable, hàm này thác triển được đến $w = 0$. Vậy $c_{jk} = 0$ với $k < 0$. Kết luận này đúng với mỗi $j \ge 0$.

Vậy chuỗi Laurent là một chuỗi lũy thừa hội tụ trên $T$. Cho $0 < c < c' < 1$. Điểm $(c, c')$ thuộc $T$. Theo @lem:hart-abel, chuỗi hội tụ chuẩn tắc trên các tập con compact của $\{ \lvert z \rvert < c, \lvert w \rvert < c' \}$. Các song đĩa này lấp đầy $\Delta^2$. Tổng của chuỗi là thác triển của $f$.

Tập $\Delta^2$ liên thông và không là tập con của $T$. Vậy $V = \Delta^2$ và $W = T$ chỉ ra rằng $T$ không là miền tồn tại của $f$.
:::

::: solution exr:dhol-powers
1. Đây là phần 2 với $p = 1$ và $q = 2$.

2. Trên tập $K$ ta có $z^q w^p = \zeta^{pq} \bar\zeta^{pq} = 1$ và $\lvert z \rvert = \lvert w \rvert = 1$. Vậy trên $\hat K$ ta có $z^q w^p = 1$, $\lvert z \rvert \le 1$ và $\lvert w \rvert \le 1$. Suy ra $\lvert z \rvert = \lvert w \rvert = 1$. Cho $(z, w)$ là một điểm như vậy. Chọn $\alpha$ với $\alpha^p = z$. Khi đó $(w \alpha^q)^p = w^p z^q = 1$. Vậy $w \alpha^q$ là một căn bậc $p$ của đơn vị. Trên tập các căn bậc $p$ của đơn vị, ánh xạ $\eta \mapsto \eta^q$ là một song ánh, vì $p$ và $q$ không có ước chung nào lớn hơn 1. Vậy có $\eta$ với $\eta^p = 1$ và $\eta^q = (w \alpha^q)^{-1}$. Đặt $\zeta = \alpha \eta$. Khi đó $\lvert \zeta \rvert = 1$, $\zeta^p = z$ và $w \zeta^q = w \alpha^q \eta^q = 1$. Vậy $w = \bar\zeta^q$, và $(z, w) \in K$.

3. Bao là $D = \{ (t^p, t^q) : \lvert t \rvert \le 1 \}$. Với một đa thức $P$, hàm $t \mapsto P(t^p, t^q)$ tuân theo nguyên lý cực đại trên đĩa. Vậy $D$ là tập con của bao. Trên $K$, và do đó trên bao, ta có $z^q - w^p = 0$ và $\lvert z \rvert \le 1$. Cho $(z, w)$ là một điểm có các tính chất này. Nếu $z = 0$ thì $w = 0$ và ta lấy $t = 0$. Nếu $z \ne 0$, chọn $\alpha$ với $\alpha^p = z$. Khi đó $(w \alpha^{-q})^p = w^p z^{-q} = 1$. Như trong phần 2, có $\eta$ với $\eta^p = 1$ và $\eta^q = w \alpha^{-q}$. Với $t = \alpha\eta$, ta được $t^p = z$, $t^q = w$ và $\lvert t \rvert \le 1$.
:::

::: solution exr:dhol-tube
Viết $z = x + iy$ với $x, y \in \mathbb{R}^2$, và gọi $q(z)$ là vế trái của @eq:dhol-tube. Khi đó
$$ \operatorname{Re} q(z) = x_1 + x_2 - \frac\varepsilon2 \lvert x \rvert^2 + \frac\varepsilon2 \lvert y \rvert^2 . $$
Trên $\Theta$ ta có $0 \le x_j \le 1$, nên $x_1 + x_2 \ge \lvert x \rvert^2 \ge \frac\varepsilon2 \lvert x \rvert^2$.

1. Với $z \in M_\lambda$, từ đó ta có $\frac\varepsilon2 \lvert y \rvert^2 \le \lambda (1 - \frac\varepsilon2) \le 1$, nên $\lvert y \rvert^2 \le \frac2\varepsilon$. Biên của $\Theta$ gồm $L$ và cạnh $x_1 + x_2 = 1$. Trên cạnh này $\lvert x \rvert^2 < 1$, trừ tại các đỉnh $e_1$ và $e_2$, là những điểm thuộc $L$. Tại các điểm còn lại, $\operatorname{Re} q(z) > 1 - \frac\varepsilon2$, nên $z \notin M_\lambda$. Khẳng định thứ hai được chứng minh. Với $\lambda = 0$ ta có $0 = \operatorname{Re} q(z) \ge (1 - \frac\varepsilon2) \lvert x \rvert^2 + \frac\varepsilon2 \lvert y \rvert^2$, nên $z = 0$.

2. Tập $M_\lambda$ đóng, và bị chặn theo phần 1, nên compact. Cho $F \in \mathcal{O}(T_\omega)$, và gọi $m$ là giá trị lớn nhất của $\lvert F \rvert$ trên $M_\lambda$. Các điểm của $M_\lambda$ có $\operatorname{Re} z \in L$ thuộc $K$. Giả sử $\lvert F \rvert < m$ tại mọi điểm như vậy. Khi đó tập compact $E = \{ z \in M_\lambda : \lvert F(z) \rvert = m \}$ chỉ chứa các điểm có $\operatorname{Re} z$ thuộc phần trong của $\Theta$. Cho $a \in E$ là một điểm mà tại đó $\operatorname{Re} z_1$ nhỏ nhất. Ta có $\frac{\partial q}{\partial z_2}(a) = 1 - \varepsilon a_2 \ne 0$, vì phần thực của số này dương. Theo định lý hàm ẩn trong @thm:hsev-inverse, có một hàm chỉnh hình $\varphi$ ở gần $a_1$ với $\varphi(a_1) = a_2$ và $q(\zeta, \varphi(\zeta)) = q(a)$. Với $\zeta$ gần $a_1$, điểm $(\zeta, \varphi(\zeta))$ có phần thực thuộc $\Theta$, nên thuộc $M_\lambda$. Môđun của $F(\zeta, \varphi(\zeta))$ có một cực đại địa phương tại $a_1$, nên theo @thm:cif-maximum-modulus, hàm hợp này là hàm hằng ở gần $a_1$. Nhưng khi đó $E$ chứa những điểm có $\operatorname{Re} z_1$ nhỏ hơn, mâu thuẫn. Vậy $\max_{M_\lambda} \lvert F \rvert \le \max_K \lvert F \rvert$ với mọi $F$, và $M_\lambda$ là tập con của bao của $K$.

3. Đặt $r = (1, 1)$ và gọi $\delta = \delta_r$ là hàm ứng với tập mở $T_\omega$. Gọi $\Lambda$ là tập mọi $\lambda \in [0, 1]$ có $M_\lambda \subset T_\omega$. Theo phần 1, $0 \in \Lambda$. Ta chỉ ra rằng $\Lambda$ vừa mở vừa đóng trong $[0, 1]$.

*Mở.* Nếu trái lại thì có $\lambda \in \Lambda$, các số $\lambda_k \to \lambda$ và các điểm $z_k \in M_{\lambda_k} \setminus T_\omega$. Theo phần 1, các điểm này bị chặn. Một dãy con hội tụ tới một điểm $z$, và $z \in M_\lambda$. Phần bù của $T_\omega$ đóng, nên $z \notin T_\omega$, mâu thuẫn.

*Đóng.* Cho $\lambda_k \in \Lambda$ và $\lambda_k \to \lambda$. Cho $z \in M_\lambda$. Nếu $\operatorname{Re} z \in L$ thì $z \in T_\omega$. Trong trường hợp còn lại, $\operatorname{Re} z$ thuộc phần trong của $\Theta$. Hàm $q(z_1, \cdot)$ không phải là hàm hằng ở gần $z_2$, nên là ánh xạ mở tại đó (@thm:argp-open-mapping). Vậy có các điểm $z_k \to z$ với $q(z_k) = \lambda_k (1 - \frac\varepsilon2)$ khi $k$ đủ lớn, và $z_k \in M_{\lambda_k}$. Tập $K$ là một tập con compact của $T_\omega$, nên $\delta(K) > 0$. Theo phần 2 và @cor:dhol-radius, $\delta(z_k) \ge \delta(K)$. Khi $k$ đủ lớn, điểm $z$ thuộc đa đĩa $P(z_k, \delta(K) r) \subseteq T_\omega$. Vậy $z \in T_\omega$ và $\lambda \in \Lambda$.

Vì $[0, 1]$ liên thông nên $\Lambda = [0, 1]$.

4. Cho $x$ thuộc phần trong của $\Theta$. Đặt $\lambda = \bigl( x_1 + x_2 - \frac\varepsilon2 \lvert x \rvert^2 \bigr) / (1 - \frac\varepsilon2)$. Vì $x_1 + x_2 < 1$ nên $0 \le \lambda \le 1$ nếu $\varepsilon$ đủ nhỏ. Vậy $x \in M_\lambda \subset T_\omega$, nghĩa là $x \in \omega$. Theo phần 2 và @cor:dhol-radius, ta còn biết nhiều hơn: $\delta(x) \ge \delta(K)$. Phần thực của các điểm của $P(z, tr)$ là các điểm của hình vuông mở có tâm $\operatorname{Re} z$ và cạnh $2t$. Vậy $\delta(z)$ chỉ phụ thuộc vào $\operatorname{Re} z$, và $\delta(K)$ là giá trị nhỏ nhất của $\delta$ trên $L$. Số $t_0 > 0$ này không phụ thuộc vào $\varepsilon$. Vậy với mỗi $x$ thuộc phần trong của $\Theta$, hình vuông mở có tâm $x$ và cạnh $2 t_0$ là tập con của $\omega$. Các hình vuông này phủ tam giác đóng $\Theta$. Vậy $\Theta \subseteq \omega$.
:::

::: solution exr:dhol-sheets
Ví dụ này và các bước của nó do ta tự xây dựng.

1. Trong mỗi tập trong ba tập, $\theta$ chạy trong một khoảng có độ dài không vượt quá $\frac{7\pi}4 < 2\pi$, nên $\theta$ là một hàm liên tục trên tập đó. Mỗi $A_i$ là tích của một hình quạt của hình vành khăn $1 < \lvert z \rvert < 2$ và một đĩa hoặc một hình vành khăn trong mặt phẳng $w$, nên $A_i$ liên thông. Tập $A_0$ cắt $A_1$ và $A_2$. Vậy $\Omega$ liên thông. Trên $A_0 \cap A_1$, hai giá trị của $\theta$ thuộc $(-\pi, 0)$ và $(-\frac{7\pi}4, 0)$. Hiệu của hai giá trị này là một bội của $2\pi$ và có giá trị tuyệt đối nhỏ hơn $2\pi$, nên hai giá trị bằng nhau. Trên $A_0 \cap A_2$ cũng như vậy, với các khoảng $(-\pi, 0)$ và $(-\pi, \frac{3\pi}4)$. Các tập $A_1$ và $A_2$ không giao nhau, vì $\lvert w \rvert < 1$ trên tập thứ nhất và $\lvert w \rvert > 2$ trên tập thứ hai. Vậy $f$ được xác định đúng đắn. Trên mỗi $A_i$, hàm này là một nhánh của $\sqrt z$, nên chỉnh hình.

2. Gọi $D$ là hình quạt $1 < \rho < 2$, $-\pi < \theta < \frac{3\pi}4$, và gọi $D_0 \subset D$ là phần có $\theta < 0$. Khi đó
$$ A_0 \cup A_2 = \{ (z, w) \in D \times \mathbb{C} : \lvert w \rvert < 3 , \ z \in D_0 \text{ hoặc } \lvert w \rvert > 2 \} . $$
Theo @thm:hart-figure với $b = 2$ và $R = 3$, mỗi hàm chỉnh hình trên tập này thác triển được lên $D \times D(0, 3) = V$.

3. Gọi $U$ là tập gồm các điểm có $\frac\pi4 < \theta < \frac{3\pi}4$ và $\lvert w \rvert < 1$. Tập này là tập con của $V$. Cũng chính các điểm đó có góc $\theta - 2\pi$ trong $(-\frac{7\pi}4, -\frac{5\pi}4)$, nên $U \subset A_1$. Theo @thm:hsev-identity, $\tilde f = \rho^{1/2} e^{i\theta/2}$ trên miền $V$, với $\theta$ trong $(-\pi, \frac{3\pi}4)$. Trên $U \subset A_1$ ta có $f = \rho^{1/2} e^{i(\theta - 2\pi)/2} = -\tilde f$.

4. Giả sử $\Omega'$ là một tập như vậy, và cho $f' \in \mathcal{O}(\Omega')$ là một thác triển của $f$. *Trường hợp $V \subseteq \Omega'$.* Khi đó $f' = f = \tilde f$ trên $A_0$, nên $f' = \tilde f$ trên $V$ theo @thm:hsev-identity. Trên $U$, từ đó ta có $f = f' = \tilde f = -f$. Nhưng $f$ không có không điểm. *Trường hợp $V \not\subseteq \Omega'$.* Đặt $W = A_0 \cup A_2$. Mỗi $h \in \mathcal{O}(\Omega')$ có hạn chế trên $\Omega$ là một hàm chỉnh hình, và theo phần 2 có một hàm trong $\mathcal{O}(V)$ trùng với $h$ trên $W$. Vậy $\Omega'$ không là miền chỉnh hình. Cả hai trường hợp đều không thể xảy ra.

Các hàm trên $\Omega$ cần một không gian lớn hơn không phải là tập con của $\mathbb{C}^2$. Ta lấy một bản sao của $\Omega$ và một bản sao của $V$, rồi chỉ dán chúng dọc theo $A_0 \cup A_2$. Phía trên các điểm của $U$, không gian mới có hai tờ. Mọi hàm trên $\Omega$ thác triển được lên không gian này, và $f$ có các giá trị khác nhau trên hai tờ. Trường hợp tương tự trong mặt phẳng là mặt của $\sqrt z$.
:::

::: solution exr:dhol-lean
Nếu $z$ không thuộc bao lồi đóng thì có một hàm tuyến tính phức $f$ sao cho $\operatorname{Re} f(w) < u < \operatorname{Re} f(z)$ với mọi $w \in K$. Ta áp dụng giả thiết cho $e^f$.

```lean
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.LocallyConvex.Separation
import Mathlib.Analysis.SpecialFunctions.ExpDeriv

theorem mem_closure_convexHull_of_norm_le {E : Type*} [NormedAddCommGroup E]
    [NormedSpace ℂ E] {K : Set E} {z : E}
    (hz : ∀ f : E → ℂ, Differentiable ℂ f → ∃ w ∈ K, ‖f z‖ ≤ ‖f w‖) :
    z ∈ closure (convexHull ℝ K) := by
  by_contra h
  obtain ⟨f, u, h1, h2⟩ := RCLike.geometric_hahn_banach_closed_point (𝕜 := ℂ)
    (convex_convexHull ℝ K).closure isClosed_closure h
  obtain ⟨w, hw, hle⟩ := hz (fun x => Complex.exp (f x)) f.differentiable.cexp
  have h3 : (f w).re < u := h1 w (subset_closure (subset_convexHull ℝ K hw))
  have h4 : u < (f z).re := h2
  rw [Complex.norm_exp, Complex.norm_exp, Real.exp_le_exp] at hle
  linarith
```

Thư viện viết các tập đóng và các bất đẳng thức ngặt theo cùng cách như @cor:hahn-closed-convex. Ta không cần giả thiết về số chiều, và $K$ không nhất thiết compact.
:::
