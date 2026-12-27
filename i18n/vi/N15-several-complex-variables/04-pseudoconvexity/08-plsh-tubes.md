---
title: "Các miền ống và miền Hartogs"
source: content/N15-several-complex-variables/04-pseudoconvexity/08-plsh-tubes.md
source_hash: "1af25388"
translator: agent
reviewed_by: ""
---

Với hai họ tập hợp trong $\mathbb{C}^n$, tính giả lồi trở thành một điều kiện trong $\mathbb{R}^n$ hoặc trong một không gian có số chiều giảm đi một.

::: definition def:plsh-tube (Miền ống) {lean="none: thư viện không có định nghĩa này"}
Cho $\omega \subseteq \mathbb{R}^n$ là tập mở. **Miền ống** trên $\omega$ là
$$ T_\omega = \{ z \in \mathbb{C}^n : \operatorname{Re} z \in \omega \} , \qquad \operatorname{Re} z = (\operatorname{Re} z_1, \ldots, \operatorname{Re} z_n) . $$ {#eq:plsh-tube}
:::

::: theorem thm:plsh-tube (Các miền ống giả lồi) {lean="none: thư viện không có định lý này"}
Cho $\omega \subseteq \mathbb{R}^n$ là tập mở, liên thông và khác rỗng. Các phát biểu sau tương đương.

1. Tập $\omega$ lồi.
2. Tập $T_\omega$ là một miền chỉnh hình.
3. Tập $T_\omega$ giả lồi.
:::

::: proof
Nếu $\omega$ lồi thì $T_\omega$ lồi, và (2) suy ra từ phần 1 của @prop:dhol-operations. Theo @thm:plsh-holomorphy, từ (2) suy ra (3).

**Từ (3) suy ra (1).** Giả sử $\omega \ne \mathbb{R}^n$. Phần bù của $T_\omega$ là tập mọi $z$ có $\operatorname{Re} z \notin \omega$. Vậy $d_{T_\omega}(z)$ là khoảng cách $d_\omega(\operatorname{Re} z)$ từ $\operatorname{Re} z$ đến $\mathbb{R}^n \setminus \omega$. Đặt $u = -\log d_\omega$ trên $\omega$.

*Hàm $u$ lồi trên mỗi đoạn thẳng trong $\omega$.* Cho $x, y \in \omega$ là hai đầu mút của một đoạn thẳng trong $\omega$. Theo @thm:plsh-pseudoconvex, hàm $v(\sigma + i\tau) = u(x + \sigma (y - x))$ điều hòa dưới ở gần dải $0 \le \sigma \le 1$, và hàm này liên tục. Cho $\ell$ là hàm affine của $\sigma$ có $\ell = v$ tại $\sigma = 0$ và $\sigma = 1$. Nếu $v > \ell$ ở một điểm nào đó thì $v - \ell$ có giá trị lớn nhất dương trên dải, tại một điểm có $0 < \sigma < 1$. Theo nguyên lý cực đại, $v - \ell$ là hằng số với $0 < \sigma < 1$. Kết luận này sai, vì $v - \ell$ dần tới 0 ở hai đầu. Vậy $v \le \ell$. Ta có thể làm như vậy với mỗi phần của đoạn thẳng.

*Mỗi đoạn thẳng có hai đầu mút thuộc $\omega$ là tập con của $\omega$.* Gọi $S$ là tập mọi $(x, y) \in \omega \times \omega$ có đoạn thẳng nối $x$ với $y$ là tập con của $\omega$. Tập $S$ chứa các cặp $(x, x)$. Tập này mở, vì một đoạn thẳng là compact. Cho $(x_k, y_k) \in S$ dần tới $(x, y) \in \omega \times \omega$. Theo phần đầu, $u \le \max(u(x_k), u(y_k))$ trên đoạn thẳng từ $x_k$ đến $y_k$, và các số này không vượt quá một số $M$ nào đó. Vậy mọi điểm của các đoạn thẳng này cách $\mathbb{R}^n \setminus \omega$ ít nhất là $e^{-M}$. Tính chất này được giữ khi qua giới hạn, và do đó $(x, y) \in S$. Vậy $S$ vừa mở vừa đóng trong tập liên thông $\omega \times \omega$, và $S = \omega \times \omega$.
:::

Bước thứ hai là cần thiết: một hàm có thể lồi trên mỗi đoạn thẳng trong $\omega$ mặc dù $\omega$ không lồi.

::: example ex:plsh-annulus-tube (Miền ống trên một hình vành khăn)
Cho $\omega = \{ x \in \mathbb{R}^2 : 1 < \lvert x \rvert < 2 \}$. Miền ống $T_\omega$ không giả lồi. Ta có thể thấy như vậy nhờ các đĩa
$$ \varphi_t(\zeta) = \Bigl( \frac32 - t^2 - t^2 \zeta^2 , \ \frac32 t \zeta \Bigr) , \qquad 0 \le t \le 1 . $$ {#eq:plsh-tube-discs}
Với $\zeta = e^{i\theta}$ và $c = t \cos\theta$, phần thực là $x = (\frac32 - 2c^2, \frac32 c)$, với $\lvert x \rvert^2 = \frac94 - \frac{15}{4} c^2 + 4 c^4$ và $0 \le c^2 \le 1$. Số này nằm giữa $\frac{351}{256} \approx 1.371$ (tại $c^2 = \frac{15}{32}$) và $\frac52$ (tại $c^2 = 1$). Vậy mọi đường tròn biên là tập con của $T_\omega$, trên phần ống ứng với một cung parabol. Đĩa $\varphi_0$ là điểm $(\frac32, 0) \in T_\omega$. Nhưng tâm $\varphi_1(0) = (\frac12, 0)$ không thuộc $T_\omega$, như ta thấy trong @fig:plsh-tube.
:::

::: figure fig:plsh-tube {fig=n15-plsh-tube width=0.65}
Hình vành khăn $\omega$ trong mặt phẳng của các phần thực. Đường cong là ảnh của đường tròn biên của $\varphi_1$, một cung parabol. Miền được tô là ảnh của đĩa $\varphi_1$. Tâm của các đĩa di chuyển từ $(\frac32, 0)$ đến $(\frac12, 0)$ và ra khỏi $\omega$.
:::

## Các miền Hartogs

::: definition def:plsh-hartogs-domain (Miền Hartogs của một hàm) {lean="none: thư viện không có định nghĩa này"}
Cho $G \subseteq \mathbb{C}^n$ là tập mở và $v \colon G \to [-\infty, \infty)$ là hàm nửa liên tục trên. **Miền Hartogs của hàm** $v$ là
$$ G_v = \{ (z, w) \in G \times \mathbb{C} : \lvert w \rvert < e^{-v(z)} \} , \qquad e^{\infty} = \infty . $$ {#eq:plsh-hartogs-domain}
:::

Tập $G_v$ mở, vì $v$ nửa liên tục trên. Trên mỗi $z \in G$, tập này có một đĩa tâm 0, hoặc cả một mặt phẳng ở nơi $v = -\infty$.

::: proposition prop:plsh-hartogs-domain (Các miền Hartogs giả lồi) {lean="none: thư viện không có mệnh đề này"}
Tập $G_v$ giả lồi khi và chỉ khi $G$ giả lồi và $v \in \operatorname{PSH}(G)$.
:::

::: proof
**Từ $G$ và $v$ đến $G_v$.** Nếu $p$ là một hàm vét cạn của $G$ như trong @def:plsh-pseudoconvex thì $p(z) + \lvert w \rvert^2$ là một hàm như vậy của $G \times \mathbb{C}$. Hàm $v(z) + \log \lvert w \rvert$ đa điều hòa dưới trên $G \times \mathbb{C}$, và $G_v$ là tập mọi điểm mà tại đó hàm này âm. Dùng phần 5 của @prop:plsh-operations.

**Từ $G_v$ đến $G$ và $v$.** Tập $G$ là nghịch ảnh của $G_v$ qua ánh xạ chỉnh hình $z \mapsto (z, 0)$ trên $\mathbb{C}^n$. Theo phần 4 của @prop:plsh-operations, tập này giả lồi. Cho $a \in G$ và $b \in \mathbb{C}^n$ có $a + \zeta b \in G$ với $\lvert \zeta \rvert \le 1$. Theo @eq:plsh-regular, có các hàm liên tục $h_k$ trên đường tròn giảm dần về $v(a + e^{i\theta} b)$. Theo @cor:sw-trigonometric, có một đa thức lượng giác thực $g_k$ với $h_k < g_k < h_k + \frac1k$. Viết $g_k(\theta) = \operatorname{Re} f(e^{i\theta})$ với một đa thức $f$ có $f(0) \in \mathbb{R}$, như trong chứng minh của @thm:plsh-pseudoconvex. Các đĩa
$$ \varphi_t(\zeta) = (a + \zeta b , \ t \, e^{-f(\zeta)}) , \qquad 0 \le t \le 1 , $$
có biên trong $G_v$, vì $e^{-g_k(\theta)} < e^{-v(a + e^{i\theta} b)}$, và $\varphi_0(\overline\Delta) \subset G_v$. Theo nguyên lý liên tục, $\varphi_1(0) \in G_v$. Điều kiện này có nghĩa là $v(a) < f(0)$, và $f(0)$ là trung bình của $g_k$. Khi $k \to \infty$, các trung bình của $g_k$ dần tới trung bình của $v$ theo định lý hội tụ đơn điệu. Đây là @eq:plsh-psh-mean.
:::

Chẳng hạn, hình cầu $B_2$ là $G_v$ với $G = \Delta$ và $v(z) = -\frac12 \log(1 - \lvert z \rvert^2)$. Sau khi đổi chỗ hai tọa độ, tam giác Hartogs có $G = \Delta \setminus \{0\}$ và $v(w) = -\log \lvert w \rvert$, một hàm điều hòa.

::: check chk:plsh-tubes
1. Với những khoảng $\omega \subset \mathbb{R}$ nào thì $T_\omega$ giả lồi? So sánh với kết quả đối với các tập mở trong $\mathbb{C}$.
2. Trong @thm:plsh-tube, hãy bỏ giả thiết $\omega$ liên thông. Khi đó một miền ống giả lồi có luôn lồi không?
3. Cho $\alpha \in \mathbb{R}$. Tập $\{ (z, w) : 0 < \lvert z \rvert < 1, \ \lvert w \rvert < \lvert z \rvert^{\alpha} \}$ có giả lồi không? Với những $\alpha$ nào ta có thể thêm điểm 0 vào $G$ và chọn một giá trị $v(0)$, sao cho $v$ vẫn đa điều hòa dưới?
:::
