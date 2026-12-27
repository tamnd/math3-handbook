---
title: "Miền Reinhardt"
source: content/N15-several-complex-variables/02-hartogs-extension/03-hart-reinhardt.md
source_hash: "64950dfe"
translator: agent
reviewed_by: ""
---

Tập trong @fig:hart-figure chỉ phụ thuộc vào $\lvert z \rvert$ và $\lvert w \rvert$. Với những tập như vậy, ta có thể nói chính xác các hàm thác triển được đến đâu. Công cụ là chuỗi Laurent.

::: definition def:hart-reinhardt (Miền Reinhardt) {lean="none: thư viện không có định nghĩa này"}
Một **miền Reinhardt** là một miền $\Omega \subseteq \mathbb{C}^n$ sao cho nếu $z \in \Omega$ thì $(e^{i\theta_1} z_1, \ldots, e^{i\theta_n} z_n) \in \Omega$ với mọi số thực $\theta_1, \ldots, \theta_n$. Miền này là *đầy đủ* nếu từ $z \in \Omega$ và $\lvert w_j \rvert \le \lvert z_j \rvert$ với mọi $j$ suy ra $w \in \Omega$.
:::

Các đa đĩa và các hình cầu tâm 0 là những miền Reinhardt đầy đủ. Hình Hartogs là một miền Reinhardt không đầy đủ. Với $n = 1$, các miền Reinhardt là các đĩa tâm 0, mặt phẳng, và các hình vành khăn tâm 0. Ở đây, bán kính trong được phép bằng 0 và bán kính ngoài được phép bằng $\infty$.

Ký hiệu $\lvert \Omega \rvert$ là tập mọi điểm $(\lvert z_1 \rvert, \ldots, \lvert z_n \rvert)$ với $z \in \Omega$. Với $\rho$ có mọi $\rho_j > 0$, đặt $T_\rho = \mathbb{T}(0, \rho)$. Hình xuyến này là tập con của $\Omega$ khi và chỉ khi $\rho \in \lvert \Omega \rvert$.

::: lemma lem:hart-tori (Các hình xuyến trong một miền Reinhardt) {lean="none: thư viện không có bổ đề này"}
Cho $\Omega$ là một miền Reinhardt. Tập $\lvert \Omega \rvert^* = \{ \rho \in \lvert \Omega \rvert : \rho_j > 0 \text{ với mọi } j \}$ mở trong $\mathbb{R}^n$, liên thông và khác rỗng. Với mỗi $z \in \Omega$, có $\rho \in \lvert \Omega \rvert^*$ sao cho $\rho_j > \lvert z_j \rvert$ với mọi $j$.
:::

::: proof
Đặt $\rho = (\lvert z_1 \rvert, \ldots, \lvert z_n \rvert)$ với $z \in \Omega$. Khi đó ta cũng có $\rho \in \Omega$, và $\Omega$ chứa mọi điểm gần $\rho$. Vậy $\lvert \Omega \rvert$ chứa mọi $\sigma \in [0, \infty)^n$ gần $\rho$. Điều này chứng tỏ $\lvert \Omega \rvert^*$ là một tập mở. Từ đó ta cũng được khẳng định cuối cùng, với $\sigma = \rho + \varepsilon (1, \ldots, 1)$, trong đó $\varepsilon > 0$ nhỏ.

Cho $\rho, \sigma \in \lvert \Omega \rvert^*$. Tập $\lvert \Omega \rvert$ là ảnh của một miền, nên có một đường đi $\gamma \colon [0, 1] \to \lvert \Omega \rvert$ từ $\rho$ đến $\sigma$. Ảnh của $\gamma$ compact, và $\lvert \Omega \rvert$ mở trong $[0, \infty)^n$. Vậy có $\varepsilon > 0$ sao cho $\gamma(t) + s (1, \ldots, 1) \in \lvert \Omega \rvert$ với mọi $t$ và $0 \le s \le \varepsilon$. Ta đi từ $\rho$ đến $\rho + \varepsilon(1, \ldots, 1)$, rồi đi dọc theo $\gamma + \varepsilon (1, \ldots, 1)$, và sau đó đi đến $\sigma$. Đường đi này luôn ở trong $\lvert \Omega \rvert^*$.
:::

## Chuỗi Laurent

Với $\nu \in \mathbb{Z}^n$, đặt $z^\nu = z_1^{\nu_1} \cdots z_n^{\nu_n}$, trong đó một thừa số có $\nu_j = 0$ thì bằng 1, kể cả khi $z_j = 0$.

::: theorem thm:hart-laurent (Chuỗi Laurent trên một miền Reinhardt) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền Reinhardt và $f \in \mathcal{O}(\Omega)$.

1. Với $\nu \in \mathbb{Z}^n$, số
$$ c_\nu = \frac{1}{(2\pi i)^n} \int_{T_\rho} \frac{f(\zeta)}{\zeta_1^{\nu_1 + 1} \cdots \zeta_n^{\nu_n + 1}} \, d\zeta_1 \cdots d\zeta_n $$ {#eq:hart-laurent}
là như nhau với mọi $\rho \in \lvert \Omega \rvert^*$.
2. Nếu $\Omega$ chứa một điểm có $z_j = 0$, thì $c_\nu = 0$ với mọi $\nu$ có $\nu_j < 0$.
3. Ta có $f(z) = \sum_\nu c_\nu z^\nu$ với mọi $z \in \Omega$, trong đó tổng lấy theo các $\nu$ có $c_\nu \ne 0$. Chuỗi hội tụ chuẩn tắc trên mỗi tập con compact của $\Omega$.
4. Nếu $\sum_\nu b_\nu z^\nu$ hội tụ chuẩn tắc tới $f$ trên $T_\rho$ với một $\rho \in \lvert \Omega \rvert^*$ nào đó, thì $b_\nu = c_\nu$ với mọi $\nu$.
:::

::: proof
*Phần 1.* Cho $\rho \in \lvert \Omega \rvert^*$, và chọn một hình hộp đóng $Q \subset \lvert \Omega \rvert^*$ có $\rho$ ở bên trong. Ta thay đổi một bán kính $\rho_j$ trong phạm vi $Q$ và giữ nguyên các bán kính khác. Tích phân trên hình xuyến là một tích phân lặp theo thứ tự bất kỳ (@thm:fub-fubini), nên ta có thể lấy tích phân theo $\zeta_j$ trước. Với các $\zeta_k$ cố định, $k \ne j$, hàm dưới dấu tích phân là một hàm chỉnh hình của $\zeta_j$ trên một hình vành khăn. Theo @thm:laur-laurent, tích phân của hàm này trên $\lvert \zeta_j \rvert = \rho_j$ không thay đổi. Thay đổi lần lượt từng bán kính, ta thấy $c_\nu$ là hằng số trên $Q$. Một hàm hằng địa phương trên một tập liên thông là hàm hằng, và $\lvert \Omega \rvert^*$ liên thông theo @lem:hart-tori.

*Phần 2.* Cho $a \in \Omega$ với $a_j = 0$, và cho $\nu_j < 0$. Theo chứng minh của @lem:hart-tori, có $\varepsilon > 0$ và các số $\rho_k > 0$ với $k \ne j$ sao cho $\lvert \Omega \rvert$ chứa mọi điểm có các $\rho_k$ này và $0 \le \rho_j \le \varepsilon$. Có một tập con compact của $\Omega$ chứa mọi hình xuyến này. Gọi $M$ là giá trị lớn nhất của $\lvert f \rvert$ trên tập compact đó. Khi đó @eq:hart-laurent cho ta
$$ \lvert c_\nu \rvert \le M \rho_1^{-\nu_1} \cdots \rho_n^{-\nu_n} . $$ {#eq:hart-laurent-estimate}
Ở đây $\rho_j^{-\nu_j} \to 0$ khi $\rho_j \to 0$, và $c_\nu$ không phụ thuộc vào $\rho_j$. Vậy $c_\nu = 0$.

*Phần 3, sự hội tụ.* Cho $a \in \Omega$. Ta tìm một lân cận của $a$ mà trên đó sự hội tụ là chuẩn tắc. Mỗi tập compact được phủ bởi hữu hạn lân cận như vậy. Chọn $\delta > 0$ sao cho $2\delta < \lvert a_j \rvert$ với mọi $j$ có $a_j \ne 0$, và sao cho
$$ A = \{ z : \bigl\lvert \lvert z_j \rvert - \lvert a_j \rvert \bigr\rvert \le 2\delta \text{ với mọi } j \} $$
là một tập con của $\Omega$. Tập $A$ là một tích của các hình vành khăn đóng và các đĩa đóng. Tập này compact, nên $\lvert f \rvert \le M$ trên $A$ với một $M$ nào đó. Cho $\nu$ là một chỉ số có $c_\nu \ne 0$. Theo phần 2, $\nu_j \ge 0$ nếu $a_j = 0$. Đặt $\rho_j = \lvert a_j \rvert + 2\delta$ nếu $\nu_j \ge 0$, và $\rho_j = \lvert a_j \rvert - 2\delta$ nếu $\nu_j < 0$. Khi đó $T_\rho \subseteq A$. Bây giờ giả sử $z$ thỏa mãn $\bigl\lvert \lvert z_j \rvert - \lvert a_j \rvert \bigr\rvert < \delta$ với mọi $j$. Theo @eq:hart-laurent-estimate,
$$ \lvert c_\nu z^\nu \rvert \le M \prod_{j=1}^n \Bigl( \frac{\lvert z_j \rvert}{\rho_j} \Bigr)^{\nu_j} \le M \prod_{j=1}^n q_j^{\lvert \nu_j \rvert} . $$ {#eq:hart-normal}
Ở đây $q_j < 1$ là số lớn hơn trong hai số $\frac{\lvert a_j \rvert + \delta}{\lvert a_j \rvert + 2\delta}$ và, khi $a_j \ne 0$, $\frac{\lvert a_j \rvert - 2\delta}{\lvert a_j \rvert - \delta}$. Tổng của $\prod q_j^{\lvert \nu_j \rvert}$ trên $\mathbb{Z}^n$ là một tích của các chuỗi hội tụ.

*Phần 4.* Thay $f$ trong @eq:hart-laurent bằng chuỗi $\sum b_\nu \zeta^\nu$ và lấy tích phân từng số hạng. Tích phân của $\zeta_j^{k - 1}$ trên một đường tròn tâm 0 là $2\pi i$ với $k = 0$, và là 0 với các số nguyên $k$ khác. Vậy $c_\nu = b_\nu$.

*Phần 3, tổng là $f$.* Gọi $s$ là tổng của chuỗi. Mỗi số hạng có $c_\nu \ne 0$ chỉnh hình trên $\Omega$ theo phần 2, nên $s \in \mathcal{O}(\Omega)$ theo @thm:hsev-weierstrass. Theo phần 4, mọi hệ số @eq:hart-laurent của $g = f - s$ đều bằng 0. Ta khẳng định rằng $g = 0$ trên một tích $A' = A_1 \times \cdots \times A_n \subseteq \Omega$ của các hình vành khăn mở tâm 0. Khi đó $g = 0$ trên $\Omega$, theo @thm:hsev-identity.

Ta chứng minh khẳng định này bằng quy nạp theo $n$. Với $n = 1$, đó là @thm:laur-laurent. Với $n \ge 2$, cố định $z' \in A_1 \times \cdots \times A_{n-1}$ và khai triển theo $w = z_n$:
$$ g(z', w) = \sum_{k \in \mathbb{Z}} g_k(z') w^k , \qquad g_k(z') = \frac{1}{2\pi i} \int_{\lvert \zeta \rvert = \rho_n} \frac{g(z', \zeta)}{\zeta^{k + 1}} \, d\zeta . $$
Như trong chứng minh của @thm:hart-figure, mỗi $g_k$ chỉnh hình. Các hệ số Laurent của $g_k$ là các hệ số @eq:hart-laurent của $g$ có $\nu_n = k$, nên các hệ số này bằng 0. Theo giả thiết quy nạp, $g_k = 0$ với mọi $k$, và $g = 0$ trên $A'$.
:::

Chỉ riêng phần 2 đã cho phép thác triển các hàm. Nếu $\Omega$ cắt mỗi mặt phẳng $z_j = 0$, thì chuỗi Laurent là một chuỗi lũy thừa. Một chuỗi lũy thừa hội tụ tại một điểm có mọi tọa độ khác 0 thì hội tụ trên một đa đĩa, theo @lem:hart-abel dưới đây.

## Nơi một chuỗi lũy thừa hội tụ

Với nhiều biến, thứ tự của các số hạng không cố định, nên *sự hội tụ* của $\sum_\nu c_\nu z^\nu$ tại $z$ có nghĩa là $\sum_\nu \lvert c_\nu z^\nu \rvert < \infty$. *Miền hội tụ* của một chuỗi lũy thừa là phần trong của tập mọi điểm mà tại đó chuỗi hội tụ. Miền hội tụ có thể rỗng.

::: lemma lem:hart-abel (Bổ đề Abel) {lean="none: thư viện chỉ có trường hợp một biến"}
Cho $\rho_j > 0$ và $\lvert c_\nu \rvert \rho^\nu \le M$ với mọi $\nu$. Khi đó $\sum_\nu c_\nu z^\nu$ hội tụ chuẩn tắc trên mỗi tập con compact của $P(0, \rho)$.
:::

::: proof
Mỗi tập con compact là tập con của $\overline{P}(0, q\rho)$ với một $q < 1$ nào đó. Trên đa đĩa này, $\lvert c_\nu z^\nu \rvert \le M q^{\lvert \nu \rvert}$, và $\sum_\nu q^{\lvert \nu \rvert} = (1 - q)^{-n}$ theo @eq:hsev-geometric.
:::

Một miền Reinhardt còn có một hình ảnh thứ hai. Đặt
$$ \log \lvert \Omega \rvert = \{ (\log \rho_1, \ldots, \log \rho_n) : \rho \in \lvert \Omega \rvert^* \} \subseteq \mathbb{R}^n . $$ {#eq:hart-log}

::: definition def:hart-log-convex (Tính lồi lôgarit) {lean="none: thư viện không có định nghĩa này"}
Một miền Reinhardt $\Omega$ là một **miền Reinhardt lồi lôgarit** nếu tập $\log \lvert \Omega \rvert$ lồi.
:::

Các điểm có $z_j = 0$ không xuất hiện trong hình ảnh này, vì $\log 0 = -\infty$. Với một miền đầy đủ, ta không mất gì cả: theo @lem:hart-tori, miền này là hợp của các đa đĩa $P(0, \rho)$ với $\rho \in \lvert \Omega \rvert^*$.

::: proposition prop:hart-log-convex (Các miền hội tụ) {lean="none: thư viện không có mệnh đề này"}
Cho $G$ là miền hội tụ của một chuỗi lũy thừa $\sum_\nu c_\nu z^\nu$, và giả sử $G$ khác rỗng. Khi đó $G$ là một miền Reinhardt đầy đủ và lồi lôgarit. Chuỗi hội tụ chuẩn tắc trên mỗi tập con compact của $G$, nên tổng của chuỗi chỉnh hình trên $G$.
:::

::: proof
Cho $a \in G$. Vì $G$ mở, $G$ chứa một điểm $b$ có $\lvert b_j \rvert > \lvert a_j \rvert$ với mọi $j$. Các số hạng của một chuỗi hội tụ thì bị chặn, nên theo @lem:hart-abel, chuỗi hội tụ trên $P(0, \rho)$ với $\rho_j = \lvert b_j \rvert$. Đa đĩa này mở, nên là tập con của $G$. Đa đĩa này chứa $a$. Vậy $G$ là một hợp của các đa đĩa tâm 0. Do đó $G$ liên thông, là một miền Reinhardt, và đầy đủ. Mỗi tập con compact của $G$ được phủ bởi hữu hạn đa đĩa $P(0, q \rho)$ với $q < 1$ và $P(0, \rho)$ thuộc loại này, và sự hội tụ là chuẩn tắc trên mỗi đa đĩa đó.

Cho $\rho, \sigma \in \lvert G \rvert^*$ và $0 < t < 1$. Theo @lem:hart-tori, có các điểm lớn hơn $\tilde\rho, \tilde\sigma \in \lvert G \rvert^*$, theo nghĩa $\tilde\rho_j > \rho_j$ và $\tilde\sigma_j > \sigma_j$ với mọi $j$. Gọi $M$ là một cận chung của mọi $\lvert c_\nu \rvert \tilde\rho^\nu$ và $\lvert c_\nu \rvert \tilde\sigma^\nu$. Đặt $\tau_j = \tilde\rho_j^{1-t} \tilde\sigma_j^t$. Khi đó
$$ \lvert c_\nu \rvert \tau^\nu = \bigl( \lvert c_\nu \rvert \tilde\rho^\nu \bigr)^{1-t} \bigl( \lvert c_\nu \rvert \tilde\sigma^\nu \bigr)^t \le M . $$ {#eq:hart-hoelder}
Theo @lem:hart-abel, $P(0, \tau) \subseteq G$. Điểm có các tọa độ $\rho_j^{1-t} \sigma_j^t < \tau_j$ thuộc $P(0, \tau)$. Các lôgarit của những tọa độ này là $(1 - t) \log \rho_j + t \log \sigma_j$, nên $\log \lvert G \rvert$ lồi.
:::

## Bao

::: theorem thm:hart-reinhardt (Thác triển từ một miền Reinhardt) {lean="none: thư viện không có định lý này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là một miền Reinhardt mà với mỗi $j$ đều chứa một điểm có $z_j = 0$. Gọi $\hat L \subseteq \mathbb{R}^n$ là tập mọi điểm $s - h$, trong đó $s$ thuộc bao lồi của $\log \lvert \Omega \rvert$ và $h \in [0, \infty)^n$, và đặt
$$ \hat\Omega = \{ z \in \mathbb{C}^n : \text{có } s \in \hat L \text{ sao cho } \lvert z_j \rvert < e^{s_j} \text{ với mọi } j \} . $$ {#eq:hart-hull}

1. Tập $\hat\Omega$ là một miền Reinhardt đầy đủ, lồi lôgarit và chứa $\Omega$, và là tập con của mọi miền khác cùng loại có chứa $\Omega$.
2. Mỗi $f \in \mathcal{O}(\Omega)$ có đúng một thác triển $F \in \mathcal{O}(\hat\Omega)$. Thác triển này là tổng của chuỗi Laurent của $f$, và chuỗi này chỉ có các số hạng với $\nu_j \ge 0$ với mọi $j$.
:::

::: proof
*Phần 1.* Bao lồi của tập mở $\log \lvert \Omega \rvert$ là mở, nên $\hat L$ mở. Tập $\hat L$ cũng lồi, và chứa mỗi điểm nằm dưới một điểm của $\hat L$ theo mọi tọa độ. Tập $\hat\Omega$ là một hợp của các đa đĩa tâm 0, nên là một miền Reinhardt đầy đủ. Mỗi điểm $s \in \hat L$ có một điểm lớn hơn $s + \varepsilon (1, \ldots, 1)$ trong $\hat L$. Vậy $\log \lvert \hat\Omega \rvert = \hat L$, và $\hat\Omega$ lồi lôgarit. Theo @lem:hart-tori, với mỗi $z \in \Omega$ có một $\rho \in \lvert \Omega \rvert^*$ sao cho $\rho_j > \lvert z_j \rvert$ với mọi $j$, nên $z \in \hat\Omega$.

Giả sử $G \supseteq \Omega$ là một miền Reinhardt đầy đủ và lồi lôgarit. Khi đó $\log \lvert G \rvert$ lồi và chứa $\log \lvert \Omega \rvert$. Vì $G$ đầy đủ, nếu $\log \lvert G \rvert$ chứa một điểm thì tập này cũng chứa mọi điểm nằm dưới điểm đó. Vậy $\hat L \subseteq \log \lvert G \rvert$. Nếu $\lvert z_j \rvert < e^{s_j}$ với mọi $j$, trong đó $s \in \hat L$, thì $z \in G$, cũng vì $G$ đầy đủ.

*Phần 2.* Theo phần 2 của @thm:hart-laurent, chuỗi Laurent của $f$ là một chuỗi lũy thừa, và theo phần 3 chuỗi này hội tụ trên $\Omega$. Vậy miền hội tụ $G$ của chuỗi chứa $\Omega$. Theo @prop:hart-log-convex và phần 1, $G$ chứa $\hat\Omega$, và tổng $F$ chỉnh hình trên đó. Theo phần 3 của @thm:hart-laurent, $F = f$ trên $\Omega$. Thác triển là duy nhất, theo @thm:hsev-identity.
:::

Với hình Hartogs, $\log \lvert H \rvert$ là một tập hình chữ L trong góc phần tư $s, t < 0$, và $\hat H = \Delta^2$. Mục 3.7 chỉ ra rằng ta không thể đi xa hơn $\hat\Omega$.

::: example ex:hart-bidiscs (Hai song đĩa)
Cho $\Omega = \{ \lvert z \rvert < 1, \lvert w \rvert < 2 \} \cup \{ \lvert z \rvert < 2, \lvert w \rvert < 1 \}$. Với $s = \log \lvert z \rvert$ và $t = \log \lvert w \rvert$, tập $\log \lvert \Omega \rvert$ là hợp của hai góc phần tư có đỉnh $(0, \log 2)$ và $(\log 2, 0)$. Đường thẳng đi qua hai đỉnh này là $s + t = \log 2$. Vậy bao lồi được cho bởi $s < \log 2$, $t < \log 2$ và $s + t < \log 2$, và
$$ \hat\Omega = \{ \lvert z \rvert < 2 , \ \lvert w \rvert < 2 , \ \lvert zw \rvert < 2 \} . $$
@fig:hart-log cho thấy cả hai hình ảnh. Thể tích của $\Omega$ là $4\pi^2 + 4\pi^2 - \pi^2 = 7\pi^2 \approx 69.09$. Với $\hat\Omega$, cận trên của $\lvert w \rvert$ là 2 nếu $\lvert z \rvert \le 1$, và sau đó là $\frac{2}{\lvert z \rvert}$. Theo @eq:hsev-volume,
$$ \lambda(\hat\Omega) = 4\pi^2 \Bigl( \int_0^1 \rho \cdot \frac{2^2}{2} \, d\rho + \int_1^2 \rho \cdot \frac{4}{2 \rho^2} \, d\rho \Bigr) = 4\pi^2 (1 + 2 \log 2) \approx 94.21 . $$
Vậy mỗi hàm chỉnh hình trên $\Omega$ thác triển được lên một tập có thể tích lớn hơn thể tích ban đầu 36 phần trăm.
:::

::: figure fig:hart-log {fig=n15-hart-log width=0.95 panels=2}
Hai song đĩa của @ex:hart-bidiscs và bao. Bên trái: trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$, phần mới nằm dưới đường cong $\lvert zw \rvert = 2$. Bên phải: trong mặt phẳng lôgarit, đường cong này là một đường thẳng, và bao là một tập lồi.
:::

::: check chk:hart-reinhardt
1. Tập $\{ (z, w) : \lvert z - 1 \rvert < 2 , \lvert w \rvert < 1 \}$ có phải là một miền Reinhardt không?
2. Cho hàm $\frac1z + zw$ trên $\{ 0 < \lvert z \rvert < 1 , \lvert w \rvert < 1 \}$. Các hệ số Laurent của hàm này là gì? Giả thiết nào của @thm:hart-reinhardt không đúng?
3. Cho $c_\nu = 1$ với mọi $\nu = (k, k)$ và $c_\nu = 0$ với các $\nu \in \mathbb{Z}^2$ khác có $\nu \ge 0$. Miền hội tụ là gì, và $\log \lvert G \rvert$ là gì?
:::
