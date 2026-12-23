---
title: "Một dạng có độ dài không đổi"
source: content/G8-riemannian-geometry/12-bochner-method/01-boch-opening.md
source_hash: "25c01821"
translator: agent
reviewed_by: ""
---

Cho $\omega$ là một $1$-dạng không có không điểm trên một mặt compact $\Sigma$ giống $2$. Khi đó trường $\omega^\sharp$ xác định bởi $\langle \omega^\sharp, Y \rangle = \omega(Y)$ cũng không có không điểm. Nhưng tổng các chỉ số của các không điểm là $\chi(\Sigma) = -2$ theo @thm:ggb-poincare-hopf. Vậy mỗi $1$-dạng trên $\Sigma$, dù đóng hay không, có một không điểm, và không dạng nào có độ dài không đổi $1$. Trên xuyến phẳng, $dx$ và $dy$ có độ dài $1$. Độ cong nào cho phép các dạng như vậy? Các dạng của @fig:boch-opening thỏa mãn $d\omega = 0$ và một phương trình thứ hai $\delta\omega = 0$. Mục này định nghĩa $\delta$.

## Độ dài của một dạng

Tại $p \in M$, cho $e_1, \dots, e_n$ là một cơ sở trực chuẩn của $T_pM$, và $e^1, \dots, e^n$ là cơ sở đối ngẫu. Ta lấy tích trong của các $k$-dạng sao cho các dạng $e^{i_1} \wedge \dots \wedge e^{i_k}$ với $i_1 < \dots < i_k$ là trực chuẩn. Đây là @eq:wedge-inner cho không gian đối ngẫu, nên nó không phụ thuộc vào cơ sở. Tổng chỉ chạy trên các bộ chỉ số tăng. Do đó $|e^1 \wedge e^2| = 1$, chứ không phải $\sqrt2$. Với các $1$-dạng, ta có $|\omega| = |\omega^\sharp|$.

Phép co $i_X\beta = \beta(X, \cdot, \dots, \cdot)$ là toán tử liên hợp của phép nhân ngoài:
$$ \langle e^i \wedge \alpha, \beta \rangle = \langle \alpha, i_{e_i} \beta \rangle . $$ {#eq:boch-contraction}
Chỉ cần kiểm tra điều này cho các tích của các $e^j$.

Theo @prop:lcc-induced, liên thông tác động lên các dạng bởi
$$ (\nabla_X \omega)(Y_1, \dots, Y_k) = X\big( \omega(Y_1, \dots, Y_k) \big) - \sum_j \omega(Y_1, \dots, \nabla_X Y_j, \dots, Y_k) . $$ {#eq:boch-nabla-form}
Nó thỏa mãn quy tắc tích cho $\alpha \wedge \beta$, và cả cho $\langle \alpha, \beta \rangle$, vì $\nabla g = 0$.

Ta thường dùng một khung trực chuẩn gần $p$ với $\nabla e_i = 0$ tại $p$. Để có một khung như vậy, hãy dời một cơ sở trực chuẩn của $T_pM$ bằng phép vận chuyển song song dọc theo các đường trắc địa xuất phát từ $p$. Ta gọi nó là *song song tại* $p$.

::: lemma lem:boch-d (Đạo hàm ngoài tính theo liên thông)
Với mỗi khung trực chuẩn, $d\omega = \sum_i e^i \wedge \nabla_{e_i} \omega$.
:::

::: proof
Vế phải $D\omega$ không phụ thuộc vào khung. Trên các hàm, $Df = df$. Quy tắc tích cho $D(\alpha \wedge \beta) = D\alpha \wedge \beta + (-1)^k \alpha \wedge D\beta$ với một $k$-dạng $\alpha$. Với một hàm $f$, ta có
$$ (D \, df)(X, Y) = (\nabla_X df)(Y) - (\nabla_Y df)(X) = \operatorname{Hess} f(X, Y) - \operatorname{Hess} f(Y, X) = 0 . $$
Theo @thm:dfm-exterior-derivative các quy tắc này xác định $d$.
:::

## Đối vi phân

::: definition def:boch-codifferential (Đối vi phân)
**Đối vi phân** $\delta \colon \Omega^k(M) \to \Omega^{k-1}(M)$ là
$$ \delta\omega = -\sum_{i=1}^{n} i_{e_i} \nabla_{e_i} \omega $$ {#eq:boch-codifferential}
với một khung trực chuẩn bất kỳ. Với một hàm, $\delta f = 0$.
:::

Nó không cần định hướng. Với một $1$-dạng, $\delta\omega = -\operatorname{div} \omega^\sharp$ (@exr:boch-divergence), nên trong $\mathbb{R}^n$ nó là $-\sum \partial_i \omega_i$. Với $\omega = df$, ta được $\delta \, df = -\Delta f$, trong đó $\Delta f = \operatorname{div} \operatorname{grad} f$ là [[laplace-beltrami|toán tử Laplace]] như trong G4.

Với các dạng $\alpha, \beta$ cùng bậc, trong đó có một dạng có giá compact, đặt
$$ (\alpha, \beta) = \int_M \langle \alpha, \beta \rangle \, dV_g , \qquad \|\alpha\|^2 = (\alpha, \alpha) , $$ {#eq:boch-l2}
với mật độ $dV_g$ của @eq:rmet-density.

::: proposition prop:boch-adjoint ($\delta$ là toán tử liên hợp của $d$)
Cho $\alpha \in \Omega^{k}(M)$ và $\beta \in \Omega^{k+1}(M)$, trong đó có một dạng có giá compact. Khi đó $(d\alpha, \beta) = (\alpha, \delta\beta)$. Ở đây $M$ không nhất thiết định hướng được.
:::

::: proof
Gọi $X$ là trường với $\langle X, Y \rangle = \langle \alpha, i_Y \beta \rangle$ với mọi $Y$. Nó có giá compact. Lấy một khung song song tại $p$. Tại $p$, quy tắc tích và @eq:boch-contraction cho
$$ \begin{aligned} \operatorname{div} X = \sum_i e_i \langle X, e_i \rangle &= \sum_i \langle \nabla_{e_i} \alpha, i_{e_i} \beta \rangle + \sum_i \langle \alpha, i_{e_i} \nabla_{e_i} \beta \rangle \\ &= \langle d\alpha, \beta \rangle - \langle \alpha, \delta\beta \rangle . \end{aligned} $$ {#eq:boch-field}
Ta đã dùng @lem:boch-d. Tích phân của $\operatorname{div} X$ bằng $0$ theo phần 2 của @prop:lcc-divergence.
:::

Vậy $\delta\delta = 0$, vì $(\delta\delta\beta, \alpha) = (\beta, dd\alpha) = 0$ với mọi $\alpha$ có giá compact.

Nếu $M$ có định hướng, thì còn có một công thức với toán tử sao Hodge của @def:wedge-hodge-star. Trên các $k$-dạng, ta có
$$ \delta = (-1)^{n(k+1)+1} \star d \, \star . $$ {#eq:boch-star}
Theo định lý Stokes, $\int d(\alpha \wedge \star\beta) = 0$, nên với $\beta \in \Omega^k$ ta được $(d\alpha, \beta) = \int d\alpha \wedge \star\beta = (-1)^k \int \alpha \wedge d \star \beta$. Dạng $d \star \beta$ có bậc $n - k + 1$, và ở bậc đó $\star\star = (-1)^{(n-k+1)(k-1)}$. Hai dấu này cho @eq:boch-star. Chẳng hạn, cho $\omega = x \, dx$ trong mặt phẳng. Khi đó $\star\omega = x \, dy$ và $\star d \star \omega = 1$. Dấu là $(-1)^5$, và $\delta\omega = -1 = -\partial_x x$.

## Toán tử Laplace-Hodge

::: definition def:boch-hodge-laplacian (Toán tử Laplace-Hodge)
**Toán tử Laplace-Hodge** là $\Delta_H = d\delta + \delta d \colon \Omega^k(M) \to \Omega^k(M)$.
:::

Trên các hàm, ta có
$$ \Delta_H f = \delta \, df = -\Delta f . $$ {#eq:boch-sign}
Vậy $\Delta_H$ có dấu ngược với $\Delta$. Theo @prop:boch-adjoint, trên một đa tạp compact $M$, ta có
$$ (\Delta_H \omega, \omega) = \|d\omega\|^2 + \|\delta\omega\|^2 \ge 0 . $$ {#eq:boch-energy}

::: pitfall pit:boch-signs (Toán tử Laplace nào?)
Nhiều sách viết $\Delta$ cho toán tử mà ở đây ta viết là $\Delta_H$. Trong chương này $\Delta$ chỉ tác động lên các hàm, và $\Delta = \operatorname{div} \operatorname{grad}$. Một trị riêng $\lambda \ge 0$ luôn thuộc về $-\Delta$ hoặc $\Delta_H$.
:::

Cả $d$ và $\delta$ đều giao hoán với $\Delta_H$, vì $dd = 0$ và $\delta\delta = 0$. Chẳng hạn, cho $z$ là độ cao trên mặt cầu đơn vị $S^2$. Theo @ex:stk-cap, $\Delta z = -2z$. Vậy
$$ \Delta_H z = 2z , \qquad \Delta_H \, dz = d\Delta_H z = 2 \, dz . $$ {#eq:boch-dz}

::: check chk:boch-opening
1. Tính $\delta\omega$ và $\Delta_H\omega$ với $\omega = x^2 \, dy$ và với $\omega = x^2 \, dx$ trong mặt phẳng.
2. Tính $|dx \wedge dy + dy \wedge dz|$ trong $\mathbb{R}^3$.
3. Vì sao @prop:boch-adjoint cần một điều kiện về giá?
:::
