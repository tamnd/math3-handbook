---
title: Định lý tâm hóa tử kép
source: content/A6-modules/13-central-simple-algebras/04-csa-centralizer.md
source_hash: "839c8022"
translator: agent
reviewed_by: ""
---

A3 định nghĩa [[centralizer|tâm hóa tử]] của một phần tử trong một nhóm, phục vụ phương trình lớp (@thm:act-class-equation). Cùng ý tưởng đó cho các đại số con đo cách một đại số con nằm bên trong một đại số đơn tâm.

## Tâm hóa tử

::: definition def:csa-centralizer (Tâm hóa tử của đại số con)
Cho $B$ là một đại số con của một đại số $A$. **Tâm hóa tử của đại số con** $B$ trong $A$ là
$$ C_A(B) = \{ x \in A : xb = bx \text{ với mọi } b \in B \} . $$
:::

::: lean def:csa-centralizer
:::

Tập $C_A(B)$ là một đại số con của $A$. Ngoài ra $C_A(A)$ là tâm của $A$, $C_A(k) = A$, và $B \subseteq B'$ cho $C_A(B') \subseteq C_A(B)$. Mỗi đại số con nằm trong tâm hóa tử của tâm hóa tử của nó: $B \subseteq C_A(C_A(B))$. Nếu $B$ giao hoán thì $B \subseteq C_A(B)$.

**Số phức trong các quaternion.** Đặt $\mathbb{C} = \mathbb{R} + \mathbb{R}i$ trong $\mathbb{H}$. Chứng minh của @prop:csa-quaternion-simple cho $ix - xi = 2x_2\, ij - 2x_3\, j$ với $a = -1$. Vậy $x$ giao hoán với $i$ đúng khi $x_2 = x_3 = 0$, và $C_{\mathbb{H}}(\mathbb{C}) = \mathbb{C}$. Ở đây $\dim \mathbb{C} \cdot \dim C_{\mathbb{H}}(\mathbb{C}) = 2 \cdot 2 = \dim \mathbb{H}$.

**Số phức trong $M_2(\mathbb{R})$.** Các ma trận $\begin{bmatrix} a & -b \\ b & a \end{bmatrix}$ tạo thành một trường con $K \cong \mathbb{C}$ của $M_2(\mathbb{R})$. Một ma trận $\begin{bmatrix} p & q \\ r & s \end{bmatrix}$ giao hoán với $\begin{bmatrix} 0 & -1 \\ 1 & 0 \end{bmatrix}$ đúng khi $s = p$ và $q = -r$. Vậy $C(K) = K$, và lại có $2 \cdot 2 = 4$.

## Định lý

::: lemma lem:csa-centralizer-tensor (Tâm hóa tử trong một tích tensor) {lean="none: chứng minh cần một cơ sở của nhân tử trường và một lập luận theo tọa độ trong tích tensor, một lập luận dài mà Lean chưa có"}
Cho $B$ là một đại số con của $A$, và cho $E$ là một đại số. Trong $A \otimes E$,
$$ C_{A \otimes E}(B \otimes 1) = C_A(B) \otimes E . $$
:::

::: proof
Vế phải nằm trong vế trái. Cho $z = \sum_t a_t \otimes e_t$ giao hoán với $B \otimes 1$, trong đó các $e_t$ độc lập tuyến tính. Với $b \in B$, $0 = \sum_t (ba_t - a_tb) \otimes e_t$, nên mỗi $ba_t = a_tb$ theo @thm:tnsm-free. Vậy mỗi $a_t \in C_A(B)$.
:::

::: theorem thm:csa-double-centralizer (Định lý tâm hóa tử kép) {lean="none: định lý tâm hóa tử kép không có trong Mathlib"}
Cho $A$ là đại số đơn tâm trên $k$, cho $B$ là một đại số con đơn của $A$, và đặt $C = C_A(B)$.

1. $C$ đơn, và $\dim_k B \cdot \dim_k C = \dim_k A$.
2. $C_A(C) = B$, và tâm của $C$ là tâm của $B$.
3. Nếu $B$ là đại số đơn tâm thì $C$ là đại số đơn tâm, và $b \otimes c \mapsto bc$ là một đẳng cấu $B \otimes C \cong A$.
:::

Ta gọi đó là **định lý tâm hóa tử kép**. @fig:csa-centralizer minh họa nó cho một trường con.

::: proof
Đặt $m = \dim B$ và $E = \operatorname{End}_k(B) \cong M_m(k)$. Đại số $A \otimes E$ là đại số đơn tâm theo @thm:csa-tensor. Với $b \in B$, gọi $\lambda_b \in E$ là ánh xạ $x \mapsto bx$. Các ánh xạ $f(b) = b \otimes 1$ và $g(b) = 1 \otimes \lambda_b$ là các đồng cấu $B \to A \otimes E$. Theo @thm:csa-skolem-noether, $g(b) = uf(b)u^{-1}$ với một phần tử khả nghịch $u$. Khi đó phép liên hợp bởi $u$ ánh xạ tâm hóa tử của $f(B)$ lên tâm hóa tử của $g(B)$.

Tâm hóa tử của $f(B)$ là $C \otimes E$ theo @lem:csa-centralizer-tensor. Một ánh xạ $\varphi \in E$ giao hoán với mọi $\lambda_b$ đúng khi $\varphi(bx) = b\varphi(x)$, tức là khi $\varphi(x) = x\varphi(1)$. Vậy $C_E(\lambda_B)$ là tập các ánh xạ $x \mapsto xc$ với $c \in B$, một đại số đẳng cấu với $B^{\mathrm{op}}$. Theo @lem:csa-centralizer-tensor với hai nhân tử đổi chỗ, tâm hóa tử của $g(B)$ là $A \otimes C_E(\lambda_B)$. Vậy
$$ C \otimes E \cong A \otimes B^{\mathrm{op}} . $$
So sánh số chiều ta được $\dim C \cdot m^2 = \dim A \cdot m$, đó là phần 1 về số chiều. Vế phải đơn theo @thm:csa-tensor. Một iđêan $I$ của $C$ cho iđêan $I \otimes E$ của $C \otimes E$, nên $C$ đơn.

Với phần 2, $B \subseteq C_A(C)$. Phần 1 áp dụng cho đại số con đơn $C$ cho $\dim C \cdot \dim C_A(C) = \dim A$. Vậy $\dim C_A(C) = \dim B$, và $C_A(C) = B$. Tâm của $C$ là $C \cap C_A(C) = C \cap B$, và tâm của $B$ là $B \cap C_A(B) = B \cap C$.

Với phần 3, tâm của $C$ bây giờ là $k$. Theo @lem:csa-commuting, $b \otimes c \mapsto bc$ là một đồng cấu $B \otimes C \to A$. Miền xác định của nó đơn theo @thm:csa-tensor, nên nó là đơn ánh. Theo phần 1, cả hai vế có số chiều $\dim A$.
:::

## Trường con tối đại

Một trường con của $A$ là một đại số con đồng thời là một trường. Nó chứa $k$, vì nó là một đại số con.

::: proposition prop:csa-maximal-subfield (Trường con tối đại) {lean="none: chứng minh dựa vào định lý tâm hóa tử kép, mà Lean chưa có"}
Cho $A$ là đại số đơn tâm trên $k$ có bậc $n$, và cho $K$ là một trường con của $A$. Khi đó $[K : k] \leq n$, với dấu bằng đúng khi $C_A(K) = K$. Nếu $A = D$ là một đại số chia thì $K$ là một trường con tối đại của $D$ (một trường con không nằm trong trường con nào lớn hơn) đúng khi $[K : k] = n$.
:::

::: proof
Trường $K$ đơn và giao hoán, nên $K \subseteq C_A(K)$. Theo @thm:csa-double-centralizer, $[K : k] \cdot \dim C_A(K) = n^2$. Vì $[K : k] \leq \dim C_A(K)$, ta được $[K : k]^2 \leq n^2$, với dấu bằng đúng khi $K = C_A(K)$.

Cho $A = D$, và cho $K$ là một trường con tối đại. Với $x \in C_D(K)$, vành $K[x]$ giao hoán, không có ước của không, và hữu hạn chiều trên $k$. Như trong chứng minh của @cor:artw-closed, nó là một trường. Vậy $K[x] = K$ và $x \in K$. Do đó $C_D(K) = K$, và $[K : k] = n$. Ngược lại, nếu $[K : k] = n$ thì một trường con $L \supseteq K$ có $n \leq [L : k] \leq n$, nên $L = K$.
:::

Vậy $k \subset K \subset D$ có số chiều $1$, $n$ và $n^2$ trên $k$, như trong @fig:csa-centralizer.

::: figure fig:csa-centralizer {fig=a6-csa-centralizer width=0.9}
Bên trái: một trường con tối đại $K$ của một đại số chia tâm $D$ có bậc $n$, với $C_D(K) = K$ và các số chiều $1$, $n$, $n^2$ trên $k$. Bên phải: trường hợp $\mathbb{R} \subset \mathbb{C} \subset \mathbb{H}$, với các số chiều $1$, $2$, $4$, và $C_{\mathbb{H}}(\mathbb{C}) = \mathbb{C}$.
:::

**Các trường con của quaternion.** Cho $w \in P$ với $N(w) = 1$. Khi đó $w^2 = -1$, nên $\mathbb{R} + \mathbb{R}w \cong \mathbb{C}$ là một trường con. Một trường con $K \neq \mathbb{R}$ có bậc $2$ theo @prop:csa-maximal-subfield, và nó chứa một phần tử $x_0 + v$ nào đó với $0 \neq v \in P$. Vậy $K = \mathbb{R} + \mathbb{R}w$ với $w = \pm v/\sqrt{N(v)}$. Do đó các trường con của $\mathbb{H}$ đẳng cấu với $\mathbb{C}$ tương ứng với các đường thẳng qua $0$ trong $P = \mathbb{R}^3$ (@fig:csa-maximal-subfields). Theo @prop:csa-rotations, phép quay mang một đường thẳng tới một đường thẳng khác là một phép liên hợp, nên mọi trường con này liên hợp với nhau trong $\mathbb{H}$.

::: figure fig:csa-maximal-subfields {fig=a6-csa-maximal-subfields width=0.7}
Các trường con tối đại của $\mathbb{H}$. Mỗi cặp $\pm w$ gồm hai điểm đối nhau trên mặt cầu đơn vị của các quaternion thuần ảo cho trường con $\mathbb{R} + \mathbb{R}w \cong \mathbb{C}$. Ba đường thẳng được vẽ là các trường con qua $i$, qua $j$, và qua $\frac{1}{\sqrt 3}(i + j + ij)$.
:::

::: check chk:csa-centralizer
1. Tìm tâm hóa tử của đại số các ma trận chéo trong $M_3(\mathbb{Q})$. Đại số này có đơn không?
2. Một đại số chia tâm có số chiều $9$ trên $k$. Một trường con tối đại của nó có bậc bao nhiêu?
3. Tìm tâm hóa tử của $j$ trong $\mathbb{H}$.
:::
