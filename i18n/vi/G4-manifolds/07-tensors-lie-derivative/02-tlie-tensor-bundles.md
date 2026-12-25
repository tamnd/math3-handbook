---
title: Các phân thớ tensor
source: content/G4-manifolds/07-tensors-lie-derivative/02-tlie-tensor-bundles.md
source_hash: "ca7127b1"
translator: agent
reviewed_by: ""
---

Một đối vectơ nhận một vectơ tiếp xúc và trả về một số, một cách tuyến tính. Một tích trong nhận hai vectơ, và nó tuyến tính theo từng vectơ. Mục này gom các hàm của $k$ vectơ tuyến tính theo từng vectơ thành các phân thớ vectơ trên $M$, và định nghĩa các trường tensor là các lát cắt của chúng.

## Tensor hiệp biến trên một không gian vectơ

Cho $V$ là một không gian vectơ thực có số chiều $n$. Một **tensor hiệp biến** cấp $k$ trên $V$, hay một $k$-tensor hiệp biến, là một hàm [[multilinear-map|đa tuyến tính]] $A \colon V^k \to \mathbb{R}$ (@def:wedge-multilinear). Các $k$-tensor hiệp biến trên $V$ tạo thành một không gian vectơ $T^k(V^*)$. Một $1$-tensor là một đối vectơ, nên $T^1(V^*) = V^*$, và một $2$-tensor là một [[bilinear-form|dạng song tuyến tính]] (@def:form-bilinear). Ta đặt $T^0(V^*) = \mathbb{R}$.

Tích tensor của $A \in T^k(V^*)$ và $B \in T^l(V^*)$ là $(k + l)$-tensor
$$ (A \otimes B)(v_1, \dots, v_{k + l}) = A(v_1, \dots, v_k) \, B(v_{k + 1}, \dots, v_{k + l}) . $$
Nó song tuyến tính theo $(A, B)$ và có tính kết hợp. Cho $e_1, \dots, e_n$ là một cơ sở của $V$ với cơ sở đối ngẫu $\varepsilon^1, \dots, \varepsilon^n$. Một $k$-tensor $A$ được xác định bởi các thành phần $A_{i_1 \dots i_k} = A(e_{i_1}, \dots, e_{i_k})$ của nó, vì $A$ đa tuyến tính, và
$$ A = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, \varepsilon^{i_1} \otimes \dots \otimes \varepsilon^{i_k} . $$ {#eq:tlie-tensor-basis}
Hai vế nhận cùng một giá trị trên mỗi bộ $(e_{j_1}, \dots, e_{j_k})$ các vectơ cơ sở, vì $\varepsilon^i(e_j) = \delta^i_j$. Vậy $n^k$ tensor $\varepsilon^{i_1} \otimes \dots \otimes \varepsilon^{i_k}$ sinh ra $T^k(V^*)$. Các giá trị của chúng trên các bộ vectơ cơ sở cho thấy chúng độc lập tuyến tính, nên chúng là một cơ sở, và $\dim T^k(V^*) = n^k$. Theo @thm:tp-basis, $T^k(V^*)$ là [[tensor-product|tích tensor]] $V^* \otimes \dots \otimes V^*$ với $k$ nhân tử.

Một $k$-tensor là đối xứng khi nó không đổi nếu ta đổi chỗ hai đối số bất kỳ của nó. Với $k = 2$, ma trận của $A$ trong cơ sở (@def:form-matrix) là ma trận $(A_{ij})$, và $A$ đối xứng đúng khi ma trận này đối xứng. Tích đối xứng của hai đối vectơ là tensor đối xứng
$$ \alpha \beta = \tfrac{1}{2} (\alpha \otimes \beta + \beta \otimes \alpha) , \qquad \alpha^2 = \alpha\alpha = \alpha \otimes \alpha . $$ {#eq:tlie-symmetric-product}
Một $2$-tensor đối xứng có dạng $A = \sum_{i, j} A_{ij} \, \varepsilon^i \varepsilon^j$, và các tích $\varepsilon^i \varepsilon^j$ với $i \le j$ là một cơ sở của không gian các $2$-tensor đối xứng, không gian này có số chiều $n(n + 1)/2$. Trong ký hiệu này, tích vô hướng của $\mathbb{R}^2$ là $dx^2 + dy^2$, và dạng cơ bản thứ nhất $E \, du^2 + 2F \, du \, dv + G \, dv^2$ của G3 là một $2$-tensor đối xứng tại mỗi điểm.

Khi cơ sở đổi thành $\tilde{e}_j = \sum_i P^i_j e_i$, các thành phần đổi thành
$$ \tilde{A}_{j_1 \dots j_k} = A(\tilde{e}_{j_1}, \dots, \tilde{e}_{j_k}) = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, P^{i_1}_{j_1} \cdots P^{i_k}_{j_k} , $$ {#eq:tlie-tensor-change}
theo tính đa tuyến tính. Với $k = 2$, đây là $\tilde{A} = P^{\mathsf T} A P$, quy tắc cho ma trận của một dạng song tuyến tính.

## Các phân thớ tensor

Cho $M$ là một $n$-đa tạp trơn. Áp dụng phép dựng trên cho mỗi không gian tiếp xúc. **Phân thớ tensor** của các $k$-tensor hiệp biến trên $M$ là
$$ T^k T^*M = \bigsqcup_{p \in M} T^k(T_p^*M) , $$
với phép chiếu gửi một tensor trên $T_pM$ về $p$. Một bản đồ $(U, (x^i))$ cho cơ sở $\partial/\partial x^i|_p$ của $T_pM$, và do đó cho các thành phần của mỗi tensor tại $p$. Bản đồ tự nhiên của nó gửi một tensor $A$ tại $p$ tới $(x^1(p), \dots, x^n(p))$ và $n^k$ thành phần $A_{i_1 \dots i_k}$. Mệnh đề sau là @eq:tlie-tensor-change cho các cơ sở của hai bản đồ.

::: proposition prop:tlie-change-of-components (Đổi thành phần) {lean="none: thư viện này chưa phát biểu kết quả này"}
Cho $(U, (x^i))$ và $(\tilde{U}, (\tilde{x}^j))$ là các bản đồ của $M$, và cho $A$ là một $k$-tensor hiệp biến tại $p \in U \cap \tilde{U}$. Các thành phần của nó trong hai bản đồ liên hệ với nhau bởi
$$ \tilde{A}_{j_1 \dots j_k} = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, \frac{\partial x^{i_1}}{\partial \tilde{x}^{j_1}}(p) \cdots \frac{\partial x^{i_k}}{\partial \tilde{x}^{j_k}}(p) . $$ {#eq:tlie-change-of-components}
Với $k = 2$, công thức này có dạng $\tilde{A} = J^{\mathsf T} A J$, trong đó $J$ là ma trận có các phần tử $J^i_j = \partial x^i/\partial \tilde{x}^j(p)$.
:::

::: proof
Theo @prop:tgt-change-of-coordinates với vai trò của hai bản đồ đổi cho nhau, $\partial/\partial \tilde{x}^j|_p = \sum_i (\partial x^i/\partial \tilde{x}^j)(p) \, \partial/\partial x^i|_p$. Vậy ma trận $P$ của @eq:tlie-tensor-change có các phần tử $P^i_j = \partial x^i/\partial \tilde{x}^j(p)$, chính là $J$.
:::

Với $k = 1$, đây là quy tắc @eq:tgt-covector-change cho các đối vectơ, đọc theo chiều ngược lại. Các phần tử của $J$ là các hàm trơn theo $p$, và $J$ khả nghịch, với nghịch đảo $(\partial \tilde{x}^j/\partial x^i)$. Vậy phép đổi thành phần là một họ trơn các ánh xạ tuyến tính khả nghịch của $\mathbb{R}^{n^k}$: nó là lũy thừa tensor $(J^{\mathsf T}) \otimes \dots \otimes (J^{\mathsf T})$ của hàm chuyển của $T^*M$. Các ánh xạ này thỏa điều kiện đối chu trình, nên theo @thm:vbd-cocycle và @sec:vbd-constructions, $T^kT^*M$ là một phân thớ vectơ hạng $n^k$, tức lũy thừa tensor $T^*M \otimes \dots \otimes T^*M$. Các tensor đối xứng tạo thành một phân thớ con, vì phép đổi thành phần giữ nguyên tính đối xứng. Hạng của nó là $\binom{n + k - 1}{k}$, tức là $n(n + 1)/2$ khi $k = 2$.

::: definition def:tlie-tensor-field (Trường tensor)
Một **trường tensor** hiệp biến cấp $k$ trên $M$ là một lát cắt $A$ của $T^kT^*M$: nó gán cho mỗi điểm $p$ một $k$-tensor $A_p$ trên $T_pM$. Nó trơn khi nó trơn như một ánh xạ $M \to T^kT^*M$, và đối xứng khi mỗi $A_p$ đối xứng.
:::

::: lean def:tlie-tensor-field
:::

Trong một bản đồ, một trường tensor có dạng
$$ A = \sum_{i_1, \dots, i_k} A_{i_1 \dots i_k} \, dx^{i_1} \otimes \dots \otimes dx^{i_k} , \qquad A_{i_1 \dots i_k} = A\Big( \frac{\partial}{\partial x^{i_1}}, \dots, \frac{\partial}{\partial x^{i_k}} \Big) , $$ {#eq:tlie-tensor-components}
và $A$ trơn đúng khi các hàm thành phần trơn trong mỗi bản đồ của một tập bản đồ. Một trường $1$-tensor là một trường đối vectơ, và một trường $0$-tensor là một hàm.

Một trường tensor và $k$ trường vectơ cho một hàm $A(X_1, \dots, X_k)$, có giá trị $A_p(X_{1,p}, \dots, X_{k,p})$ tại $p$. Nếu $A$ và các $X_i$ trơn thì hàm này trơn, vì trong một bản đồ nó bằng $\sum A_{i_1 \dots i_k} X_1^{i_1} \cdots X_k^{i_k}$. Ngược lại, nếu $A(X_1, \dots, X_k)$ trơn với mọi trường trơn $X_i$ thì $A$ trơn. Để thấy điều này gần một điểm $p$ của một bản đồ, cho $\psi$ là một hàm bướu bằng $1$ gần $p$ và có giá nằm trong bản đồ (@prop:pou-cutoff). Các trường $\psi \, \partial/\partial x^i$ mở rộng bằng $0$ thành các trường trơn trên $M$, và gần $p$, hàm $A(\psi \, \partial/\partial x^{i_1}, \dots)$ là thành phần $A_{i_1 \dots i_k}$.

Hàm $A(X_1, \dots, X_k)$ tuyến tính trên $C^\infty(M)$ theo từng trường: $A(\dots, fX_i, \dots) = f A(\dots, X_i, \dots)$, vì giá trị tại $p$ chỉ phụ thuộc vào các vectơ tại $p$. Móc Lie không qua được phép thử này, vì $[X, fY] = f[X, Y] + (Xf) Y$ theo quy tắc Leibniz. Vậy ánh xạ $(X, Y) \mapsto \omega([X, Y])$ không phải là một trường tensor, trừ khi $\omega = 0$.

## Kéo lùi các trường tensor

Cho $F \colon M \to N$ là một ánh xạ trơn, và cho $A$ là một trường $k$-tensor hiệp biến trên $N$. Kéo lùi của nó là trường tensor trên $M$ với
$$ (F^*A)_p(v_1, \dots, v_k) = A_{F(p)}\big( dF_p(v_1), \dots, dF_p(v_k) \big) . $$ {#eq:tlie-pullback-tensor}
Với $k = 1$, đây là @eq:tlie-pullback-covector. Định nghĩa cho $F^*(A \otimes B) = F^*A \otimes F^*B$ và $F^*(hA) = (h \circ F) \, F^*A$. Cùng với @eq:tlie-pullback-rules, kéo lùi trong tọa độ là một phép thế: thay $y^j$ bằng $F^j(\mathbf{x})$ và mỗi $dy^j$ bằng $\sum_i (\partial F^j/\partial x^i) \, dx^i$, rồi nhân ra. Vậy $F^*A$ trơn khi $A$ trơn. Với $k = 2$, ma trận của $F^*A$ là $DF^{\mathsf T} \, (A \circ F) \, DF$, và đây chính là @prop:tlie-change-of-components khi $F$ là một phép đổi bản đồ.

::: example ex:tlie-polar-metric (Mặt phẳng trong tọa độ cực)
Cho $g = dx^2 + dy^2$ trên $\mathbb{R}^2$, và cho $P(r, t) = (r\cos t, r\sin t)$ như trong @ex:tlie-polar-pullback. Với $dx = \cos t \, dr - r\sin t \, dt$ và $dy = \sin t \, dr + r\cos t \, dt$, các số hạng chứa $dr \, dt$ triệt tiêu nhau, và
$$ P^*g = (\cos t \, dr - r\sin t \, dt)^2 + (\sin t \, dr + r\cos t \, dt)^2 = dr^2 + r^2 \, dt^2 . $$ {#eq:tlie-polar-metric}
Ma trận là $\operatorname{diag}(1, r^2)$, tức là $J^{\mathsf T} J$ với ma trận $J = DP$ có các cột $(\cos t, \sin t)$ và $(-r\sin t, r\cos t)$.
:::

::: check chk:tlie-tensor-bundles
1. Số chiều của $T^3(V^*)$ là bao nhiêu khi $\dim V = 2$? Số chiều của không gian các $2$-tensor đối xứng trên $\mathbb{R}^3$ là bao nhiêu?
2. $dx \otimes dy$ có đối xứng không? Hãy viết nó thành tổng của một tensor đối xứng và một tensor đổi dấu khi đổi chỗ các đối số của nó.
3. Cho $c(s) = (\cos s, \sin s)$ từ $\mathbb{R}$ vào $\mathbb{R}^2$. Tính $c^*(dx^2 + dy^2)$ và $c^*(x \, dx + y \, dy)$.
:::
