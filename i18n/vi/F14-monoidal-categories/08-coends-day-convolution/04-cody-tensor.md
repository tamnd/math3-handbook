---
title: Tích tensor của các hàm tử
source: content/F14-monoidal-categories/08-coends-day-convolution/04-cody-tensor.md
source_hash: "c79a9094"
translator: agent
reviewed_by: ""
---

Một môđun phải và một môđun trái có một tích tensor. Một tiền bó và một hàm tử có tích tensor không?

## Định nghĩa và ví dụ

::: definition def:cody-tensor (Tích tensor của các hàm tử)
Cho $\mathcal{C}$ là một phạm trù nhỏ, $W \colon \mathcal{C}^{\mathrm{op}} \to \mathsf{Set}$ là một tiền bó và $F \colon \mathcal{C} \to \mathcal{E}$ là một hàm tử tới một phạm trù đối đầy đủ. **Tích tensor của các hàm tử** $W$ và $F$ là vật
$$ W \otimes_{\mathcal{C}} F = \int^c W(c) \cdot F(c) \quad \text{của } \mathcal{E} . $$ {#eq:cody-tensor}
:::

Với $\mathcal{E} = \mathsf{Set}$ ta ký hiệu $w \otimes x$ là lớp của cặp $(w, x)$. Khi đó @eq:cody-functor-gluing là quy tắc $w f \otimes x = w \otimes f x$.

::: example ex:cody-tensors (Năm tích tensor)
1. Với $\mathcal{C} = \mathsf{B}G$ và $\mathcal{E} = \mathsf{Set}$, đó là tập $X \times_G Y$. @fig:cody-gluing cho thấy $1 \otimes a = 2 \otimes b$, $1 \otimes b = 2 \otimes a$ và $3 \otimes a = 3 \otimes b$.
2. Với $W = \mathcal{C}(-, a)$ ta có $\mathcal{C}(-, a) \otimes_{\mathcal{C}} F \cong F(a)$, qua $h \otimes x \mapsto h x$ (@thm:cody-co-yoneda). Cũng như vậy, $W \otimes_{\mathcal{C}} \mathcal{C}(a, -) \cong W(a)$. Hãy so sánh với $R \otimes_R N \cong N$ và $M \otimes_R R \cong M$.
3. Với $W(c) = \{\ast\}$, quy tắc trở thành $x \sim f x$, nên $W \otimes_{\mathcal{C}} F = \operatorname{colim} F$.
4. Cho $\mathcal{C}$ có một vật với vành tự đồng cấu $R$, và thay các tập hợp bằng các nhóm abel, $\times$ bằng $\otimes_{\mathbb{Z}}$, và các hàm tử bằng các hàm tử cộng tính. Khi đó $W$ là một môđun phải, $F$ là một môđun trái, và đối mút là $M \otimes_R N$. @exr:cody-ring-tensor yêu cầu trình bày các chi tiết.
5. Với $F = \mathsf{y} \colon \mathcal{C} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ ta được $W \otimes_{\mathcal{C}} \mathsf{y} \cong W$, theo @eq:cody-co-yoneda-presheaf tại mỗi vật.
:::

::: proposition prop:cody-tensor-hom (Tensor và Hom)
Cho $\mathcal{C}$ là một phạm trù nhỏ, và cho $\mathcal{E}$ là một phạm trù đối đầy đủ và nhỏ địa phương. Với một tiền bó $W$, một hàm tử $F \colon \mathcal{C} \to \mathcal{E}$ và một vật $Z$, có một song ánh
$$ \mathcal{E}(W \otimes_{\mathcal{C}} F, Z) \cong \operatorname{Nat}\bigl( W, \mathcal{E}(F(-), Z) \bigr) , $$ {#eq:cody-tensor-hom}
tự nhiên theo $W$ và $Z$. Vậy $- \otimes_{\mathcal{C}} F$ là liên hợp trái của $Z \mapsto \mathcal{E}(F(-), Z)$, và nó bảo toàn các đối giới hạn.
:::

::: proof
Theo @prop:cody-hom và @eq:cody-copower, vế trái là $\int_c \mathcal{E}(W(c) \cdot F(c), Z) \cong \int_c \mathsf{Set}( W(c), \mathcal{E}(F(c), Z) )$. Theo @prop:kan-end-nat, mút này chính là vế phải. Mọi bước đều tự nhiên theo $W$ và $Z$. Các liên hợp trái bảo toàn các đối giới hạn (@thm:adj-preserves-limits).
:::

Theo ví dụ 2, hàm tử $- \otimes_{\mathcal{C}} F$ gửi $\mathsf{y}(a)$ tới $F(a)$. Nó là mở rộng $\operatorname{Lan}_{\mathsf{y}} F$ của @thm:kan-yoneda-extension.

## Vết xem như một đối mút

Một hàm tử hom là một hàm tử hai biến, nên nó có một đối mút. Với các không gian vectơ thì đối mút đó là gì? Một đối nêm là một họ ánh xạ $v_V$ trên các tự đồng cấu của $V$ sao cho $v_V(g \circ f) = v_{V'}(f \circ g)$ với mọi $f \colon V \to V'$ và $g \colon V' \to V$. Bạn đã biết một họ như thế: vết. Để kiểm tra bằng số, lấy
$$ f = \begin{pmatrix} 1 & 2 \\ 0 & 1 \\ 3 & 0 \end{pmatrix} \colon K^2 \to K^3 , \qquad g = \begin{pmatrix} 1 & 0 & 2 \\ 1 & 1 & 0 \end{pmatrix} \colon K^3 \to K^2 . $$
Ma trận $g f$ có đường chéo $7, 3$, và $f g$ có đường chéo $3, 1, 6$. Cả hai vết đều là $10$.

Các không gian $K^n$ với $n \ge 0$ tạo thành một phạm trù con đầy và nhỏ $\mathcal{M}$ của các không gian hữu hạn chiều, với một vật cho mỗi lớp đẳng cấu. Ta lấy đối mút trong phạm trù các không gian vectơ, nên các ánh xạ $v_V$ là tuyến tính.

::: proposition prop:cody-trace (Vết là một đối nêm phổ dụng)
Cho $K$ là một trường, và cho $T \colon \mathcal{M}^{\mathrm{op}} \times \mathcal{M} \to \mathsf{Vect}_K$ là hàm tử $T(V', V) = \operatorname{Hom}_K(V', V)$. Khi đó
$$ \int^{V} \operatorname{Hom}_K(V, V) \cong K , $$ {#eq:cody-trace}
và đối nêm phổ dụng là họ các vết $\operatorname{tr}_V \colon \operatorname{Hom}_K(V, V) \to K$.
:::

::: proof
Với $f \colon V \to V'$ và $g \in T(V', V)$ ta có $T(f, V)(g) = g \circ f$ và $T(V', f)(g) = f \circ g$. Vậy điều kiện đối nêm là
$$ v_V(g \circ f) = v_{V'}(f \circ g) . $$ {#eq:cody-trace-cowedge}
Các vết là tuyến tính và thỏa mãn điều kiện này, vì cả hai vế đều là $\sum_{i, j} g_{ij} f_{ji}$.

Cho $v_V \colon \operatorname{Hom}_K(V, V) \to Z$ là các ánh xạ tuyến tính thỏa @eq:cody-trace-cowedge. Một ánh xạ tuyến tính $u \colon K \to Z$ sao cho $u \circ \operatorname{tr}_V = v_V$ với mọi $V$ phải thỏa mãn $u(1) = v_K(1)$, vì $\operatorname{tr}_K$ là ánh xạ đồng nhất của $K$. Vậy $u$ là duy nhất. Đặt $z = v_K(1)$ và $u(t) = t z$. Ta phải chứng minh $v_V(h) = \operatorname{tr}(h) z$ với $V = K^n$. Cả hai vế đều tuyến tính theo $h$, nên chỉ cần xét $h$ là ma trận đơn vị cơ sở $E_{ij}$.

Nó phân tích qua $K$: ta có $E_{ij} = \iota_i \circ \pi_j$, với $\iota_i \colon K \to K^n$, $t \mapsto t e_i$, và $\pi_j \colon K^n \to K$ là tọa độ thứ $j$. Theo @eq:cody-trace-cowedge,
$$ v_V(E_{ij}) = v_V(\iota_i \circ \pi_j) = v_K(\pi_j \circ \iota_i) = v_K(\delta_{ij}) = \delta_{ij} \, z = \operatorname{tr}(E_{ij}) \, z . $$
Với $n = 0$ không có gì phải chứng minh, vì $\operatorname{Hom}_K(0, 0) = 0$.
:::

Với một $n$ cố định, hãy so sánh với @prop:dual-trace-unique. Trong $\mathsf{Set}$, họ các vết không phải là một đối nêm phổ dụng của cùng hàm tử đó. Các ánh xạ $h \mapsto \det(1 + h)$ cũng thỏa mãn @eq:cody-trace-cowedge: ma trận khối với các hàng $(1, -f)$ và $(g, 1)$ có định thức bằng $\det(1 + g f)$ và cũng bằng $\det(1 + f g)$, tùy ta khử khối này hay khối kia. Nhưng $h = 0$ và $h = \operatorname{diag}(1, -1)$ có vết $0$, còn giá trị của ánh xạ này tại đó là $1$ và $0$. Vậy các ánh xạ này không phân tích qua vết.

::: check chk:cody-tensor
1. Cho $\mathcal{C}$ là phạm trù có một mũi tên $f \colon 0 \to 1$. Với các tập hợp, mô tả $W \otimes_{\mathcal{C}} F$ dưới dạng một tập thương của $W(0) \times F(0) \amalg W(1) \times F(1)$.
2. Tính $\operatorname{tr}(gf)$ và $\operatorname{tr}(fg)$ với $f = (1, 2)^{\top} \colon K \to K^2$ và $g = (3, 4) \colon K^2 \to K$.
3. Chỗ nào trong chứng minh của @prop:cody-trace dùng việc $v_V$ là tuyến tính?
:::
