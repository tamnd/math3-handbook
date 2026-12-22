---
title: "Độ cong Ricci và phép phân tích tensor"
source: content/G8-riemannian-geometry/04-curvature/04-rcur-ricci.md
source_hash: "19d6a86b"
translator: agent
reviewed_by: ""
---

::: definition def:rcur-ricci (Độ cong Ricci và độ cong vô hướng)
**Độ cong Ricci** là dạng song tuyến tính $\operatorname{Ric}(Y, Z) = \operatorname{tr} \big( X \mapsto R(X, Y) Z \big)$, và **độ cong vô hướng** là vết của dạng này. Trong một cơ sở trực chuẩn của $T_pM$,
$$ \operatorname{Ric}(Y, Z) = \sum_i \langle R(e_i, Y) Z, e_i \rangle , \qquad \operatorname{scal} = \sum_j \operatorname{Ric}(e_j, e_j) . $$ {#eq:rcur-ricci}
Một **mêtric Einstein** là một mêtric với $\operatorname{Ric} = \lambda g$, trong đó $\lambda$ là một hằng số.
:::

Theo phần 3 của @prop:rcur-symmetries, dạng $\operatorname{Ric}$ đối xứng. Nếu $e_1 = v$ là một vectơ đơn vị, thì
$$ \operatorname{Ric}(v, v) = \sum_{i \ge 2} K(e_i, v) , \qquad \operatorname{scal} = \sum_{i \ne j} K(e_i, e_j) . $$ {#eq:rcur-averages}
Vậy $\operatorname{Ric}(v, v)$ bằng $n - 1$ lần trung bình của $K$ trên các mặt phẳng chứa $v$, và độ cong vô hướng là một tổng trên mọi cặp. Với $n = 2$, ta có $\operatorname{Ric} = K g$ và $\operatorname{scal} = 2K$. Với độ cong hằng $k$, ta được $\operatorname{Ric} = (n-1) k \, g$ và $\operatorname{scal} = n(n-1) k$.

::: example ex:rcur-einstein-product (Một mêtric Einstein có các mặt phẳng khác nhau)
Trong $S^2 \times S^2$, lấy một cơ sở trực chuẩn $e_1, e_2, f_1, f_2$ từ hai nhân tử. Chỉ mặt phẳng của $e_1, e_2$ và mặt phẳng của $f_1, f_2$ có độ cong $1$, còn bốn mặt phẳng kia có độ cong $0$. Vậy $\operatorname{Ric}(e_i, e_i) = \operatorname{Ric}(f_i, f_i) = 1$. Các số hạng hỗn hợp cũng triệt tiêu, vì $R$ là tổng của các tensor của hai nhân tử. Do đó $\operatorname{Ric} = g$. Mêtric này là mêtric Einstein, nhưng độ cong thiết diện nhận mọi giá trị từ $0$ đến $1$. Với $n = 3$, điều này không thể xảy ra (@exr:rcur-einstein-three).
:::

## Đồng nhất thức Bianchi thứ hai

Các đạo hàm $\nabla R$ và $\nabla \operatorname{Ric}$ được định nghĩa bằng quy tắc tích của @prop:lcc-induced. Vậy $(\nabla_X R)(Y, Z)W$ là $\nabla_X (R(Y, Z) W)$ trừ đi ba số hạng có $\nabla_X$ tác động lên $Y$, lên $Z$ và lên $W$. Độ phân kỳ của $\operatorname{Ric}$ là $1$-dạng $(\operatorname{div} \operatorname{Ric})(Z) = \sum_i (\nabla_{e_i} \operatorname{Ric})(e_i, Z)$.

::: theorem thm:rcur-bianchi (Đồng nhất thức Bianchi thứ hai)
Với mọi vectơ $X, Y, Z, W$ tại một điểm,
$$ (\nabla_X R)(Y, Z) W + (\nabla_Y R)(Z, X) W + (\nabla_Z R)(X, Y) W = 0 . $$ {#eq:rcur-bianchi}
Hệ quả là $\operatorname{div} \operatorname{Ric} = \frac{1}{2} \, d \operatorname{scal}$.
:::

::: proof
Lấy tọa độ chuẩn tắc tại $p$ (@prop:rgeo-normal-coordinates). Ở đó $g_{ij} = \delta_{ij}$ và $\nabla_i \partial_j = 0$ tại $p$. Theo tính tuyến tính, cho $X, Y, Z, W$ là $\partial_i, \partial_j, \partial_k, \partial_l$. Tại $p$, ba số hạng thêm vào trong $\nabla R$ triệt tiêu, nên
$$ (\nabla_i R)(\partial_j, \partial_k) \partial_l = \nabla_i \nabla_j \nabla_k \partial_l - \nabla_i \nabla_k \nabla_j \partial_l \quad \text{tại } p . $$
Cộng thêm hai số hạng có được bằng hoán vị vòng quanh, và nhóm sáu tích theo chỉ số cuối cùng của chúng. Hai tích kết thúc bằng $\nabla_k$ là $\nabla_i \nabla_j \nabla_k \partial_l - \nabla_j \nabla_i \nabla_k \partial_l = R(\partial_i, \partial_j)(\nabla_k \partial_l)$. Biểu thức này bằng $0$ tại $p$, vì $R$ là một tensor và $\nabla_k \partial_l = 0$ tại $p$. Hai cặp còn lại triệt tiêu vì cùng lý do.

Với khẳng định thứ hai, viết $R_{ijkl;m}$ cho các thành phần của $\nabla_{\partial_m} R$ tại $p$. Theo @eq:rcur-ricci, $\operatorname{Ric}_{jk} = \sum_i R_{ijki}$. Trong $R_{jkli;i} + R_{kili;j} + R_{ijli;k} = 0$, đặt $l = k$, và lấy tổng theo $i$ và $k$. Đạo hàm hiệp biến giao hoán với phép lấy vết, vì $\nabla g = 0$. Theo các tính đối xứng, $\sum_k R_{jkki} = \operatorname{Ric}_{ji}$, $\sum_{i,k} R_{kiki} = -\operatorname{scal}$ và $\sum_i R_{ijki} = \operatorname{Ric}_{jk}$. Vậy $\sum_i \operatorname{Ric}_{ij;i} - \partial_j \operatorname{scal} + \sum_k \operatorname{Ric}_{jk;k} = 0$. Hai tổng này bằng nhau, và mỗi tổng là thành phần thứ $j$ của $\operatorname{div} \operatorname{Ric}$.
:::

Với $n \ge 3$, thừa số $\lambda$ là hằng ngay cả khi bạn chỉ yêu cầu nó là một hàm. Đây là **định lý Schur về độ cong**.

::: theorem thm:rcur-schur (Định lý Schur)
Cho $M$ liên thông với $n \ge 3$.

1. Nếu $\operatorname{Ric} = \lambda g$ với một hàm $\lambda \colon M \to \mathbb{R}$, thì $\lambda$ là hằng, và $g$ là một mêtric Einstein.
2. Nếu tại mỗi điểm, mọi mặt phẳng có cùng độ cong thiết diện $k(p)$, thì $k$ là hằng.
:::

::: proof
Với 1, hãy lấy vết: $\operatorname{scal} = n\lambda$. Vì $\nabla g = 0$ nên ta có $(\operatorname{div}(\lambda g))(Z) = \sum_i (e_i \lambda) \langle e_i, Z \rangle = d\lambda(Z)$. Vậy @thm:rcur-bianchi trở thành $d\lambda = \frac{n}{2} \, d\lambda$. Với $n \ne 2$, điều này cho $d\lambda = 0$, và trên một đa tạp liên thông, $\lambda$ là hằng.

Với 2, @cor:rcur-constant cho $\operatorname{Ric} = (n-1) k \, g$. Theo 1, hàm $(n-1)k$ là hằng.
:::

Cả hai điều kiện đều cần thiết. Với $n = 2$, giả thiết của 2 là rỗng. Trên hai mặt cầu rời nhau có bán kính khác nhau, $k$ không phải là hằng.

## Toán tử độ cong

Theo các tính đối xứng 1 và 3, có đúng một ánh xạ tuyến tính $\hat{R} \colon \Lambda^2 T_pM \to \Lambda^2 T_pM$ với
$$ \langle \hat{R}(x \wedge y), z \wedge w \rangle = R(x, y, w, z) , \qquad \langle x \wedge y, z \wedge w \rangle = \langle x, z \rangle \langle y, w \rangle - \langle x, w \rangle \langle y, z \rangle . $$ {#eq:rcur-operator}
Đây là **toán tử độ cong**. Nó đối xứng, nên có một cơ sở trực chuẩn gồm các vectơ riêng của nó. Với $x, y$ trực chuẩn, ta có $K(x, y) = \langle \hat{R}(x \wedge y), x \wedge y \rangle$. Vậy các độ cong thiết diện tại $p$ nằm giữa giá trị riêng nhỏ nhất và giá trị riêng lớn nhất của $\hat{R}$. Với độ cong hằng, $\hat{R} = k \cdot 1$. Trong $S^2 \times S^2$, các giá trị riêng là $1, 1, 0, 0, 0, 0$. Với $n \ge 4$, không phải mọi phần tử đơn vị của $\Lambda^2 T_pM$ đều là một tích $x \wedge y$, nên các độ cong thiết diện không nhất thiết đạt tới hai giá trị riêng ở hai đầu.

## Ba phần của tensor

Độ cong $\operatorname{Ric}$ biết được bao nhiêu về $R$? Với các dạng song tuyến tính đối xứng $h, k$ trên $V$, đặt
$$ (h \odot k)(x, y, z, w) = h(x, w) k(y, z) + h(y, z) k(x, w) - h(x, z) k(y, w) - h(y, w) k(x, z) . $$ {#eq:rcur-odot}
Dạng này thuộc $\mathcal{R}(V)$. Độ cong hằng $c$ nghĩa là $R = \frac{c}{2} \, g \odot g$.

::: proposition prop:rcur-decomposition (Phần vô hướng, phần Ricci và phần Weyl)
Cho $n \ge 3$. Có đúng một dạng đối xứng $P$ và một $W \in \mathcal{R}(T_pM)$ có dạng Ricci bằng $0$, với
$$ R = P \odot g + W , \qquad P = \frac{1}{n-2} \Big( \operatorname{Ric} - \frac{\operatorname{scal}}{2(n-1)} \, g \Big) . $$ {#eq:rcur-decomposition}
Các dạng $W$ thuộc loại này tạo thành một không gian có số chiều $\frac{1}{12} n(n+1)(n+2)(n-3)$. Số chiều này là $0$ với $n = 3$ và $10$ với $n = 4$.
:::

::: proof
Gọi $\operatorname{Ric}(T)$ là dạng Ricci của $T \in \mathcal{R}(T_pM)$. Với $h$ đối xứng, đặt $x = w = e_i$ trong $h \odot g$ rồi lấy tổng. Ta được
$$ \operatorname{Ric}(h \odot g) = (\operatorname{tr} h) \, g + n h - h - h = (\operatorname{tr} h) \, g + (n-2) h . $$ {#eq:rcur-ricci-odot}
Nếu dạng này bằng $0$, thì vết $(2n - 2) \operatorname{tr} h$ của nó bằng $0$, nên $\operatorname{tr} h = 0$ và $h = 0$ với $n \ge 3$. Do đó $h \mapsto \operatorname{Ric}(h \odot g)$ là một ánh xạ tuyến tính đơn ánh từ không gian các dạng đối xứng vào chính nó, và nó là song ánh. Vậy có đúng một $P$ với $\operatorname{Ric}(P \odot g) = \operatorname{Ric}$, và khi đó $W = R - P \odot g$. Dạng $P$ đã cho có $\operatorname{tr} P = \frac{\operatorname{scal}}{2(n-1)}$, và @eq:rcur-ricci-odot xác nhận điều này.

Vì vậy ánh xạ $\operatorname{Ric}$ từ $\mathcal{R}(T_pM)$ đến không gian các dạng đối xứng là toàn ánh. Hạt nhân của nó có số chiều $\frac{1}{12} n^2(n^2 - 1) - \frac{1}{2} n(n+1) = \frac{1}{12} n(n+1)(n^2 - n - 6)$, và $n^2 - n - 6 = (n+2)(n-3)$.
:::

Phần $W$ là **tensor độ cong Weyl**. Ta có thể tách $P$ thêm một lần nữa, thành một bội của $g$ và một dạng có vết $0$. Với $\operatorname{Ric}_0 = \operatorname{Ric} - \frac{\operatorname{scal}}{n} \, g$,
$$ R = \frac{\operatorname{scal}}{2n(n-1)} \, g \odot g + \frac{1}{n-2} \operatorname{Ric}_0 \odot \, g + W . $$ {#eq:rcur-three-parts}
Một mêtric là mêtric Einstein khi và chỉ khi phần thứ hai bằng $0$ và $\operatorname{scal}$ là hằng. Với $n = 3$ ta có $W = 0$, nên $\operatorname{Ric}$ xác định $R$. Với $n \ge 4$ thì không: $S^2 \times S^2$ và một mặt cầu có bán kính thích hợp đều có $\operatorname{Ric} = g$. Mục 4.7 cho thấy phép đổi $g \mapsto e^{2u} g$ chỉ nhân $W$ với $e^{2u}$.

::: check chk:rcur-ricci
1. Tính $\operatorname{Ric}$ và $\operatorname{scal}$ của $S^2 \times \mathbb{R}$. Đây có phải là mêtric Einstein không?
2. Một mặt cầu $S^4(r)$ với $\operatorname{Ric} = g$ có bán kính bằng bao nhiêu?
3. Chứng minh của @thm:rcur-schur dùng $n \ne 2$ ở đâu?
:::
