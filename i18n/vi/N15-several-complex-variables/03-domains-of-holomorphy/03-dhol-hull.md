---
title: "Bao của một tập compact"
source: content/N15-several-complex-variables/03-domains-of-holomorphy/03-dhol-hull.md
source_hash: "8e75a2e9"
translator: agent
reviewed_by: ""
---

Trong một hình Hartogs, các giá trị trên một đường tròn kiểm soát các giá trị trên cả một đĩa. Bây giờ ta tìm mọi điểm được kiểm soát bởi một tập compact cho trước.

::: definition def:dhol-hull (Bao và tính lồi chỉnh hình) {lean="none: thư viện không có định nghĩa này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở và $K \subseteq \Omega$ là tập compact. Khi đó **bao lồi chỉnh hình** của $K$ trong $\Omega$ là
$$ \hat K_\Omega = \Bigl\{ z \in \Omega : \lvert f(z) \rvert \le \max_K \lvert f \rvert \text{ với mọi } f \in \mathcal{O}(\Omega) \Bigr\} . $$ {#eq:dhol-hull}
Với $K = \emptyset$, ta đặt $\hat K_\Omega = \emptyset$. Tập $\Omega$ là một **miền lồi chỉnh hình** nếu $\hat K_\Omega$ compact với mỗi tập compact $K \subseteq \Omega$. Như trong @def:dhol-domain, $\Omega$ không nhất thiết liên thông.
:::

Tên gọi này có lý do. Thay $\lvert f \rvert$ bằng các hàm affine thực trên $\mathbb{R}^n$. Mỗi nửa không gian đóng được cho bởi một hàm như vậy, và bao lồi đóng của $K$ là giao của các nửa không gian đóng chứa $K$. Vậy bao lồi này là tập các điểm mà tại đó không có hàm affine nào lớn hơn giá trị lớn nhất của nó trên $K$. Bao $\hat K_\Omega$ có cùng dạng, nhưng với nhiều hàm hơn. Càng nhiều hàm thì bao càng nhỏ.

::: proposition prop:dhol-hull (Tính chất của bao) {lean="none: thư viện không có mệnh đề này"}
Cho $\Omega \subseteq \mathbb{C}^n$ là tập mở, và cho $K \subseteq \Omega$ là tập compact.

1. Ta có $K \subseteq \hat K_\Omega$, và nếu $K \ne \emptyset$ thì $\sup_{\hat K_\Omega} \lvert f \rvert = \max_K \lvert f \rvert$ với mọi $f \in \mathcal{O}(\Omega)$. Bao này là một tập đóng trong $\Omega$. Nếu $L$ compact và $K \subseteq L \subseteq \Omega$ thì $\hat K_\Omega \subseteq \hat L_\Omega$. Nếu thêm vào đó $L \subseteq \hat K_\Omega$ thì hai bao bằng nhau. Nói riêng, một bao compact là bao của chính nó.
2. Bao $\hat K_\Omega$ là tập con của bao lồi đóng của $K$. Do đó bao này bị chặn.
3. Bao $\hat K_\Omega$ compact khi và chỉ khi bao này là tập con của một tập con compact của $\Omega$.
:::

::: proof
*Phần 1.* Hai khẳng định đầu suy ra từ định nghĩa. Bao là giao của các tập $\{ z \in \Omega : \lvert f(z) \rvert \le \max_K \lvert f \rvert \}$, và mỗi tập này đều đóng trong $\Omega$. Một tập compact lớn hơn có các giá trị lớn nhất lớn hơn hoặc bằng, nên $\hat K_\Omega \subseteq \hat L_\Omega$ khi $K \subseteq L$. Khi $K \subseteq L \subseteq \hat K_\Omega$, ta có $\max_K \lvert f \rvert \le \max_L \lvert f \rvert \le \sup_{\hat K_\Omega} \lvert f \rvert = \max_K \lvert f \rvert$. Vậy $K$ và $L$ cho cùng các điều kiện trong @eq:dhol-hull.

*Phần 2.* Cho $K \ne \emptyset$, gọi $A$ là bao lồi đóng của $K$ (@def:wtop-closed-convex-hull), và lấy $a \in \Omega \setminus A$. Áp dụng @cor:hahn-closed-convex cho không gian định chuẩn thực $\mathbb{C}^n = \mathbb{R}^{2n}$. Ta được một hàm tuyến tính thực $u$ với $\sup_A u < u(a)$. Hàm $\ell(z) = u(z) - i \, u(iz)$ tuyến tính thực, và $\ell(iz) = u(iz) + i \, u(z) = i \ell(z)$. Vậy hàm này tuyến tính phức và có phần thực là $u$. Khi đó $f = e^\ell$ chỉnh hình, và $\lvert f \rvert = e^u$. Suy ra $\lvert f(a) \rvert > \max_K \lvert f \rvert$, nên $a \notin \hat K_\Omega$. Tập $K$ là tập con của một hình cầu đóng. Hình cầu đóng là tập lồi và đóng, nên chứa $A$, và $\hat K_\Omega$ bị chặn.

*Phần 3.* Nếu bao compact thì chính bao là một tập con như vậy. Giả sử $\hat K_\Omega \subseteq L$ với $L \subset \Omega$ là tập compact. Bao này là một tập đóng trong $\Omega$, nên $\hat K_\Omega = \hat K_\Omega \cap L$ đóng trong $L$. Một tập con đóng của một tập compact thì compact.
:::

Theo phần 2, bao không bao giờ đi ra vô cùng. Bao chỉ không compact khi nó đến gần tùy ý một điểm biên của $\Omega$. Với $\Omega$ lồi thì trường hợp này không thể xảy ra, vì bao lồi đóng của $K$ là một tập con compact của $\Omega$ (@prop:dhol-operations trình bày chi tiết).

## Bốn bao

::: example ex:dhol-torus (Một hình xuyến trong hai miền)
Cho $K = \{ (z, w) : \lvert z \rvert = 1, \lvert w \rvert = 2 \}$.

*Trong $\mathbb{C}^2$*, bao là song đĩa đóng $B = \{ \lvert z \rvert \le 1, \lvert w \rvert \le 2 \}$. Các hàm tọa độ $z$ và $w$ chỉ ra rằng bao là tập con của $B$. Ngược lại, cho $(z, w) \in B$ và $f \in \mathcal{O}(\mathbb{C}^2)$. Nguyên lý cực đại một biến (@cor:cif-maximum-boundary), áp dụng trước hết cho $z$ rồi cho $w$, dẫn tới
$$ \lvert f(z, w) \rvert \le \max_{\lvert \zeta \rvert = 1} \lvert f(\zeta, w) \rvert \le \max_{\lvert \zeta \rvert = 1, \lvert \omega \rvert = 2} \lvert f(\zeta, \omega) \rvert . $$

*Trong $\Omega = \mathbb{C} \times (\mathbb{C} \setminus \{0\})$* có thêm một hàm nữa là $\frac1w$. Hàm này cho ta $\lvert w \rvert \ge 2$ trên bao. Vậy bao là tập con của $\{ \lvert z \rvert \le 1, \lvert w \rvert = 2 \}$. Bao bằng đúng tập này, theo nguyên lý cực đại đối với $z$ khi $w$ cố định. Trong @fig:dhol-hull, bao thứ nhất là một hình chữ nhật và bao thứ hai là một đoạn thẳng.
:::

::: figure fig:dhol-hull {fig=n15-dhol-hull width=0.95 panels=2}
Hình xuyến $\lvert z \rvert = 1$, $\lvert w \rvert = 2$ là một điểm trong mặt phẳng của $\lvert z \rvert$ và $\lvert w \rvert$. Bên trái: bao của hình xuyến trong $\mathbb{C}^2$ là song đĩa đóng. Bên phải: bao của hình xuyến trong $\mathbb{C} \times (\mathbb{C} \setminus \{0\})$ là tích của đĩa đóng và đường tròn $\lvert w \rvert = 2$. Đường thẳng $w = 0$ không thuộc miền này.
:::

::: example ex:dhol-circle (Một đường tròn trong một hình Hartogs)
Cho $H$ là hình Hartogs ở @eq:dhol-figure. Cố định $z_0$ với $a \le \lvert z_0 \rvert < 1$ và $c$ với $b < c < 1$, và đặt $K = \{ (z_0, w) : \lvert w \rvert = c \}$. Cho $f \in \mathcal{O}(H)$, và gọi $F \in \mathcal{O}(\Delta^2)$ là thác triển của $f$ theo @thm:hart-figure. Theo nguyên lý cực đại cho $F(z_0, \cdot)$, ta có $\lvert f(z_0, w) \rvert \le \max_K \lvert f \rvert$ với mọi $w$ có $b < \lvert w \rvert \le c$. Vậy các điểm này thuộc $\hat K_H$. Các hàm $z - z_0$ và $w$ chỉ ra rằng không còn điểm nào khác:
$$ \hat K_H = \{ (z_0, w) : b < \lvert w \rvert \le c \} . $$
Tập này không compact. Tập này đến gần tùy ý các điểm $(z_0, w)$ có $\lvert w \rvert = b$, là những điểm không thuộc $H$. Vậy $H$ không lồi chỉnh hình.
:::

::: example ex:dhol-center (Song đĩa bỏ đi tâm)
Cho $\Omega = \Delta^2 \setminus \{0\}$, và cho $K$ là mặt cầu bán kính $\frac12$. Mỗi $f \in \mathcal{O}(\Omega)$ thác triển được thành $F \in \mathcal{O}(\Delta^2)$ theo phần 2 của @cor:hart-isolated. Theo @thm:hsev-maximum, giá trị lớn nhất của $\lvert F \rvert$ trên hình cầu đóng $\overline{B}(0, \frac12)$ đạt được trên mặt cầu. Vậy bao chứa hình cầu đóng bỏ đi điểm 0. Bao không lớn hơn tập này, theo phần 2 của @prop:dhol-hull. Do đó $\hat K_\Omega = \overline{B}(0, \frac12) \setminus \{0\}$, và tập này không compact. Tập $\Omega$ không lồi chỉnh hình.
:::

Với $n = 1$, mỗi tập mở đều lồi chỉnh hình. Nếu $K \subset \Omega \subseteq \mathbb{C}$ và $p \notin \Omega$ thì hàm $\frac{1}{z - p}$ cho ta $\lvert z - p \rvert \ge \operatorname{dist}(p, K)$ với mọi $z \in \hat K_\Omega$. Vậy bao có cùng khoảng cách đến phần bù của $\Omega$ như $K$, và bao compact theo phần 2 và 3 của mệnh đề. Mục tiếp theo chứng minh đẳng thức này trong $\mathbb{C}^n$ cho mỗi miền chỉnh hình. Khi đó không có một hàm đơn lẻ nào như $\frac{1}{z - p}$ để dựa vào, và chứng minh dùng mọi hàm cùng một lúc.

::: check chk:dhol-hull
1. Bao của một điểm $\{a\}$ trong $\Omega$ là gì?
2. Cho $K = \{ (z, 0) : \lvert z \rvert = 1 \} \subset \mathbb{C}^2$. Dùng các hàm $z$ và $w$ và nguyên lý cực đại để tìm $\hat K_{\mathbb{C}^2}$.
3. Trong @ex:dhol-circle, hãy chọn $\lvert z_0 \rvert < a$. Khi đó bao là gì, và bao có compact không?
:::
