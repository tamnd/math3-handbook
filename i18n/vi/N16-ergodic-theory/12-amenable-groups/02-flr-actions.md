---
title: "Các tác động"
source: content/N16-ergodic-theory/12-amenable-groups/02-flr-actions.md
source_hash: "1424dd80"
translator: agent
reviewed_by: ""
---

Trong chương này $\Gamma$ là một nhóm đếm được, hữu hạn hoặc vô hạn, với phần tử đơn vị $1$. Với $\mathbb{Z}^d$ ta viết $+$ và $0$. Bộ ba $(X, \mathcal{B}, \mu)$ là một không gian xác suất.

::: definition def:flr-action (Tác động của một nhóm)
Một **tác động bảo toàn độ đo** của $\Gamma$ lên $(X, \mathcal{B}, \mu)$ là một họ các ánh xạ đo được $T_g : X \to X$ với $g \in \Gamma$ sao cho $T_1 = \mathrm{id}$, $T_g T_h = T_{gh}$ và $\mu(T_g^{-1}A) = \mu(A)$ với mọi $A \in \mathcal{B}$.

Ta viết $\mathcal{I}_\Gamma = \{ A \in \mathcal{B} : T_g^{-1}A = A \text{ với mọi } g \in \Gamma \}$ cho σ-đại số các tập bất biến. Tác động là ergodic nếu mỗi $A \in \mathcal{I}_\Gamma$ có độ đo $0$ hoặc $1$. Một tác động của một nhóm vô hạn là trộn nếu với mọi $A, B \in \mathcal{B}$ và $\varepsilon > 0$ chỉ có hữu hạn $g$ thỏa mãn
$$ \lvert \mu(A \cap T_g^{-1}B) - \mu(A)\mu(B) \rvert > \varepsilon . $$ {#eq:flr-mixing}
:::

Mỗi $T_g$ khả nghịch với ánh xạ ngược $T_{g^{-1}}$. Một tác động của $\mathbb{Z}$ gồm các lũy thừa $T_n = T^n$ của một ánh xạ khả nghịch $T$.

::: lemma lem:flr-invariant (Tính bất biến và các tập có độ đo không)
Cho $f$ khả tích.

1. Nếu $f \circ T_g = f$ hầu khắp nơi với mỗi $g \in \Gamma$, thì $f = f^*$ hầu khắp nơi với một hàm $f^*$ nào đó đo được đối với $\mathcal{I}_\Gamma$.
2. Với mỗi $g$ ta có $\mathbb{E}[f \circ T_g \mid \mathcal{I}_\Gamma] = \mathbb{E}[f \mid \mathcal{I}_\Gamma]$ hầu khắp nơi.
:::

::: proof
*Phần 1.* Tập $N$ các $x$ với $f(T_gx) \ne f(x)$ với một $g$ nào đó là một hợp đếm được các tập có độ đo không. Vậy $X' = \bigcap_h T_h^{-1}(X \setminus N)$ có độ đo $1$, và nó bất biến. Hàm $f^* = f \cdot 1_{X'}$ bất biến tại mỗi điểm, nên nó đo được đối với $\mathcal{I}_\Gamma$.

*Phần 2.* Với $A \in \mathcal{I}_\Gamma$ ta có $1_A = 1_A \circ T_g$. Vậy $\int_A f \circ T_g \, d\mu = \int (1_A f) \circ T_g \, d\mu = \int_A f \, d\mu$.
:::

## Các ví dụ

*Các ánh xạ giao hoán.* Cho $T_1, \dots, T_d$ là các ánh xạ khả nghịch bảo toàn $\mu$ và giao hoán với nhau. Khi đó $T_u = T_1^{u_1} \cdots T_d^{u_d}$ với $u \in \mathbb{Z}^d$ là một tác động của $\mathbb{Z}^d$. Tác động này có thể là ergodic ngay cả khi không có $T_u$ riêng lẻ nào là ergodic. Lấy $X = \{0, 1\}^2$ với bốn điểm có trọng số $\frac14$, cho $T_1$ đổi tọa độ thứ nhất và $T_2$ đổi tọa độ thứ hai. Tác động nối cả bốn điểm với nhau, nhưng một quỹ đạo của một ánh xạ $T_u$ có không quá hai điểm.

*Các cách tô màu.* Gọi $X = \{0, \dots, k-1\}^{\Gamma}$ là tập các cách tô màu $x = (x_h)_{h \in \Gamma}$ của $\Gamma$. Độ đo $\mu$ làm cho các màu độc lập, mỗi màu có phân phối $p$. Phép dịch là
$$ (T_gx)_h = x_{hg} . $$ {#eq:flr-shift}
Đó là một tác động, vì $(T_g(T_hx))_k = (T_hx)_{kg} = x_{kgh}$. Nó bảo toàn $\mu$, vì nó chỉ đổi tên các tọa độ độc lập. Với $\Gamma = \mathbb{Z}$ đó là phép dịch Bernoulli hai phía (@def:mps-bernoulli). Với $\Gamma = \mathbb{Z}^d$ ta có $(T_ux)_v = x_{u+v}$.

::: proposition prop:flr-bernoulli (Các cách tô màu)
Cho $\Gamma$ vô hạn. Khi đó phép dịch trên các cách tô màu độc lập của $\Gamma$ là trộn và ergodic.
:::

::: proof
Cho $A$ và $B$ chỉ phụ thuộc vào các màu của các tập hữu hạn $K$ và $L$. Khi đó $T_g^{-1}B$ phụ thuộc vào các màu của $Lg$. Với mọi $g$ ngoài tập hữu hạn $L^{-1}K$, các tập $K$ và $Lg$ rời nhau, nên $A$ và $T_g^{-1}B$ độc lập. Giả sử $u$ và $v$ là các tổ hợp tuyến tính của các hàm chỉ thị của những tập như vậy. Khi đó $\int u \cdot v \circ T_g \, d\mu = \int u \, d\mu \int v \, d\mu$ với mọi $g$, trừ hữu hạn phần tử. Các hàm $u$ này trù mật trong $L^2$ (@lem:wmx-pi-dense). Theo bất đẳng thức Cauchy-Schwarz, cả hai vế thay đổi ít nếu $u$ và $v$ thay đổi ít trong $L^2$. Vậy tác động là trộn.

Một tác động trộn là ergodic: với $B = A \in \mathcal{I}_\Gamma$, @eq:flr-mixing cho $\mu(A) - \mu(A)^2 \le \varepsilon$ với mỗi $\varepsilon > 0$.
:::

*Các tự đẳng cấu của xuyến.* Một nhóm các ma trận nguyên $M$ với $\lvert \det M \rvert = 1$ tác động lên $\mathbb{T}^d$ bởi $x \mapsto Mx$ và bảo toàn độ đo Lebesgue (@thm:mps-toral). Tác động là ergodic nếu một trong các ma trận cho một ánh xạ ergodic (@thm:wmx-toral). Một ví dụ là $\mathrm{SL}_2(\mathbb{Z})$, nhóm các ma trận nguyên $2 \times 2$ có định thức $1$.

## Hai phía

Thứ tự của các thừa số là quan trọng. Với một hàm $f$ trên $X$ đặt $V_gf = f \circ T_g$. Khi đó $V_gV_hf = f \circ T_h \circ T_g = V_{hg}f$. Với một tập hữu hạn khác rỗng $F \subseteq \Gamma$ đặt
$$ A_F f(x) = \frac{1}{\lvert F \rvert} \sum_{g \in F} f(T_gx) , \qquad \text{nên} \qquad A_F(V_hf)(x) = \frac{1}{\lvert F \rvert} \sum_{g \in hF} f(T_gx) . $$ {#eq:flr-average}
Một bước $h$ trong hàm dịch $F$ tới $hF$, ở bên trái. Vậy các trung bình này cần các tập hữu hạn có $hF \triangle F$ nhỏ. Các trung bình của $f \circ T_g^{-1}$ trên $g \in F$ cần $Fh \triangle F$ nhỏ. Ta dùng bên trái trong cả chương.

::: check chk:flr-actions
1. Cho $T$ là một ánh xạ khả nghịch bảo toàn $\mu$. Khi nào tác động $T_{(i, j)} = T^{i-j}$ của $\mathbb{Z}^2$ là ergodic? Tác động này có thể là trộn không, nếu $\mathcal{B}$ có một tập với $0 < \mu(A) < 1$?
2. Vì sao nói chung $(S_gx)_h = x_{gh}$ không phải là một tác động theo nghĩa của @def:flr-action? Hãy sửa công thức.
:::
