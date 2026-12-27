---
title: "Hai nhóm với cùng một bảng đặc trưng"
source: content/F14-monoidal-categories/09-representation-categories/01-rphf-opening.md
source_hash: "1f451139"
translator: agent
reviewed_by: ""
---

Nhóm $D_4$ gồm các phép đối xứng của một hình vuông được sinh bởi một phép quay góc vuông $r$ và một phép phản xạ $s$. Nhóm $Q_8$ gồm các quaternion $\pm 1, \pm i, \pm j, \pm k$. Theo @prop:ctab-d4-q8, hai nhóm này không đẳng cấu, nhưng chúng có cùng một bảng đặc trưng. Bảng ấy đã làm mất điều gì?

Cố định một trong hai nhóm, gọi nhóm đó là $G$, và xét tất cả các [[group-representation|biểu diễn]] của nó trên các không gian vectơ phức hữu hạn chiều. Cùng với các [[intertwining-map|ánh xạ đan xen]], các biểu diễn này lập thành phạm trù $\operatorname{Rep}_{\mathbb{C}}(G)$. Ta so sánh hai nhóm qua ba bước, và ở mỗi bước phạm trù có thêm cấu trúc.

*Phạm trù.* Mỗi biểu diễn là một tổng của các biểu diễn bất khả quy, và có năm biểu diễn bất khả quy, với các số chiều $1, 1, 1, 1, 2$. Theo bổ đề Schur, một ánh xạ đan xen giữa hai tổng như thế là một danh sách gồm năm ma trận phức, mỗi biểu diễn bất khả quy ứng với một ma trận. Vậy nếu chỉ xét như các phạm trù thì $\operatorname{Rep}_{\mathbb{C}}(D_4)$ và $\operatorname{Rep}_{\mathbb{C}}(Q_8)$ tương đương. Hai đại số nhóm thậm chí còn đẳng cấu: theo @cor:artw-closed, cả hai đều là $\mathbb{C}^4 \times M_2(\mathbb{C})$.

*Các bội.* Bây giờ ta tính đến cả các tích tensor. Một biểu diễn được xác định bởi đặc trưng của nó, và đặc trưng của $V \otimes W$ là tích của hai đặc trưng (@prop:chor-constructions). Vậy bảng đặc trưng cho biết mỗi $V \otimes W$ tách thành các phần bất khả quy như thế nào. Gọi $V$ là biểu diễn bất khả quy có số chiều 2. Đối với cả hai nhóm, đặc trưng của $V$ có các giá trị $2, -2, 0, 0, 0$. Bình phương của đặc trưng này có các giá trị $4, 4, 0, 0, 0$. Đó là tổng của bốn đặc trưng có số chiều 1, nên $V \otimes V$ là tổng của bốn đường thẳng.

*Phép đổi chỗ.* Một trong bốn đường thẳng này là tầm thường. Vậy có một tensor $t \in V \otimes V$ khác 0, duy nhất sai khác một nhân tử, sao cho $(g \otimes g) t = t$ với mọi $g \in G$. Phép đổi chỗ $v \otimes w \mapsto w \otimes v$ giao hoán với $g \otimes g$. Do đó nó đưa $t$ đến $t$ hoặc đến $-t$. Dấu này phụ thuộc vào nhóm.

::: example ex:rphf-invariant-line (Tensor bất biến của mặt phẳng)
Với $D_4$, cho $r$ và $s$ tác động lên mặt phẳng $\mathbb{C}^2$ bởi
$$ r = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , \qquad s = \begin{pmatrix} 1 & 0 \\ 0 & -1 \end{pmatrix} . $$
Tensor $t = e_1 \otimes e_1 + e_2 \otimes e_2$ là bất biến. Thật vậy, $r$ đưa nó đến $e_2 \otimes e_2 + (-e_1) \otimes (-e_1)$, và $s$ đưa nó đến $e_1 \otimes e_1 + (-e_2) \otimes (-e_2)$. Phép đổi chỗ giữ nguyên $t$.

Với $Q_8$, cho $i$ và $j$ tác động bởi
$$ i = \begin{pmatrix} \mathrm{i} & 0 \\ 0 & -\mathrm{i} \end{pmatrix} , \qquad j = \begin{pmatrix} 0 & -1 \\ 1 & 0 \end{pmatrix} , $$
trong đó $\mathrm{i}$ là đơn vị ảo của các số phức. Một ma trận $A$ đưa $e_1 \otimes e_2 - e_2 \otimes e_1$ đến tích của tensor này với $\det A$, và cả hai định thức đều bằng 1. Vậy $t = e_1 \otimes e_2 - e_2 \otimes e_1$ là bất biến, và phép đổi chỗ đưa nó đến $-t$.
:::

Vậy phạm trù monoidal cùng với phép đối xứng của nó phân biệt được hai nhóm, và ta chứng minh kết luận này trong @sec:rphf-indicators. Bảng đặc trưng không chứa phép đổi chỗ. Bảng chỉ chứa vết của các ma trận, và để biết dấu ta cần thêm một dữ kiện nữa, đó là bình phương của các phần tử trong @fig:rphf-d4-q8.

Nhóm tác động lên $V \otimes W$ bởi $g \otimes g$, và đối với đại số $K[G]$ đó là phép đối nhân $\Delta(g) = g \otimes g$. Vì thế cùng một cách xây dựng dùng được cho mỗi [[hopf-algebra|đại số Hopf]] $H$. Ta bắt đầu với cách xây dựng này, rồi hỏi xem các phần khác của $H$ làm gì đối với các môđun.

::: check chk:rphf-opening
1. Vì sao phép đổi chỗ giao hoán với $g \otimes g$?
2. Có bao nhiêu phần tử $g$ của $D_4$ thỏa mãn $g^2 = 1$, và có bao nhiêu phần tử như thế trong $Q_8$?
3. Tìm một tensor bất biến trong $V \otimes V$, trong đó $V$ là mặt phẳng của $S_3$ mà sáu phép đối xứng của một tam giác đều tác động lên.
:::
