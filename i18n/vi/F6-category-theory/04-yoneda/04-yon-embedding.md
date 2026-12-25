---
title: Phép nhúng Yoneda
source: content/F6-category-theory/04-yoneda/04-yon-embedding.md
source_hash: "8ddf57f9"
translator: agent
reviewed_by: ""
---

Các hàm tử Hom $\operatorname{Hom}(-, X)$, mỗi vật một hàm tử, là các giá trị của cùng một hàm tử. Mục này chỉ ra rằng hàm tử đó không làm mất gì: một phạm trù nhỏ nằm bên trong phạm trù các tiền bó của nó như một phạm trù con đầy, sai khác một tương đương. Với một nhóm, đây là định lý Cayley, và với một tập sắp thứ tự bộ phận, đây là phép nhúng tập dưới.

## Phép nhúng

Một cấu xạ $h \colon X \to X'$ cho phép biến đổi tự nhiên $\operatorname{Hom}(-, h) \colon \operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, X')$, $g \mapsto h \circ g$. Vì $\operatorname{Hom}(-, h' \circ h) = \operatorname{Hom}(-, h') \circ \operatorname{Hom}(-, h)$ và $\operatorname{Hom}(-, 1_X)$ là phép biến đổi đồng nhất, đây là một hàm tử.

::: definition def:yon-embedding (Phép nhúng Yoneda)
Cho $\mathcal{C}$ nhỏ. **Phép nhúng Yoneda** là hàm tử $\mathsf{y} \colon \mathcal{C} \to [\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ với $\mathsf{y}(X) = \operatorname{Hom}(-, X)$ và $\mathsf{y}(h) = \operatorname{Hom}(-, h)$.
:::

::: lean def:yon-embedding
:::

::: theorem thm:yon-embedding (Phép nhúng Yoneda đầy đủ và trung thành)
Cho $\mathcal{C}$ nhỏ. Hàm tử $\mathsf{y}$ đầy đủ và trung thành: với mọi vật $X$ và $X'$, ánh xạ $h \mapsto \operatorname{Hom}(-, h)$ là một song ánh từ $\operatorname{Hom}(X, X')$ lên $\operatorname{Nat}(\operatorname{Hom}(-, X), \operatorname{Hom}(-, X'))$.
:::

::: proof
Theo @cor:yon-hom, mỗi phép biến đổi tự nhiên $\operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, X')$ là $\operatorname{Hom}(-, h)$ với đúng một $h \colon X \to X'$. Điều này nói rằng ánh xạ trên là toàn ánh và đơn ánh.
:::

::: lean thm:yon-embedding
:::

Vậy $\mathcal{C}$ tương đương với phạm trù con đầy của $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ gồm các tiền bó đẳng cấu với một $\operatorname{Hom}(-, X)$ nào đó, tức là các tiền bó biểu diễn được. Điều này suy ra từ @thm:eqv-criterion, vì $\mathsf{y}$ đầy đủ và trung thành và mỗi tiền bó như vậy đẳng cấu với một vật trong ảnh của nó. Sai khác một tương đương, một phạm trù nhỏ là một phạm trù con đầy của một phạm trù các hàm tử vào $\mathsf{Set}$, cũng như một nhóm là một nhóm các hoán vị.

@fig:yon-embedding vẽ $\mathsf{y}$ cho phạm trù $\mathsf{2}$, với một cấu xạ $a \colon 0 \to 1$. Một tiền bó trên $\mathsf{2}$ là một ánh xạ $F(a) \colon F(1) \to F(0)$. Tiền bó $\mathsf{y}(0)$ là ánh xạ từ $\operatorname{Hom}(1, 0) = \varnothing$ vào $\operatorname{Hom}(0, 0) = \{1_0\}$, và $\mathsf{y}(1)$ là ánh xạ từ $\{1_1\}$ vào $\{a\}$. Có một phép biến đổi tự nhiên từ $\mathsf{y}(0)$ đến $\mathsf{y}(1)$, và không có phép nào theo chiều ngược lại, vì không có ánh xạ nào từ $\{1_1\}$ vào $\varnothing$. Các số đếm này là cỡ của các tập hom của $\mathsf{2}$, như @thm:yon-embedding khẳng định.

::: figure fig:yon-embedding {fig=f6-yon-embedding width=0.85}
Phép nhúng Yoneda của phạm trù $\mathsf{2}$. Bên trái: phạm trù $\mathsf{2}$, với $a \colon 0 \to 1$. Bên phải: ảnh của nó. Mỗi tiền bó được vẽ thành hai tập, $F(1)$ ở trên và $F(0)$ ở dưới, với ánh xạ $F(a)$ đi xuống. Mũi tên màu nhấn là $\mathsf{y}(a)$, với thành phần $1_0 \mapsto a$ tại vật $0$. Chương trình liệt kê các phép biến đổi tự nhiên giữa $\mathsf{y}(0)$ và $\mathsf{y}(1)$, theo cả hai chiều và từ mỗi tiền bó vào chính nó, và tìm được $1$, $0$, $1$ và $1$, là kích thước của các tập hom của $\mathsf{2}$.
:::

## Các vật đẳng cấu

Một hàm tử đầy đủ và trung thành phản ánh đẳng cấu (@lem:eqv-reflect). Với phép nhúng Yoneda, chứng minh có hiệu lực mà không cần điều kiện nào về kích thước.

::: corollary cor:yon-iso (Các vật có hàm tử Hom đẳng cấu)
Cho $\mathcal{C}$ là một phạm trù nhỏ địa phương, và cho $X$ và $X'$ là các vật. Khi đó $X \cong X'$ khi và chỉ khi $\operatorname{Hom}(-, X) \cong \operatorname{Hom}(-, X')$. Chính xác hơn, mỗi đẳng cấu tự nhiên $\operatorname{Hom}(-, X) \Rightarrow \operatorname{Hom}(-, X')$ là $\operatorname{Hom}(-, h)$ với đúng một đẳng cấu $h \colon X \to X'$.
:::

::: proof
Nếu $h$ là một đẳng cấu thì $\operatorname{Hom}(-, h^{-1})$ là một nghịch đảo của $\operatorname{Hom}(-, h)$. Ngược lại, cho $\alpha$ là một đẳng cấu tự nhiên với nghịch đảo $\beta$. Theo @cor:yon-hom, $\alpha = \operatorname{Hom}(-, h)$ và $\beta = \operatorname{Hom}(-, k)$ với các cấu xạ $h \colon X \to X'$ và $k \colon X' \to X$ nào đó. Khi đó $\operatorname{Hom}(-, k \circ h) = \beta \circ \alpha$ là phép biến đổi đồng nhất, tức là $\operatorname{Hom}(-, 1_X)$. Theo tính duy nhất trong @cor:yon-hom, $k \circ h = 1_X$. Tương tự, $h \circ k = 1_{X'}$.
:::

::: lean cor:yon-iso
:::

Vậy một vật được xác định sai khác một đẳng cấu bởi các cấu xạ đi vào nó, cùng với các hợp thành của chúng. Các cấu xạ đi ra từ nó cũng làm được như vậy, khi ta áp dụng @cor:yon-covariant theo cùng cách. Đây là dạng chính xác của câu nói ở đầu chương.

## Nhóm, tập sắp thứ tự bộ phận và đồ thị

Với hai phạm trù của @sec:yon-cayley, định lý cho lại hai phép nhúng.

::: example ex:yon-embedding (Phép nhúng cho nhóm, tập sắp thứ tự bộ phận và đồ thị)
1. *Nhóm.* Cho $\mathcal{C} = \mathsf{B}G$. Khi đó $\mathsf{y}(\ast)$ là $G$ với $G$ tác động bên phải bằng phép nhân, và các phép biến đổi tự nhiên $\mathsf{y}(\ast) \Rightarrow \mathsf{y}(\ast)$ là các ánh xạ $\sigma \colon G \to G$ với $\sigma(h g) = \sigma(h) g$. Theo @thm:yon-embedding, chúng là các ánh xạ $\mathsf{y}(g) = \lambda_g$, mỗi $g$ một ánh xạ, và $\mathsf{y}$ giữ các hợp thành, nên $g \mapsto \lambda_g$ là một đẳng cấu lên tập các ánh xạ đó. Đây là @thm:yon-cayley. Mỗi $\lambda_g$ là một song ánh của $G$, nên $G$ đẳng cấu với một nhóm con của $S_G$, và đây là định lý Cayley.
2. *Tập sắp thứ tự bộ phận.* Cho $\mathcal{C}$ là phạm trù của một tập sắp thứ tự bộ phận $P$. Khi đó $\mathsf{y}(x)(y)$ có một phần tử khi $y \le x$ và không có phần tử nào trong trường hợp còn lại. Vậy $\mathsf{y}(x)$ là tập dưới $\mathord{\downarrow} x$, viết thành một tiền bó như trong @ex:yon-lemma. Giữa hai tiền bó như vậy có nhiều nhất một phép biến đổi tự nhiên, và có một phép biến đổi đúng khi tập dưới thứ nhất nằm trong tập dưới thứ hai. Vậy @thm:yon-embedding nói rằng $x \le x'$ khi và chỉ khi $\mathord{\downarrow} x \subseteq \mathord{\downarrow} x'$. Đây là @prop:yon-down-sets.
3. *Đồ thị.* Trên cặp song song, $\mathsf{y}(0)$ là một đỉnh và $\mathsf{y}(1)$ là một cạnh có hai đầu mút khác nhau. Có hai cấu xạ đồ thị từ $\mathsf{y}(0)$ đến $\mathsf{y}(1)$, biến đỉnh thành nguồn hoặc thành đích của cạnh. Chúng là $\mathsf{y}(u)$ và $\mathsf{y}(v)$.
:::

Phép thử `TestEmbeddingIsFullyFaithful` đếm các phép biến đổi tự nhiên $\mathsf{y}(x) \Rightarrow \mathsf{y}(x')$ cho mọi vật của ba phạm trù hữu hạn: cặp song song, các ước của $12$, và $\mathsf{B}S_3$. Mỗi số đếm bằng kích thước của $\operatorname{Hom}(x, x')$. Phép thử `TestCayley` kiểm tra phần 1 cho $S_3$: có sáu phép biến đổi, phép biến đổi ứng với $g$ là phép nhân trái với $g$, và $g \mapsto \lambda_g$ là một đồng cấu đơn ánh $S_3 \to S_6$.

## Phạm trù lớn

Phạm trù hàm tử $[\mathcal{C}^{\mathrm{op}}, \mathsf{Set}]$ cần $\mathcal{C}$ nhỏ (@def:fnt-functor-category). Với một phạm trù lớn như $\mathsf{Set}$ hay $\mathsf{Grp}$, các phép biến đổi tự nhiên giữa hai tiền bó có thể tạo thành một lớp thực sự, nên các tiền bó không tạo thành một phạm trù nhỏ địa phương. Bổ đề Yoneda không cần điều này. Nó so sánh $\operatorname{Nat}(\operatorname{Hom}(-, X), F)$ với tập $F(X)$, mỗi lần một cặp. Vậy phần 1 của @thm:yon-lemma, @cor:yon-hom và @cor:yon-iso đúng với mọi phạm trù nhỏ địa phương, và mục sau dùng chúng theo cách này.

::: check chk:yon-embedding
1. Cho $\mathcal{C}$ là phạm trù $\mathsf{3}$ của thứ tự $0 < 1 < 2$. Hãy viết tiền bó $\mathsf{y}(1)$ thành ba tập và hai ánh xạ.
2. Cho $G = \mathbb{Z}/3$. Hãy viết $\mathsf{y}(1)$ thành một ánh xạ từ $G$ vào chính nó, và kiểm tra rằng nó giao hoán với mỗi phép nhân phải.
3. Cho $M$ là một vị nhóm. Hãy dùng @thm:yon-embedding cho $\mathsf{B}M$ để chỉ ra rằng $M$ đẳng cấu với một vị nhóm các ánh xạ $M \to M$, với phép hợp thành. Các ánh xạ này có nhất thiết là song ánh không?
:::
