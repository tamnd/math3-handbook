---
title: Trường phân rã
source: content/A6-modules/13-central-simple-algebras/07-csa-splitting.md
source_hash: "a0ab17e5"
translator: agent
reviewed_by: ""
---

Trên một bao đóng đại số, mọi đại số đơn tâm đều trở thành một vành ma trận (@prop:csa-dimension-square). Một trường nhỏ hơn thường cũng làm được điều đó. Mục này tìm các trường như vậy cho $\mathbb{H}$ và cho mỗi đại số chia tâm.

## Định nghĩa

::: definition def:csa-splitting-field (Trường phân rã của đại số)
Cho $A$ là một đại số đơn tâm trên $k$ có bậc $n$. Một trường $K \supseteq k$ phân rã $A$ khi $A \otimes K \cong M_n(K)$ như các đại số trên $K$. Một trường như vậy là một **trường phân rã của đại số** $A$.
:::

::: lean def:csa-splitting-field
:::

Một bao đóng đại số $\bar k$ phân rã mọi $A$, theo @prop:csa-dimension-square. Trường $k$ phân rã $A$ khi và chỉ khi $A \cong M_n(k)$, tức là khi $[A] = 1$ trong $\operatorname{Br}(k)$. Nếu $K$ phân rã $A$ và $L \supseteq K$ là một trường lớn hơn, thì $L$ phân rã $A$, vì $A \otimes_k L \cong (A \otimes_k K) \otimes_K L \cong M_n(K) \otimes_K L \cong M_n(L)$.

## Các quaternion trên các số phức

Trong tiểu mục này $\mathrm{i}$ ký hiệu số phức với $\mathrm{i}^2 = -1$, còn $i$, $j$ là các quaternion.

::: proposition prop:csa-h-tensor-c (Các quaternion trên các số phức) {lean="none: đẳng cấu cần các ma trận phức cụ thể và một phép đếm số chiều, một phép tính dài mà Lean chưa có"}
Cho
$$ I = \begin{bmatrix} \mathrm{i} & 0 \\ 0 & -\mathrm{i} \end{bmatrix}, \qquad J = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}, \qquad IJ = \begin{bmatrix} 0 & \mathrm{i} \\ \mathrm{i} & 0 \end{bmatrix} . $$
Có một đẳng cấu $\mathbb{C}$-đại số $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \to M_2(\mathbb{C})$ với $i \otimes 1 \mapsto I$, $j \otimes 1 \mapsto J$ và $1 \otimes z \mapsto z \cdot 1$. Vậy $\mathbb{C}$ phân rã $\mathbb{H}$.
:::

::: proof
Ở đây $I^2 = J^2 = -1$, và $JI = \begin{bmatrix} 0 & -\mathrm{i} \\ -\mathrm{i} & 0 \end{bmatrix} = -IJ$. Vậy @lem:csa-quaternion-maps cho một đồng cấu $\mathbb{R}$-đại số $f : \mathbb{H} \to M_2(\mathbb{C})$ với $f(i) = I$ và $f(j) = J$. Các ma trận vô hướng $g(z) = z \cdot 1$ giao hoán với mọi $f(x)$, nên @lem:csa-commuting cho $h : \mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \to M_2(\mathbb{C})$, và $h$ là $\mathbb{C}$-tuyến tính. Miền xác định là đơn theo @thm:csa-tensor, nên $h$ là đơn ánh. Cả hai vế đều có số chiều $8$ trên $\mathbb{R}$.
:::

Đây là các ma trận $\begin{bmatrix} z & w \\ -\bar w & \bar z \end{bmatrix}$ của @sec:rng-examples. @fig:csa-splitting cho thấy cơ sở.

::: figure fig:csa-splitting {fig=a6-csa-splitting width=0.95}
Ảnh của cơ sở $1, i, j, ij$ của $\mathbb{H}$ qua $\mathbb{H} \otimes_{\mathbb{R}} \mathbb{C} \cong M_2(\mathbb{C})$. Bốn ma trận này độc lập tuyến tính trên $\mathbb{C}$, nên chúng là một cơ sở của $M_2(\mathbb{C})$. Bình phương của mỗi ma trận là $\pm 1$, đúng như bảng của $(-1, -1)_{\mathbb{R}}$ đòi hỏi.
:::

## Các trường con tối đại phân rã

Trường $\mathbb{C}$ là một trường con tối đại của $\mathbb{H}$. Đây là trường hợp tổng quát.

::: proposition prop:csa-subfield-splits (Một trường con tối đại phân rã) {lean="none: chứng minh dựa vào định lý tâm hóa tử kép, mà Lean chưa có"}
Cho $A$ là một đại số đơn tâm trên $k$ có bậc $n$, và cho $K \subseteq A$ là một trường con với $[K : k] = n$. Khi đó $K$ phân rã $A$. Nói riêng, mọi trường con tối đại của một đại số chia tâm $D$ đều phân rã $D$.
:::

::: proof
Cho $K$ tác động lên $A$ từ bên phải, $x \cdot c = xc$. Điều này làm $A$ thành một không gian vectơ trên $K$ có số chiều $n^2/n = n$, nên $\operatorname{End}_K(A) \cong M_n(K)$. Với $a \in A$ và $c \in K$, các ánh xạ $x \mapsto ax$ và $x \mapsto xc$ là $K$-tuyến tính, vì $K$ giao hoán, và chúng giao hoán với nhau. Theo @lem:csa-commuting có một đồng cấu $h : A \otimes K \to \operatorname{End}_K(A)$ với $h(a \otimes c)(x) = axc$, và nó là $K$-tuyến tính. Miền xác định là đơn theo @thm:csa-tensor, nên $h$ là đơn ánh. Cả hai vế đều có số chiều $n^3$ trên $k$. Câu cuối suy ra từ @prop:csa-maximal-subfield.
:::

Chẳng hạn, nếu $a$ không phải là một bình phương, thì $k(\sqrt a) \cong k + ki$ phân rã $(a, b)_k$. Mỗi lớp trong $\operatorname{Br}(k)$ được phân rã bởi một trường có bậc hữu hạn trên $k$, đó là một trường con tối đại của đại số chia của lớp đó. Trên một mở rộng hữu hạn của $\mathbb{Q}$, ta có kết quả mạnh hơn. Theo định lý của Albert, Brauer, Hasse và Noether [@brauerhassenoether1932], mọi đại số chia tâm đều là đại số cyclic. Vậy nó có một trường con tối đại là một mở rộng Galois có nhóm Galois cyclic.

::: check chk:csa-splitting
1. Nêu một trường bậc $2$ trên $\mathbb{Q}$ phân rã $(-1, -1)_{\mathbb{Q}}$.
2. $\mathbb{R}$ có phân rã $(2, 3)_{\mathbb{Q}}$ không?
3. Tìm ma trận của $1 + i + j + ij$ qua đẳng cấu của @prop:csa-h-tensor-c.
:::
