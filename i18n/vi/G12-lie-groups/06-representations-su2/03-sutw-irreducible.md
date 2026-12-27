---
title: "Các biểu diễn V_m"
source: content/G12-lie-groups/06-representations-su2/03-sutw-irreducible.md
source_hash: "96330558"
translator: agent
reviewed_by: ""
---

Nhóm $SU(2)$ gồm các ma trận
$$ g = \begin{pmatrix} a & b \\ -\bar b & \bar a \end{pmatrix} , \qquad |a|^2 + |b|^2 = 1 . $$ {#eq:sutw-element}
Nó tác động lên các vectơ cột $z = (z_1, z_2)$ của $\mathbb{C}^2$, và do đó lên các hàm của $z$. Với $m \ge 0$, cho $V_m$ là không gian các đa thức thuần nhất bậc $m$ theo $z_1, z_2$, với
$$ (gp)(z) = p(g^{-1}z) = p(\bar a z_1 - bz_2, \; \bar b z_1 + az_2) . $$ {#eq:sutw-action}
Ta đã gặp biểu diễn này trong @ex:lcor-su2-reps. Số chiều của nó là $m + 1$. Ta lấy cơ sở
$$ p_j = \frac{z_2^{m - j}(-z_1)^j}{\sqrt{(m - j)! \, j!}} , \qquad j = 0, 1, \dots, m . $$ {#eq:sutw-basis}

Các ma trận đường chéo $d(t) = \operatorname{diag}(e^{it}, e^{-it})$ tạo thành một đường tròn $T$ trong $SU(2)$. Theo @eq:sutw-action
$$ d(t)p_j = e^{i(m - 2j)t}p_j . $$ {#eq:sutw-torus-action}
Các số $m, m - 2, \dots, -m$ là các [trọng]{.idx} của $V_m$, và $p_j$ là một vectơ trọng có trọng $m - 2j$.

## Tác động của đại số Lie

Với $X \in \mathfrak{su}(2)$ và $v$ trong một biểu diễn, ta viết $Xv$ cho đạo hàm của $\exp(tX)v$ tại $t = 0$. Đây là một [[lie-representation|biểu diễn]] của $\mathfrak{su}(2)$. Mỗi ma trận trong $\mathfrak{sl}(2, \mathbb{C})$ là $X + iY$ với $X, Y \in \mathfrak{su}(2)$ duy nhất (@eq:gliea-skew-hermitian), và bởi $(X + iY)v = Xv + i(Yv)$, đại số $\mathfrak{sl}(2, \mathbb{C})$ cũng tác động. Trên $V_m$, quy tắc dây chuyền cho, với các ma trận $H, E, F$ của @eq:lgp-sl2-brackets,
$$ H = -z_1\frac{\partial}{\partial z_1} + z_2\frac{\partial}{\partial z_2} , \qquad E = -z_2\frac{\partial}{\partial z_1} , \qquad F = -z_1\frac{\partial}{\partial z_2} . $$ {#eq:sutw-operators}
Ta áp dụng điều này cho cơ sở và được
$$ Hp_j = (m - 2j)p_j , \quad Ep_j = \sqrt{j(m - j + 1)}\,p_{j-1} , \quad Fp_j = \sqrt{(j + 1)(m - j)}\,p_{j+1} , $$ {#eq:sutw-ladder}
ở đó $p_{-1} = p_{m+1} = 0$ (@fig:sutw-weights). Dấu và căn trong @eq:sutw-basis làm cho các hệ số này dương và bằng nhau với $E$ và $F$.

::: figure fig:sutw-weights {fig=g12-sutw-weights width=0.9}
Các trọng của $V_4$ trên một đường thẳng. $E$ đi lên hai bước và $F$ đi xuống hai bước. Các số là các hệ số của @eq:sutw-ladder.
:::

::: proposition prop:sutw-scalar-product (Tích vô hướng) {lean="none: phát biểu dùng các biểu diễn V_m của SU(2), mà thư viện này chưa định nghĩa"}
Tích vô hướng trên $V_m$ mà $p_0, \dots, p_m$ là một cơ sở trực chuẩn thì bất biến dưới $SU(2)$.
:::

::: proof
Theo @eq:sutw-ladder, $H$ tự liên hợp và $E^* = F$. Một ma trận trong $\mathfrak{su}(2)$ là $X = isH + \beta E - \bar\beta F$ với $s \in \mathbb{R}$ và $\beta \in \mathbb{C}$. Vậy $X^* = -isH + \bar\beta F - \beta E = -X$ trên $V_m$. Do đó $\exp X$ tác động bởi một ánh xạ unita. Ảnh của ánh xạ mũ sinh ra nhóm liên thông $SU(2)$ (@lem:lgp-generated).
:::

## Phân loại

::: theorem thm:sutw-irreducible (Các biểu diễn bất khả quy) {lean="none: phát biểu dùng các biểu diễn V_m của SU(2), mà thư viện này chưa định nghĩa"}
1. Mỗi $V_m$ là một biểu diễn bất khả quy của $SU(2)$.
2. Mỗi biểu diễn phức bất khả quy của $SU(2)$ có số chiều hữu hạn đẳng cấu với đúng một $V_m$.
3. Biểu diễn $V_m$ đến từ một biểu diễn của $SO(3)$ đúng khi $m$ chẵn. Các không gian $V_{2l}$ với $l \ge 0$, có số chiều $2l + 1$, là mọi biểu diễn phức bất khả quy của $SO(3)$ có số chiều hữu hạn.
:::

::: proof
*Phần 1.* Cho $U \ne 0$ là một không gian con bất biến của $V_m$. Với $u \in U$, đạo hàm $Xu$ của một đường cong trong $U$ nằm trong $U$. Vậy $H$, $E$ và $F$ giữ $U$ bất biến. Vậy $U$ chứa một vectơ riêng của $H$, đó là một $p_j$ sai khác một hằng số nhân, vì các trị riêng $m - 2j$ khác nhau. Theo @eq:sutw-ladder, $E$ và $F$ dẫn từ $p_j$ đến mọi $p_k$ khác. Vậy $U = V_m$.

*Phần 2.* Cho $V$ bất khả quy có số chiều hữu hạn. Đồng cấu $SU(2) \to GL(V)$ trơn (@thm:gexp-continuous-smooth), nên $\mathfrak{sl}(2, \mathbb{C})$ tác động lên $V$. Nếu đại số này giữ một không gian con $U$ bất biến thì mỗi $\exp X$ với $X \in \mathfrak{su}(2)$ giữ $U$ bất biến. Các phần tử này sinh ra nhóm liên thông $SU(2)$, nên $U = 0$ hoặc $U = V$. Do đó $V$ là một môđun bất khả quy của $\mathfrak{sl}(2, \mathbb{C})$. Chứng minh của phần 1 cho thấy điều tương tự với $V_m$. Theo @thm:sltw-classification, có một môđun bất khả quy trong mỗi số chiều, sai khác một đẳng cấu. Vậy với $m = \dim V - 1$, có một song ánh tuyến tính $A \colon V_m \to V$ giao hoán với đại số. Khi đó $A$ giao hoán với $\exp X$ khi $X \in \mathfrak{su}(2)$, và do đó với toàn bộ $SU(2)$. Các $m$ khác nhau cho các số chiều khác nhau.

*Phần 3.* Đồng cấu $\rho \colon SU(2) \to SO(3)$ là toàn ánh và có hạt nhân $\{1, -1\}$ (@thm:lgp-su2-so3). Phần tử $-1$ tác động lên $V_m$ bởi $p(z) \mapsto p(-z) = (-1)^mp(z)$. Nếu tác động của $g$ chỉ phụ thuộc vào $\rho(g)$ thì $-1$ tác động như $1$, nên $m$ chẵn. Đảo lại, cho $m$ chẵn. Khi đó $\rho(g) \mapsto (g \text{ trên } V_m)$ là một đồng cấu được định nghĩa tốt. Nó liên tục, vì $SO(3)$ là thương $SU(2)/\{1, -1\}$. Một biểu diễn của $SO(3)$ và hợp của nó với $\rho$ có cùng các không gian con bất biến, nên phần 2 cho khẳng định cuối.
:::

Theo @cor:lhaa-complete-reducibility, mỗi biểu diễn $V$ của $SU(2)$ có số chiều hữu hạn là một tổng của các không gian $V_m$. Ta viết $V \cong \bigoplus_m a_mV_m$, ở đó $a_m$ là bội của $V_m$.

## Các phép quay

Ta cố định ánh xạ $\rho$. Ứng với điểm $(x, y, z) \in \mathbb{R}^3$ là ma trận
$$ M(x, y, z) = \begin{pmatrix} iz & -y + ix \\ y + ix & -iz \end{pmatrix} \in \mathfrak{su}(2) , \qquad M(\rho(g)v) = g\,M(v)\,g^{-1} . $$ {#eq:sutw-rotation}
Đây là ánh xạ của @thm:lgp-su2-so3 cho cơ sở trực chuẩn thuận tay phải $-k, j, i$ của các quaternion thuần ảo: $M(x, y, z)$ là ma trận của quaternion $-xk + yj + zi$ trong @eq:lgp-quaternion-matrix. Vậy $\cos\frac\theta2 + \sin\frac\theta2\,\mathbf{n}$ đi đến phép xoay góc $\theta$ quanh $\mathbf{n}$. Nói riêng
$$ \begin{aligned} d(t) &\mapsto \text{phép xoay góc } 2t \text{ lấy } z\text{ làm trục} , \\ r(\beta) = \begin{pmatrix} \cos\frac\beta2 & -\sin\frac\beta2 \\ \sin\frac\beta2 & \cos\frac\beta2 \end{pmatrix} &\mapsto \text{phép xoay góc } \beta \text{ lấy } y\text{ làm trục} . \end{aligned} $$ {#eq:sutw-turns}

::: pitfall pit:sutw-half-angle (Thừa số 2)
Tham số $t$ của $d(t)$ là một nửa góc $\theta = 2t$ của phép quay. Vậy $d(t)$ tác động lên $p_j$ bởi $e^{i(m - 2j)t} = e^{i(m/2 - j)\theta}$, và $m/2 - j$ là một số nguyên đúng khi $m$ chẵn.
:::

::: example ex:sutw-small ($V_1$ và $V_2$)
Với $m = 1$, cơ sở là $p_0 = z_2$, $p_1 = -z_1$. Theo @eq:sutw-action $gp_0 = \bar bz_1 + az_2 = ap_0 - \bar bp_1$ và $gp_1 = bp_0 + \bar ap_1$. Vậy ma trận của $g$ là chính $g$, và $V_1 \cong \mathbb{C}^2$.

Với $m = 2$, không gian $V_2$ đẳng cấu với $\mathbb{C}^3$ cùng các phép quay $\rho(g)$. Viết thành các hàm tuyến tính trên $\mathbb{R}^3$, cơ sở là
$$ p_0 = -\tfrac{1}{\sqrt2}(x - iy) , \qquad p_1 = z , \qquad p_2 = \tfrac{1}{\sqrt2}(x + iy) . $$ {#eq:sutw-linear-functions}
Phép xoay góc $\theta$ quanh trục $z$ đưa hàm $x - iy$ đến $e^{i\theta}(x - iy)$, nên trọng của nó là $2$. Vậy không gian này chứa một $V_m$ với $m \ge 2$, và vì số chiều của nó là $3$, nó là $V_2$. Toán tử $F$ cho $Fp_0 = \sqrt2\,p_1$ và $Fp_1 = \sqrt2\,p_2$, như trong @eq:sutw-ladder.
:::

::: check chk:sutw-irreducible
1. Các $V_m$ nào là biểu diễn của $SO(3)$, và số chiều của chúng là bao nhiêu?
2. Tìm các trọng của $V_3$, và tính $EFp_0$.
3. Không gian thực gồm các đa thức thực bậc $m$ theo $z_1, z_2$ có bất biến dưới $SU(2)$ không?
:::
