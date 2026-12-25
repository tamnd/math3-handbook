---
title: "Thành phần cô lập và thành phần nhúng"
source: content/A7-commutative-algebra/04-primary-decomposition/05-pdec-embedded.md
source_hash: "09316586"
translator: agent
reviewed_by: ""
---

Các căn của một phân tích tối tiểu được xác định, nhưng các mảnh thì không nhất thiết. Trong @sec:pdec-opening, mảnh $(x)$ không bao giờ đổi, còn mảnh tại gốc tọa độ thì di chuyển. Sự khác biệt nằm ở thứ tự giữa các căn: $(x)$ là tối tiểu trong số chúng, còn $(x, y)$ thì không.

## Iđêan nguyên tố cô lập và iđêan nguyên tố nhúng

::: definition def:pdec-embedded-prime (Iđêan nguyên tố cô lập và iđêan nguyên tố nhúng)
Cho $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ là một phân tích nguyên sơ tối tiểu, với $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. Iđêan nguyên tố $\mathfrak{p}_i$ là *cô lập* nếu không có $\mathfrak{p}_j$ nào khác nằm trong nó. Trái lại, nó là một **iđêan nguyên tố nhúng** của $I$, và $\mathfrak{q}_i$ là một *thành phần nhúng*.
:::

::: lean def:pdec-embedded-prime
:::

::: definition def:pdec-isolated-component (Thành phần nguyên sơ cô lập)
Trong bối cảnh của @def:pdec-embedded-prime, mảnh $\mathfrak{q}_i$ là một **thành phần nguyên sơ cô lập** của $I$ khi $\mathfrak{p}_i$ là cô lập.
:::

::: lean def:pdec-isolated-component
:::

Theo @thm:pdec-first-uniqueness, việc iđêan nguyên tố nào cô lập và iđêan nào nhúng chỉ phụ thuộc vào $I$. @thm:pdec-second-uniqueness sẽ chứng tỏ điều tương tự cho các thành phần cô lập. Các iđêan nguyên tố cô lập có một mô tả hoàn toàn không nhắc tới phân tích.

::: proposition prop:pdec-isolated-minimal (Iđêan nguyên tố cô lập là iđêan nguyên tố tối tiểu)
Nếu $I$ có một phân tích nguyên sơ tối tiểu thì các iđêan nguyên tố cô lập của nó đúng là các iđêan nguyên tố tối tiểu trên $I$. Khi đó $\operatorname{rad}(I)$ là giao của các iđêan nguyên tố cô lập, và các thành phần của $V(I)$ là các tập $V(\mathfrak{p}_i)$ với các $\mathfrak{p}_i$ cô lập.
:::

::: proof
Mỗi $\mathfrak{p}_i$ chứa $I$. Một iđêan nguyên tố $\mathfrak{p} \supseteq I$ chứa tích $\mathfrak{q}_1 \cdots \mathfrak{q}_r \subseteq I$, nên nó chứa một $\mathfrak{q}_i$ nào đó, do đó chứa $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. Vậy mọi iđêan nguyên tố trên $I$ đều chứa một $\mathfrak{p}_i$ nào đó. Nếu $\mathfrak{p}$ tối tiểu trên $I$ thì nó bằng $\mathfrak{p}_i$ đó, và khi ấy iđêan này là cô lập. Nếu $\mathfrak{p}_i$ cô lập và $\mathfrak{p} \subseteq \mathfrak{p}_i$ là một iđêan nguyên tố trên $I$ thì $\mathfrak{p} \supseteq \mathfrak{p}_j$ với một $j$ nào đó. Vậy $\mathfrak{p}_j \subseteq \mathfrak{p}_i$, và $j = i$, nên $\mathfrak{p} = \mathfrak{p}_i$. Phần còn lại suy ra từ @cor:prsp-radical-primes và @cor:prsp-minimal-components.
:::

::: lean prop:pdec-isolated-minimal
:::

Trên một vành Noether, đây là trường hợp $M = A/I$ của @thm:pdec-ass-supp, vì các iđêan nguyên tố cô lập là các phần tử tối tiểu của $\operatorname{Ass}(A/I)$. Một iđêan căn $I \neq A$ của một vành Noether không có iđêan nguyên tố nhúng. Theo @eq:prsp-radical-minimal, nó là giao của các iđêan nguyên tố tối tiểu của nó. Đây là một phân tích nguyên sơ tối tiểu, nên các iđêan nguyên tố liên kết của nó là các iđêan nguyên tố tối tiểu.

## Định lý duy nhất thứ hai

Địa phương hóa tại một iđêan nguyên tố cô lập loại bỏ mọi mảnh khác.

::: theorem thm:pdec-second-uniqueness (Định lý duy nhất thứ hai)
Cho $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ là một phân tích nguyên sơ tối tiểu, và cho $\mathfrak{p}_i$ là cô lập. Cho $\iota : A \to A_{\mathfrak{p}_i}$ là ánh xạ địa phương hóa. Khi đó
$$ \mathfrak{q}_i = \iota^{-1}(I A_{\mathfrak{p}_i}) = \{ a \in A : sa \in I \text{ với một } s \notin \mathfrak{p}_i \} . $$ {#eq:pdec-isolated}
Vậy các thành phần cô lập chỉ phụ thuộc vào $I$.
:::

::: proof
Đặt $S = A \setminus \mathfrak{p}_i$. Với $j \neq i$, iđêan nguyên tố $\mathfrak{p}_j$ không nằm trong $\mathfrak{p}_i$, vì $\mathfrak{p}_i$ cô lập và các căn đôi một khác nhau. Chọn $s \in \mathfrak{p}_j \setminus \mathfrak{p}_i$. Một lũy thừa $s^n$ nào đó nằm trong $\mathfrak{q}_j \cap S$, nên $S^{-1}\mathfrak{q}_j = A_{\mathfrak{p}_i}$ theo @lem:lclz-ideals. Địa phương hóa bảo toàn các giao hữu hạn (@prop:lclz-operations), nên
$$ I A_{\mathfrak{p}_i} = S^{-1}\mathfrak{q}_1 \cap \dots \cap S^{-1}\mathfrak{q}_r = S^{-1}\mathfrak{q}_i . $$
Nếu $a/1 \in S^{-1}\mathfrak{q}_i$ thì $ta \in \mathfrak{q}_i$ với một $t \in S$ nào đó, như với @def:pdec-symbolic-power. Không lũy thừa nào của $t$ nằm trong $\mathfrak{q}_i$, nên $a \in \mathfrak{q}_i$. Do đó $\iota^{-1}(S^{-1}\mathfrak{q}_i) = \mathfrak{q}_i$. Cùng phép tính đó với $I$ thay cho $\mathfrak{q}_i$ cho dạng thứ hai của @eq:pdec-isolated.
:::

::: lean thm:pdec-second-uniqueness
:::

Chứng minh không dùng điều kiện dây chuyền nào. @exr:pdec-second-uniqueness mở rộng định lý từ một iđêan nguyên tố cô lập sang một tập các căn có tính chất: cùng với mỗi căn, tập chứa mọi căn nhỏ hơn nó. Với $I = (x^2, xy)$ và $\mathfrak{p} = (x)$, phần tử $s = y$ nằm ngoài $(x)$, và $y \cdot x = xy \in I$. Vậy $x \in \iota^{-1}(I A_{(x)})$, và @eq:pdec-isolated cho thành phần $(x)$ trong mọi phân tích.

Trong một vành Noether, iđêan $\mathfrak{p}^n$ có duy nhất một iđêan nguyên tố tối tiểu là $\mathfrak{p}$, nên thành phần $\mathfrak{p}$-nguyên sơ của nó là cô lập và bằng $\iota^{-1}(\mathfrak{p}^n A_{\mathfrak{p}}) = \mathfrak{p}^{(n)}$. Trên nón của @prop:pdec-power-not-primary, ta có $\mathfrak{p}^2 = \mathfrak{p}^{(2)} \cap \mathfrak{m}^2$ với $\mathfrak{p}^{(2)} = (x)$.

## Thành phần nhúng di chuyển

Tại một iđêan nguyên tố nhúng $\mathfrak{p}_i$, địa phương hóa còn giữ lại cả các mảnh tại các iđêan nguyên tố nằm trong $\mathfrak{p}_i$. Với $I = (x^2, xy)$ và $\mathfrak{m} = (x, y)$, không mảnh nào bị loại bỏ, vì $(x) \subseteq \mathfrak{m}$: ta có $I A_{\mathfrak{m}} = (x) A_{\mathfrak{m}} \cap (x^2, y) A_{\mathfrak{m}}$. Khi đó mảnh tại gốc tọa độ không được xác định, và @eq:pdec-opening-a cho vô hạn lựa chọn khi $k$ vô hạn.

Các lựa chọn không tùy ý. Với mọi $\mathfrak{p}_i$, lập luận trong chứng minh cho thấy $\iota^{-1}(I A_{\mathfrak{p}_i})$ là giao của các $\mathfrak{q}_j$ với $\mathfrak{p}_j \subseteq \mathfrak{p}_i$, nên nó chỉ phụ thuộc vào $I$. Với $(x^2, xy)$ tại $(x, y)$, giao đó chính là $I$, và mọi lựa chọn của $\mathfrak{q}_2$ phải thỏa $(x) \cap \mathfrak{q}_2 = I$.

## Cách đọc hình học

Trên một vành Noether, @prop:pdec-isolated-minimal biến một phân tích thành một bức tranh.

1. Các iđêan nguyên tố cô lập là các điểm tổng quát của các thành phần bất khả quy của $V(I)$. Các thành phần nguyên sơ của chúng được xác định.
2. Một iđêan nguyên tố nhúng cho một tập đóng bất khả quy $V(\mathfrak{p}_i)$ nằm bên trong một thành phần. Nó không thêm điểm nào vào $V(I)$. Nó ghi lại các điều kiện thêm mà $I$ áp đặt dọc theo $V(\mathfrak{p}_i)$, chẳng hạn một đạo hàm tại gốc tọa độ.
3. Các căn, cô lập và nhúng, là các iđêan nguyên tố liên kết của $A/I$, nên chúng chỉ phụ thuộc vào $I$. Các thành phần nhúng không được xác định. Chúng có một căn xác định, và giao của chúng với các mảnh khác là một iđêan xác định.

@fig:pdec-dictionary tóm tắt bảng đối chiếu. Trong @sec:pdec-opening, đường thẳng $x = 0$ là một thành phần với điểm tổng quát $(x)$, và gốc tọa độ là một điểm nhúng. Trên nón, đường thẳng kép là một thành phần, và đỉnh là một điểm nhúng.

::: figure fig:pdec-dictionary {fig=a7-pdec-dictionary width=0.95}
Bảng đối chiếu giữa đại số và hình học với $I = (x^2, xy)$. Một thành phần nguyên sơ $\mathfrak{q}_i$ trở thành một mảnh của $V(I)$ có thêm cấu trúc. Một iđêan nguyên tố liên kết là điểm tổng quát của mảnh đó. Một iđêan nguyên tố cô lập cho một thành phần bất khả quy, ở đây là đường thẳng $x = 0$. Một iđêan nguyên tố nhúng cho một điểm nhúng, ở đây là gốc tọa độ.
:::

::: check chk:pdec-embedded
1. Tìm các iđêan nguyên tố cô lập và các iđêan nguyên tố nhúng của $(x^2, xy)$ và của $(xy)$ trong $k[x, y]$.
2. Dùng @eq:pdec-isolated để tìm thành phần $(x)$-nguyên sơ của $(x^3, x^2 y)$.
3. Vì sao $(12)$ không có iđêan nguyên tố nhúng trong $\mathbb{Z}$?
:::
