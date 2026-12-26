---
title: "Các độ đo bất biến"
source: content/N16-ergodic-theory/12-amenable-groups/05-flr-invariant.md
source_hash: "0f2c039a"
translator: agent
reviewed_by: ""
---

Mỗi ánh xạ liên tục của một không gian mêtric compact khác rỗng có một độ đo xác suất bất biến (@prop:uqe-set). Bây giờ $\Gamma$ tác động bằng các phép đồng phôi: mỗi $g \in \Gamma$ có một phép đồng phôi $T_g$ của $X$, với $T_1 = \mathrm{id}$ và $T_gT_h = T_{gh}$. Có một độ đo xác suất nào mà mọi $T_g$ đều bảo toàn không? Hai ánh xạ không nhất thiết có một độ đo chung như vậy.

::: example ex:flr-no-common (Hai ánh xạ không có độ đo chung)
Dán hai đầu mút $0$ và $1$ của $[0, 1]$ để được đường tròn $\mathbb{T}$. Cho $R$ là phép quay $x \mapsto x + \alpha$ với $\alpha$ vô tỉ, và đặt $h(x) = x^2$. Đây là một phép đồng phôi của đường tròn với điểm bất động $0$, và nó kéo mọi điểm khác về $0$. Theo @ex:uqe-square, các độ đo xác suất bất biến của $x^2$ trên $[0, 1]$ là các tổ hợp lồi của $\delta_0$ và $\delta_1$. Trên đường tròn, hai độ đo này là một. Vậy $\delta_0$ là độ đo xác suất bất biến duy nhất của $h$. Nhưng $R$ đưa $\delta_0$ tới $\delta_\alpha \ne \delta_0$.
:::

Với các ánh xạ giao hoán, điều này không thể xảy ra.

::: theorem thm:flr-invariant-measure (Nhóm amenable và độ đo bất biến)
Cho $\Gamma$ là một nhóm đếm được. Nhóm $\Gamma$ là amenable khi và chỉ khi mỗi tác động của nó bằng các phép đồng phôi lên một không gian mêtric compact khác rỗng có một độ đo xác suất Borel bất biến.
:::

::: proof
*Cho $\Gamma$ là amenable.* Cho $(F_n)$ là một dãy Følner, và cố định một điểm $x \in X$. Các phiếm hàm $f \mapsto A_{F_n}f(x)$ trên $C(X)$ là dương, với giá trị $1$ tại $f = 1$. Không gian $C(X)$ khả li. Vậy theo @prop:wtop-sequential có một dãy con mà dọc theo đó $A_{F_n}f(x)$ có một giới hạn $J(f)$ với mỗi $f \in C(X)$. Theo định lý Riesz (@thm:rmk-riesz) có một độ đo xác suất Borel $\mu$ với $J(f) = \int f \, d\mu$. Theo @eq:flr-average ta có
$$ \lvert A_{F_n}(f \circ T_h)(x) - A_{F_n}f(x) \rvert \le \max \lvert f \rvert \cdot \frac{\lvert hF_n \triangle F_n \rvert}{\lvert F_n \rvert} \to 0 . $$ {#eq:flr-almost-invariant}
Vậy $\int f \circ T_h \, d\mu = \int f \, d\mu$ với mọi $f \in C(X)$ và $h \in \Gamma$. Theo @prop:mps-integral mỗi $T_h$ bảo toàn $\mu$.

*Giả sử $\Gamma$ không phải là amenable.* Khi đó điều kiện Reiter sai. Cho $K$, $\varphi_s$ và $\delta$ như trong @lem:flr-separation, và cho $M$ là một cận của mọi $\lvert \varphi_s \rvert$. Một điểm $x$ của $Z = \big( [-M, M]^{\Gamma} \big)^K$ là một họ các hàm $x_s : \Gamma \to [-M, M]$. Tích $Z$ có đếm được thừa số, nên nó là một không gian mêtric compact đối với sự hội tụ theo từng tọa độ. Các ánh xạ $(T_hx)_s(k) = x_s(kh)$ liên tục, và $T_gT_h = T_{gh}$ như với phép dịch trong @eq:flr-shift. Đặt $y = (\varphi_s)_{s \in K}$, và gọi $Y$ là bao đóng của quỹ đạo $\{T_hy : h \in \Gamma\}$ của nó. Khi đó $\Gamma$ tác động lên tập compact $Y$.

Hàm $\Phi(x) = \sum_{s \in K} \big( x_s(s) - x_s(1) \big)$ liên tục trên $Z$. Trên quỹ đạo, nó là $\Phi(T_hy) = \sum_s (\varphi_s(sh) - \varphi_s(h)) \ge \delta$. Vậy $\Phi \ge \delta$ trên $Y$. Giả sử $\mu$ là một độ đo xác suất bất biến trên $Y$, và đặt $e_s(x) = x_s(1)$. Khi đó $x_s(s) = e_s(T_sx)$, nên $\int \Phi \, d\mu = \sum_s \big( \int e_s \circ T_s \, d\mu - \int e_s \, d\mu \big) = 0$. Điều này mâu thuẫn với $\Phi \ge \delta$.
:::

Theo @cor:flr-abelian, các phép đồng phôi giao hoán $T_1, \dots, T_d$ của một không gian mêtric compact khác rỗng có một độ đo xác suất bất biến chung. Và @ex:flr-no-common cho một chứng minh thứ hai rằng nhóm tự do không phải là amenable: đặt $R$ thay cho $a$ và $h$ thay cho $b$ trong mỗi từ rút gọn.

Phần đầu của chứng minh cho thấy nhiều hơn: mỗi giới hạn của các trung bình trên một dãy Følner, từ điểm xuất phát bất kỳ, là một độ đo bất biến. Nếu chỉ có một độ đo như vậy, thì mọi trung bình hội tụ tới cùng một số (@exr:flr-uniform).

::: check chk:flr-invariant
1. Nhóm sinh bởi $x \mapsto -x$ và $x \mapsto x + 1$ tác động lên $\mathbb{R}$. Nhóm này có là amenable không? Nó có một độ đo xác suất bất biến trên $\mathbb{R}$ không?
2. Dùng phần đầu của chứng minh cho các lũy thừa của $h$ trong @ex:flr-no-common với $F_n = [0, n)$ và một điểm $x$ bất kỳ. Ta được độ đo nào?
:::
