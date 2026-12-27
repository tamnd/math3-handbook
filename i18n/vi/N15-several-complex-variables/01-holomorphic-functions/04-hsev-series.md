---
title: "Chuỗi lũy thừa và các ước lượng"
source: content/N15-several-complex-variables/01-holomorphic-functions/04-hsev-series.md
source_hash: "e7ce0b99"
translator: agent
reviewed_by: ""
---

@thm:hsev-equivalent tìm được một chuỗi lũy thừa ở gần mỗi điểm. Bây giờ ta hỏi chuỗi này hội tụ đến đâu và các hệ số của nó lớn bao nhiêu.

::: theorem thm:hsev-taylor (Chuỗi Taylor trên một đa đĩa) {lean="none: thư viện không có định lý này cho nhiều biến phức"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $f \in \mathcal{O}(\Omega)$, và $P(a, r) \subseteq \Omega$. Khi đó
$$ f(z) = \sum_\nu c_\nu (z - a)^\nu \quad \text{với mọi } z \in P(a, r) , \qquad c_\nu = \frac{\partial^\nu f(a)}{\nu!} , $$ {#eq:hsev-taylor}
trong đó $\partial^\nu = \partial_1^{\nu_1} \cdots \partial_n^{\nu_n}$. Chuỗi hội tụ chuẩn tắc trên mỗi tập compact $K \subset P(a, r)$: tổng của các số $\sup_K \lvert c_\nu (z - a)^\nu \rvert$ hữu hạn. Với mọi bộ bán kính $s < r$, hệ số $c_\nu$ là tích phân @eq:hsev-coefficient trên hình xuyến $\mathbb{T}(a, s)$.

Chuỗi này là duy nhất: nếu $\sum_\nu b_\nu (z - a)^\nu$ hội tụ tuyệt đối tới $f(z)$ tại mỗi điểm $z$ của một đa đĩa $P(a, t) \subseteq \Omega$ nào đó, thì $b_\nu = c_\nu$ với mọi $\nu$.
:::

::: proof
Cho $s < r$. Khi đó $\overline{P}(a, s) \subset \Omega$. Bước từ 2 đến 3 trong chứng minh của @thm:hsev-equivalent cho ta $f(z) = \sum_\nu c_\nu (z - a)^\nu$ trên $P(a, s)$, với các hệ số @eq:hsev-coefficient trên $\mathbb{T}(a, s)$.

Bây giờ giả sử $\sum_\nu b_\nu (z - a)^\nu$ hội tụ tuyệt đối tới $f(z)$ trên một đa đĩa $P(a, t) \subseteq \Omega$ nào đó. Áp dụng @lem:hsev-termwise nhiều lần liên tiếp. Ta được chuỗi của $\partial^\nu f$ trên $P(a, t)$ bằng cách lấy đạo hàm từng số hạng của chuỗi này. Tại $z = a$, chỉ còn lại số hạng từ $b_\nu (z - a)^\nu$, và $\partial^\nu (z - a)^\nu = \nu!$. Vậy $b_\nu = \partial^\nu f(a) / \nu!$, và chuỗi là duy nhất. Với $t = s$ và $b_\nu = c_\nu$, đây là công thức của $c_\nu$ trong @eq:hsev-taylor. Công thức này không chứa $s$, nên mọi bộ bán kính $s < r$ cho cùng các hệ số. Mỗi $z \in P(a, r)$ thuộc một $P(a, s)$ nào đó, và @eq:hsev-taylor đúng trên toàn bộ $P(a, r)$.

Cho $K \subset P(a, r)$ là một tập compact. Giá trị lớn nhất của $\lvert z_j - a_j \rvert$ trên $K$ nhỏ hơn $r_j$, nên $K \subset \overline{P}(a, s)$ với một bộ bán kính $s < r$ nào đó. Chuỗi hội tụ tuyệt đối tại $a + s$, và $\sup_K \lvert c_\nu (z - a)^\nu \rvert \le \lvert c_\nu \rvert s^\nu$.
:::

Tập các điểm mà tại đó chuỗi hội tụ không nhất thiết là một đa đĩa.

::: example ex:hsev-series (Một chuỗi và mọi điểm hội tụ của nó)
Với $f(z, w) = \frac{1}{3 - z - w}$ và $\lvert z \rvert + \lvert w \rvert < 3$, chuỗi hình học và công thức nhị thức cho ta
$$ f(z, w) = \sum_{m=0}^\infty \frac{(z + w)^m}{3^{m+1}} = \sum_{j, k \ge 0} \binom{j+k}{j} \frac{z^j w^k}{3^{j+k+1}} . $$ {#eq:hsev-binomial}
Tổng các giá trị tuyệt đối của những số hạng có $j + k = m$ là $(\lvert z \rvert + \lvert w \rvert)^m / 3^{m+1}$. Vậy chuỗi hội tụ tuyệt đối khi và chỉ khi $\lvert z \rvert + \lvert w \rvert < 3$. Trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$, tập này là một hình tam giác, không phải là một hình chữ nhật. Đó là hợp của mọi song đĩa $P(0, (r, 3 - r))$ với $0 < r < 3$. Chương 2 nghiên cứu các miền như vậy.

Hệ số của $zw$ là $c_{(1,1)} = \frac{2}{27}$. Chương trình của Mục 1.3 tìm hệ số này từ các giá trị của $f$ trên hình xuyến đơn vị: chia cho $\zeta^{\nu + 1}$ chứ không chia cho $\zeta - z$. Với $N = 32$, sai số nhỏ hơn $10^{-13}$.
:::

## Các ước lượng Cauchy

::: proposition prop:hsev-estimates (Các ước lượng Cauchy) {lean="none: thư viện không có mệnh đề này cho nhiều biến phức"}
Cho $f$ chỉnh hình trên $P(a, r) \subset \mathbb{C}^n$ với $\lvert f \rvert \le M$. Khi đó với mỗi $\nu$
$$ \lvert \partial^\nu f(a) \rvert \le \nu! \, \frac{M}{r^\nu} . $$ {#eq:hsev-estimate}
Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $f \in \mathcal{O}(\Omega)$, $K \subset \Omega$ là một tập compact và $\delta > 0$. Ký hiệu $K_\delta$ là tập mọi $z$ có $\lvert z - w \rvert_\infty \le \delta$ với một $w \in K$ nào đó, và giả sử tập này nằm trọn trong $\Omega$. Khi đó
$$ \sup_K \lvert \partial^\nu f \rvert \le \nu! \, \delta^{-\lvert \nu \rvert} \sup_{K_\delta} \lvert f \rvert . $$ {#eq:hsev-compact-estimate}
:::

::: proof
Cho $s < r$. Trong @eq:hsev-coefficient trên $\mathbb{T}(a, s)$, hàm dưới dấu tích phân có độ lớn không vượt quá $M / s^{\nu + 1}$, và hình xuyến đóng góp thừa số $(2\pi)^n s_1 \cdots s_n$. Vậy $\lvert c_\nu \rvert \le M / s^\nu$. Cho $s \to r$ và dùng $c_\nu = \partial^\nu f(a) / \nu!$.

Với phần thứ hai, cho $w \in K$. Đa đĩa tâm $w$ có mọi bán kính bằng $\delta$ là tập con của $K_\delta$. Áp dụng @eq:hsev-estimate cho đa đĩa này.
:::

::: corollary cor:hsev-liouville (Định lý Liouville) {lean="none: thư viện có định lý này dưới dạng một định lý về các hàm khả vi và bị chặn"}
Mỗi hàm chỉnh hình bị chặn trên $\mathbb{C}^n$ là hàm hằng.
:::

::: proof
Cho $\lvert f \rvert \le M$. Với $\nu \ne 0$ và mọi bán kính đều bằng $R$, @eq:hsev-estimate cho ta $\lvert c_\nu \rvert \le M / R^{\lvert \nu \rvert}$ với mỗi $R$. Vậy $c_\nu = 0$, và chuỗi trên $\mathbb{C}^n$ chỉ có số hạng $c_0$.
:::

## Giá trị trung bình

Giá trị tại tâm là trung bình trên hình cầu hoặc trên đa đĩa.

::: proposition prop:hsev-mean (Giá trị trung bình) {lean="none: thư viện không có mệnh đề này cho nhiều biến phức"}
Cho $E \subset \mathbb{C}^n$ là đa đĩa $P(a, r)$ hoặc hình cầu $B(a, r)$, và cho $f \in \mathcal{O}(E)$.

1. Nếu $f$ khả tích trên $E$, thì
$$ f(a) = \frac{1}{\lambda(E)} \int_E f \, d\lambda . $$ {#eq:hsev-mean}
2. Nếu $f \in L^2(E)$, thì
$$ \lvert f(a) \rvert^2 \, \lambda(E) \le \int_E \lvert f \rvert^2 \, d\lambda . $$ {#eq:hsev-l2-mean}
3. Cho $\Omega \subseteq \mathbb{C}^n$ là một tập mở, $f \in \mathcal{O}(\Omega) \cap L^2(\Omega)$ và $\delta > 0$. Với mỗi $z \in \Omega$ sao cho đa đĩa tâm $z$ có mọi bán kính bằng $\delta$ là tập con của $\Omega$,
$$ \lvert f(z) \rvert^2 \le \frac{1}{(\pi \delta^2)^n} \int_\Omega \lvert f \rvert^2 \, d\lambda . $$ {#eq:hsev-l2-bound}
:::

::: proof
Ý tưởng là trước hết lấy trung bình trên các đường tròn tâm $a$, mỗi đường tròn nằm trong một đường thẳng phức đi qua $a$. Ta có thể lấy $a = 0$, vì một phép tịnh tiến không làm thay đổi $\lambda$.

*Phần 1.* Với $\theta \in [0, 2\pi]$, ánh xạ $\zeta \mapsto e^{i\theta} \zeta$ biến $E$ lên $E$. Ánh xạ này giữ nguyên độ dài trong $\mathbb{R}^{2n}$, nên bảo toàn $\lambda$ theo @prop:cvar-rotation. Vậy $\int_E f(e^{i\theta} \zeta) \, d\lambda(\zeta)$ là cùng một số $I = \int_E f \, d\lambda$ với mỗi $\theta$, và điều tương tự đúng cho $\lvert f \rvert$. Theo @thm:fub-tonelli, hàm $f(e^{i\theta} \zeta)$ khả tích trên $[0, 2\pi] \times E$. Theo @thm:fub-fubini,
$$ I = \frac{1}{2\pi} \int_0^{2\pi} \int_E f(e^{i\theta} \zeta) \, d\lambda(\zeta) \, d\theta = \int_E \biggl( \frac{1}{2\pi} \int_0^{2\pi} f(e^{i\theta} \zeta) \, d\theta \biggr) d\lambda(\zeta) . $$
Cố định $\zeta \in E$. Hàm $\tau \mapsto f(\tau \zeta)$ chỉnh hình trên một tập mở chứa đĩa đóng $\lvert \tau \rvert \le 1$. Theo @prop:cif-mean-value, trung bình bên trong là $f(0)$. Vậy $I = \lambda(E) f(0)$.

*Phần 2.* Tập $E$ có độ đo hữu hạn, nên mỗi $f \in L^2(E)$ khả tích. Theo phần 1 và bất đẳng thức Hölder với các số mũ 2 và 2, @thm:lsp-holder,
$$ \lambda(E) \lvert f(a) \rvert \le \int_E \lvert f \rvert \cdot 1 \, d\lambda \le \lambda(E)^{1/2} \Bigl( \int_E \lvert f \rvert^2 \, d\lambda \Bigr)^{1/2} . $$
Bình phương hai vế và chia cho $\lambda(E)$. *Phần 3* là phần 2 áp dụng cho đa đĩa tâm $z$, có thể tích $(\pi\delta^2)^n$.
:::

Ở đây $f$ không cần có thác triển lên bao đóng của $E$. Với $f = 1 + zw$ trên $\Delta^2$, hai vế của @eq:hsev-l2-mean là $\pi^2$ và $\pi^2 + \frac{\pi^2}{4}$: các số hạng khác của chuỗi làm tăng tích phân, nhưng không làm thay đổi giá trị tại tâm.

::: check chk:hsev-series
1. Hệ số của $z^2 w$ trong chuỗi của $\frac{1}{3 - z - w}$ là gì? So sánh hệ số này với ước lượng Cauchy trên đa đĩa $P(0, (1, 1))$, nơi $\lvert f \rvert \le 1$.
2. Cho $\Omega = B_2$ và $a = 0$. Với những bán kính $(r_1, r_2)$ nào thì @thm:hsev-taylor bảo đảm rằng chuỗi hội tụ trên $P(0, r)$?
3. Chứng minh phần 1 của @prop:hsev-mean dùng hai tính chất nào của $E$ khi $a = 0$? Nêu một tập mở khác có các tính chất đó.
:::
