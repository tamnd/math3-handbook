---
title: "Thành phần đẳng hình"
source: content/A8-representations-of-finite-groups/02-maschke/05-msk-isotypic.md
source_hash: "f676c08d"
translator: agent
reviewed_by: ""
---

Theo định lý Maschke, một biểu diễn $V$ trên $\mathbb{C}$ là tổng trực tiếp của các biểu diễn bất khả quy. Các hạng tử không duy nhất, nhưng cách chúng gom thành nhóm thì duy nhất. Ta nhắc lại điều này từ A6.

Với một $W$ bất khả quy, thành phần đẳng hình $V_W$ là tổng của mọi biểu diễn con của $V$ tương đương với $W$ (A6, @def:ssm-isotypic). Nếu $V = \bigoplus_i W_i$ với các $W_i$ bất khả quy, thì $V_W$ là tổng của các $W_i$ tương đương với $W$, và $V$ là tổng trực tiếp của các thành phần đẳng hình của nó (A6, @prop:ssm-isotypic). Số $m_W(V)$ các $W_i$ tương đương với $W$ không phụ thuộc vào cách tách (A6, @prop:ssm-multiplicity). Đó là bội của $W$ trong $V$.

::: proposition prop:msk-multiplicity-hom (Bội qua các ánh xạ đan xen) {lean="none: chứng minh cần việc phân tích một biểu diễn thành các thành phần đẳng loại, phần này dài và được để lại cho một lượt sau"}
Cho $V$ là một biểu diễn của $G$ trên $\mathbb{C}$ và $W$ là một biểu diễn bất khả quy. Khi đó
$$ m_W(V) = \dim \operatorname{Hom}_G(W, V) = \dim \operatorname{Hom}_G(V, W) . $$
:::

::: proof
Viết $V = W_1 \oplus \dots \oplus W_s$ với các $W_i$ bất khả quy. Khi đó $\operatorname{Hom}_G(W, V) = \bigoplus_i \operatorname{Hom}_G(W, W_i)$ và $\operatorname{Hom}_G(V, W) = \bigoplus_i \operatorname{Hom}_G(W_i, W)$. Theo bổ đề Schur (A6, @thm:ssm-schur), một hạng tử bằng $0$ khi $W_i \not\cong W$. Khi $W_i \cong W$, nó là một bản sao của $\operatorname{End}_G(W) = \mathbb{C}$, theo A6, @prop:ssm-schur-closed. Vậy cả hai số chiều đều đếm các $i$ có $W_i \cong W$.
:::

Cùng với @eq:msk-hom-dim, bội là một trung bình của các vết. Nếu $W_1, \dots, W_r$ là các hạng tử bất khả quy phân biệt của $V$ với các bội $m_1, \dots, m_r$, thì A6, @thm:ssm-end-isotypic cho
$$ \operatorname{End}_G(V) \cong M_{m_1}(\mathbb{C}) \times \dots \times M_{m_r}(\mathbb{C}), \qquad \dim \operatorname{End}_G(V) = m_1^2 + \dots + m_r^2 . $$
Vậy $V$ bất khả quy đúng khi $\dim \operatorname{End}_G(V) = 1$.

Với một biểu diễn hoán vị $\mathbb{C}^X$, vết của $g$ trên $\operatorname{End}(\mathbb{C}^X)$ là $|X^g|^2$, số điểm của $X \times X$ mà $g$ giữ cố định. Vậy theo @eq:msk-hom-dim và bổ đề Burnside, $\dim \operatorname{End}_G(\mathbb{C}^X)$ là số quỹ đạo của $G$ trên $X \times X$.

::: example ex:msk-edges (Các cạnh của tứ diện)
Cho $S_4$ tác động lên tập $E$ gồm $6$ cạnh của một tứ diện. Các cặp cạnh chia thành $3$ quỹ đạo: hai cạnh trùng nhau, hai cạnh có một đỉnh chung, và hai cạnh đối nhau. Vậy $\dim \operatorname{End}_G(\mathbb{C}^E) = 3$, và cách duy nhất viết $3$ thành tổng các bình phương là $1 + 1 + 1$. Do đó $\mathbb{C}^E$ là tổng của ba biểu diễn bất khả quy đôi một không tương đương, mỗi biểu diễn xuất hiện một lần. Ánh xạ $\varphi(e_{ij}) = e_i + e_j$ vào $\mathbb{C}^4$ là một ánh xạ đan xen toàn ánh, nên $\mathbb{C}^4 = \mathbb{C} \oplus V_0$ cho hai trong các hạng tử. Hạng tử thứ ba là $\ker\varphi$, có số chiều $2$, được sinh bởi $e_{12} + e_{34} - e_{13} - e_{24}$ và các ảnh của nó. Các tích của hai phép chuyển vị rời nhau tác động lên nó như ánh xạ đồng nhất, nên nó là biểu diễn của $S_4$ được nâng từ mặt phẳng của $S_3$ (@exr:rgal-lift-s4).
:::

Phép chiếu của $V$ lên $V_W$ dọc theo các thành phần đẳng hình khác là một ánh xạ đan xen, và nó không phụ thuộc vào bất kỳ lựa chọn nào. Mục 3.6 cho nó bằng một công thức theo các vết, có cùng dạng với $\rho(e)$.

Ví dụ lớn nhất là biểu diễn chính quy của $S_4$ trong @fig:msk-isotypic, với một khối cho mỗi $W$ bất khả quy, chứa $\dim W$ bản sao của $W$. @sec:msk-group-algebra chứng minh quy luật này cho mọi nhóm.

::: figure fig:msk-isotypic {fig=a8-msk-isotypic width=0.95}
Biểu diễn chính quy của $S_4$ dưới dạng một ma trận chéo khối cỡ $24 \times 24$. Các thành phần đẳng hình có số chiều $1, 1, 4, 9, 9$: biểu diễn tầm thường và biểu diễn dấu mỗi cái một lần, biểu diễn $W$ bậc $2$ hai lần, còn $V_0$ và $V_0 \otimes \operatorname{sgn}$ mỗi cái ba lần.
:::

::: check chk:msk-isotypic
1. Cho $V$ bất khả quy. $\dim \operatorname{End}_G(V \oplus V)$ bằng bao nhiêu?
2. $S_3$ có $2$ quỹ đạo trên $\{1, 2, 3\}^2$. Điều này cho biết gì về $\mathbb{C}^3$?
3. Nếu $\dim \operatorname{End}_G(V) = 2$ thì $V$ tách ra như thế nào?
:::
