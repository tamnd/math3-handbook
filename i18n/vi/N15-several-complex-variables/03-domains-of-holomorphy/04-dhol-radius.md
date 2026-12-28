---
title: "Thác triển từ bao"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/04-dhol-radius.md
source_hash: "3411d153"
translator: agent
reviewed_by: ""
---

Tại một điểm $a$ của bao, mỗi đạo hàm của mỗi hàm bị chặn bởi các giá trị của đạo hàm ấy trên $K$. Các ước lượng Cauchy chặn các giá trị này. Kết quả là một chuỗi Taylor tại $a$ hội tụ trên một đa đĩa có kích thước phụ thuộc vào $K$ mà không phụ thuộc vào $a$.

## Kích thước của một đa đĩa trong miền

Cố định bộ bán kính $r = (r_1, \ldots, r_n)$ với mọi $r_j > 0$. Với $t > 0$, đặt $tr = (t r_1, \ldots, t r_n)$, và đặt $P(z, \infty r) = \mathbb{C}^n$. Với một tập mở $\Omega$ và $z \in \Omega$, đặt
$$ \delta_r(z) = \sup \{ t > 0 : P(z, tr) \subseteq \Omega \} , \qquad \delta_r(M) = \inf_{z \in M} \delta_r(z) \quad (M \subseteq \Omega) . $$ {#eq:dhol-delta}
Với $\Omega = \mathbb{C}^n$ ta có $\delta_r = \infty$, và ta đặt $\delta_r(\emptyset) = \infty$. Với chuẩn $\lVert z \rVert_r = \max_j \frac{\lvert z_j \rvert}{r_j}$, đa đĩa $P(z, tr)$ là hình cầu $\lVert \zeta - z \rVert_r < t$. Vậy với $\Omega \ne \mathbb{C}^n$, số $\delta_r(z)$ là khoảng cách từ $z$ đến phần bù của $\Omega$ theo chuẩn này. Suy ra $P(z, \delta_r(z) r) \subseteq \Omega$, và
$$ \lvert \delta_r(z) - \delta_r(w) \rvert \le \lVert z - w \rVert_r . $$
Vậy $\delta_r$ liên tục và dương trên $\Omega$, và $\delta_r(K) > 0$ với mỗi tập compact $K \subset \Omega$.

## Mọi hàm thác triển được cùng nhau

::: lemma lem:dhol-radius (Chuỗi Taylor tại một điểm của bao) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở và $K \subset \Omega$ là tập compact. Giả sử $h \in \mathcal{O}(\Omega)$ thỏa mãn $\lvert h \rvert \le \delta_r$ trên $K$, và cho $a \in \hat K_\Omega$ với $h(a) \ne 0$. Khi đó với mỗi $f \in \mathcal{O}(\Omega)$, chuỗi Taylor của $f$ tại $a$ hội tụ chuẩn tắc trên mỗi tập con compact của đa đĩa $P(a, \lvert h(a) \rvert r)$.
:::

Với một hàm hằng $h$, bổ đề nói rằng: nếu $0 < t < \infty$ và $t \le \delta_r(K)$ thì chuỗi Taylor tại mỗi điểm $a$ của bao hội tụ trên $P(a, tr)$. @fig:dhol-radius cho thấy trường hợp này. Với một hàm $h$ tùy ý, bổ đề mạnh hơn, còn chứng minh thì vẫn như vậy. Khi đó bổ đề so sánh $\delta_r$ trên bao với môđun của một hàm chỉnh hình bất kỳ, chứ không chỉ với các hằng số.

::: figure fig:dhol-radius {fig=n15-dhol-radius width=0.95 panels=2}
Hình Hartogs với $a = 0.4$ và $b = 0.6$, trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Tập compact $K$ là đường tròn $z = 0.7$, $\lvert w \rvert = 0.8$. Bên trái: quanh mỗi điểm của $K$ có một song đĩa bán kính 0.2 trong $H$. Bên phải: một điểm của bao có $\lvert w \rvert = 0.65$, gần biên. Mọi chuỗi Taylor tại điểm này đều hội tụ trên song đĩa có cùng bán kính 0.2, và song đĩa này vượt ra ngoài $H$.
:::

::: proof
Cố định $f \in \mathcal{O}(\Omega)$ và một số $q$ với $0 < q < 1$. Tập
$$ S = \{ \zeta : \text{có } z \in K \text{ sao cho } \lvert \zeta_j - z_j \rvert \le q \lvert h(z) \rvert r_j \text{ với mọi } j \} $$ {#eq:dhol-enlarged}
là ảnh của $K \times \overline{\Delta}^n$ qua ánh xạ liên tục $(z, \omega) \mapsto (z_j + q \lvert h(z) \rvert r_j \omega_j)_j$. Vậy $S$ compact. Tập này là tập con của $\Omega$, vì $q \lvert h(z) \rvert < \delta_r(z)$ với $z \in K$. Đặt $M = \max_S \lvert f \rvert$.

Cho $\nu$ là một đa chỉ số và cho $z \in K$. Nếu $h(z) \ne 0$ thì $\lvert f \rvert \le M$ trên $P(z, q \lvert h(z) \rvert r)$, và @prop:hsev-estimates cho ta
$$ \bigl\lvert h(z)^{\lvert \nu \rvert} \, \partial^\nu f(z) \bigr\rvert \le \frac{\nu! \, M}{q^{\lvert \nu \rvert} r^\nu} . $$ {#eq:dhol-transfer}
Nếu $h(z) = 0$ thì vế trái bằng 0 khi $\nu \ne 0$, và bằng $\lvert f(z) \rvert \le M$ khi $\nu = 0$. Vậy @eq:dhol-transfer đúng với mọi $z \in K$.

Hàm $h^{\lvert \nu \rvert} \partial^\nu f$ chỉnh hình trên $\Omega$. Theo định nghĩa của bao, cận @eq:dhol-transfer cũng đúng tại $z = a$. Đây là bước dùng đến bao.

Bây giờ cho $\zeta \in P(a, q^2 \lvert h(a) \rvert r)$. Số hạng của chuỗi Taylor ứng với chỉ số $\nu$ thỏa mãn
$$ \Bigl\lvert \frac{\partial^\nu f(a)}{\nu!} (\zeta - a)^\nu \Bigr\rvert \le \frac{M}{q^{\lvert \nu \rvert} \lvert h(a) \rvert^{\lvert \nu \rvert} r^\nu} \cdot q^{2 \lvert \nu \rvert} \lvert h(a) \rvert^{\lvert \nu \rvert} r^\nu = M q^{\lvert \nu \rvert} . $$
Tổng của các vế phải là $\frac{M}{(1 - q)^n}$ theo @eq:hsev-geometric. Vậy chuỗi hội tụ chuẩn tắc trên $P(a, q^2 \lvert h(a) \rvert r)$. Mỗi tập con compact của $P(a, \lvert h(a) \rvert r)$ là tập con của một đa đĩa như vậy, nếu $q$ đủ gần 1.
:::

Tập $S$ phụ thuộc vào $q$, và cận $M$ phụ thuộc vào $q$ và $f$. Đa đĩa thì không phụ thuộc vào $f$. Đó là lý do vì sao mọi hàm thác triển được cùng nhau.

::: corollary cor:dhol-radius (Khoảng cách từ bao đến biên) {lean="none: thư viện không có hệ quả này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền chỉnh hình và $K \subset \Omega$ là tập compact.

1. Nếu $h \in \mathcal{O}(\Omega)$ và $\lvert h \rvert \le \delta_r$ trên $K$, thì $\lvert h \rvert \le \delta_r$ trên $\hat K_\Omega$.
2. Ta có $\delta_r(\hat K_\Omega) = \delta_r(K)$.
:::

::: proof
*Phần 1.* Cho $a \in \hat K_\Omega$ và giả sử $\lvert h(a) \rvert > \delta_r(a)$. Khi đó $\delta_r(a)$ hữu hạn. Đặt $V = P(a, \lvert h(a) \rvert r)$ và $W = P(a, \delta_r(a) r) \subseteq \Omega$. Theo định nghĩa của $\delta_r(a)$, đa đĩa $V$ không là tập con của $\Omega$. Cho $f \in \mathcal{O}(\Omega)$. Theo @lem:dhol-radius và @thm:hsev-weierstrass, tổng $g$ của chuỗi Taylor của $f$ tại $a$ chỉnh hình trên $V$. Theo @thm:hsev-taylor, $g = f$ trên $W$. Vậy $\Omega$ không là miền chỉnh hình, mâu thuẫn.

*Phần 2.* Khi $K = \emptyset$ và khi $\Omega = \mathbb{C}^n$, cả hai vế đều là $\infty$. Trong các trường hợp còn lại, $t = \delta_r(K)$ hữu hạn. Phần 1 với hàm hằng $h = t$ cho ta $\delta_r(\hat K_\Omega) \ge t$. Bất đẳng thức kia đúng vì $K \subseteq \hat K_\Omega$.
:::

::: remark rem:dhol-coordinates (Các tọa độ khác)
Cho $A \colon \mathbb{C}^n \to \mathbb{C}^n$ là một ánh xạ tuyến tính và song ánh. Khi đó $\Omega$ là một miền chỉnh hình khi và chỉ khi $A(\Omega)$ là một miền chỉnh hình, và bao của $A(K)$ trong $A(\Omega)$ là $A(\hat K_\Omega)$. Để thấy điều đó, ta lấy hợp thành của mọi hàm với $A$ hoặc $A^{-1}$. Vậy hệ quả cũng đúng cho các đa đĩa trong những tọa độ khác, chẳng hạn sau một ánh xạ unita.
:::

Hình Hartogs với $a = 0.4$ và $b = 0.6$ không có tính chất nêu trong hệ quả. Với $r = (1, 1)$, đường tròn $K$ trong @fig:dhol-radius có $\delta_r(K) = 0.2$. Bao chứa những điểm có $\lvert w \rvert$ gần 0.6 tùy ý, nên $\delta_r(\hat K_H) = 0$. Theo cách này, chỉ một bao đã chứng minh được rằng $H$ không là miền chỉnh hình.

::: check chk:dhol-radius
1. Cho $\Omega = \Delta^2$ và $r = (1, 2)$. Số $\delta_r(0, 0)$ bằng bao nhiêu, và số $\delta_r(0, \frac12)$ bằng bao nhiêu?
2. Chứng minh của @lem:dhol-radius dùng giả thiết $h$ chỉnh hình ở chỗ nào? Chứng minh đó có đúng với mỗi hàm liên tục $h$ không?
3. Cho $\Omega$ là một miền chỉnh hình và $K \subset \Omega$ là tập compact có $\delta_r(K) = 1$ với $r = (1, \ldots, 1)$. Tập $\hat K_\Omega$ có thể có một điểm mà khoảng cách đến biên bằng $\frac12$ theo chuẩn $\max_j \lvert z_j \rvert$ không?
:::
