---
title: "Vành nguyên thủy"
source: content/A18-noncommutative-rings/05-primitive-rings-density/02-prmt-primitive.md
source_hash: "2e408325"
translator: agent
reviewed_by: ""
---

Một vành nguyên thủy trái là một vành có một môđun trái đơn trung thành. Ta cố định phía mà vành chia của môđun tác động, và chứng minh những tính chất đầu tiên.

Trong chương này, mọi vành đều có phần tử đơn vị $1$, mọi đồng cấu vành đều giữ $1$, và mọi môđun đều là môđun trái mà trên đó $1$ tác động như ánh xạ đồng nhất. Một iđêan là một iđêan hai phía. Với một tập con $X$ của một $R$-môđun trái $V$, ta viết
$$ \operatorname{Ann}(X) = \{ r \in R : rx = 0 \text{ với mọi } x \in X \} . $$
Đây là một iđêan trái của $R$. Linh hóa tử $\operatorname{Ann}(V)$ của cả môđun là một iđêan hai phía: nếu $rV = 0$ và $s \in R$, thì $rsV \subseteq rV = 0$ và $srV = 0$. Môđun $V$ là trung thành khi $\operatorname{Ann}(V) = 0$, tức là khi chỉ có $r = 0$ tác động lên $V$ như ánh xạ không.

## Vành chia tác động bên phải

Cho $V$ là một $R$-môđun trái [[simple-module|đơn]]. Theo [[schur-lemma|bổ đề Schur]] (A6, @thm:ssm-schur), vành $E = \operatorname{End}_R(V)$ là một vành chia. A6 viết các ánh xạ ở bên trái, nên tích $\varphi \psi$ trong $E$ là ánh xạ $v \mapsto \varphi(\psi(v))$. Ta đặt
$$ D = E^{\mathrm{op}} , \qquad v \cdot d = d(v) \quad (v \in V, \ d \in D) . $$ {#eq:prmt-right-action}
Trong $D$, tích $d d'$ là ánh xạ $d' \circ d$, nên $v \cdot (d d') = d'(d(v)) = (v \cdot d) \cdot d'$. Mỗi $d$ là $R$-tuyến tính, nên $r(v d) = (rv) d$. Vậy $V$ là một không gian vectơ phải trên $D$, và $R$ tác động lên nó bằng các ánh xạ $D$-tuyến tính. Ta gọi $D$ là vành chia của $V$, và giữ quy ước này trong cả chương. Đây là quy ước của A6, nơi định lý Artin-Wedderburn dùng các vành chia $D_i = E_i^{\mathrm{op}}$ (@thm:artw-artin-wedderburn).

Cho $v_1, \dots, v_n$ là một cơ sở của $V_D$. Một ánh xạ $D$-tuyến tính $T$ với $T v_j = \sum_i v_i a_{ij}$ đưa $v = \sum_j v_j c_j$ tới $\sum_i v_i \bigl( \sum_j a_{ij} c_j \bigr)$. Vậy $T$ tác động lên cột tọa độ $c$ như ma trận $A = (a_{ij})$ tác động lên các cột, và hợp thành của các ánh xạ là tích của các ma trận theo cùng thứ tự. Điều này cho một đẳng cấu vành
$$ \operatorname{End}(V_D) \cong M_n(D) . $$ {#eq:prmt-end-matrices}
Mỗi $r \in R$ tác động lên $V$ bằng một ánh xạ $D$-tuyến tính, nên $r \mapsto (v \mapsto rv)$ là một đồng cấu vành $\rho : R \to \operatorname{End}(V_D)$. Hạt nhân của nó là $\operatorname{Ann}(V)$.

## Định nghĩa

::: definition def:prmt-primitive (Vành nguyên thủy trái, iđêan nguyên thủy) {lean="none: Mathlib has IsSimpleModule and Module.End but no primitive rings"}
Một vành $R$ là một **vành nguyên thủy trái** khi nó có một môđun trái đơn trung thành. Một iđêan $P$ của $R$ là một **iđêan nguyên thủy** khi $P = \operatorname{Ann}(V)$ với một $R$-môđun trái đơn $V$ nào đó. Khi thay các môđun trái bằng các môđun phải, ta được các vành nguyên thủy phải.
:::

Một môđun đơn khác không, còn mọi môđun trên vành $0$ đều bằng không. Vậy vành $0$ không nguyên thủy trái.

Vành $R/\operatorname{Ann}(V)$ tác động lên $V$, và $V$ là một môđun đơn trung thành trên vành này, với cùng các môđun con. Ngược lại, một môđun đơn trung thành $W$ trên $R/P$ là một $R$-môđun đơn với $\operatorname{Ann}(W) = P$. Vậy một iđêan $P$ là nguyên thủy khi và chỉ khi $R/P$ là một vành nguyên thủy trái. Ngoài ra, $\operatorname{Ann}(V)$ là giao của các iđêan trái $\operatorname{Ann}(v)$ với $v \neq 0$; các iđêan này là các iđêan trái tối đại theo A6, @prop:ssm-simple-cyclic.

::: proposition prop:prmt-basic (Những tính chất đầu tiên) {lean="none: Mathlib has no primitive rings"}
Cho $R$ là một vành.

1. Nếu $R$ là một vành đơn, thì $R$ là nguyên thủy trái.
2. Nếu $R$ là nguyên thủy trái, thì $R$ là một [[prime-ring|vành nguyên tố]].
3. Nếu $R$ giao hoán, thì $R$ là nguyên thủy trái khi và chỉ khi $R$ là một trường.
4. Mọi iđêan tối đại của $R$ đều nguyên thủy, và mọi iđêan nguyên thủy của $R$ đều nguyên tố.
:::

::: proof
1. Một vành đơn khác $0$. Các iđêan trái của $R$ khác $R$ tạo thành một tập chứa $0$. Hợp của một dây chuyền trong tập này lại thuộc tập này, vì không phần tử nào của dây chuyền chứa $1$. Vậy [[zorns-lemma|bổ đề Zorn]] (A2, @thm:fld-zorn) cho một iđêan trái tối đại $\mathfrak{m}$, và $V = R/\mathfrak{m}$ là đơn theo A6, @prop:ssm-simple-cyclic. Iđêan $\operatorname{Ann}(V)$ khác $R$, vì $1 \cdot (1 + \mathfrak{m}) \neq 0$. Vì $R$ là vành đơn, $\operatorname{Ann}(V) = 0$.

2. Cho $V$ là một môđun đơn trung thành. Khi đó $R \neq 0$. Cho $a, b \in R$ với $aRb = 0$ và $b \neq 0$. Vì $V$ trung thành, có $v \in V$ với $bv \neq 0$. Môđun con $Rbv$ khác không, nên $Rbv = V$. Khi đó $aV = aRbv = 0$, và $a = 0$. Theo dạng phần tử @prop:prsr-elements, $R$ là nguyên tố.

3. Một trường $k$ là một môđun đơn trên chính nó, và môđun này trung thành. Ngược lại, cho $R$ là một vành giao hoán có một môđun đơn trung thành $V$. Khi đó $V \cong R/\mathfrak{m}$ với một iđêan trái tối đại $\mathfrak{m}$ nào đó. Nếu $x \in \mathfrak{m}$ và $r \in R$, thì $x(r + \mathfrak{m}) = rx + \mathfrak{m} = 0$. Nếu $x(1 + \mathfrak{m}) = 0$, thì $x \in \mathfrak{m}$. Vậy $\operatorname{Ann}(V) = \mathfrak{m}$, và tính trung thành cho $\mathfrak{m} = 0$. Do đó $0$ là một iđêan tối đại: với $x \neq 0$ ta được $Rx = R$, và $x$ khả nghịch. Vậy $R$ là một trường.

4. Nếu $M$ là một iđêan tối đại, thì $R/M$ là một vành đơn, nên nó nguyên thủy trái theo phần 1, và $M$ nguyên thủy. Nếu $P$ nguyên thủy, thì $R/P$ nguyên thủy trái, nên nó nguyên tố theo phần 2, và $P$ nguyên tố theo @prop:prsr-elements.
:::

::: example ex:prmt-matrix (Vành ma trận và đại số Weyl)
Cho $D$ là một vành chia và $R = M_n(D)$. Các cột $V = D^n$ tạo thành một $R$-môđun trái đơn (A6, @prop:ssm-matrix-simple). Môđun này trung thành, vì $A e_j$ là cột $j$ của $A$. Theo A6, @ex:ssm-end-column, $\operatorname{End}_R(V) \cong D^{\mathrm{op}}$, và các tự đồng cấu là các phép nhân bên phải với các phần tử của $D$. Vậy vành chia của $V$ theo nghĩa của @eq:prmt-right-action là chính $D$, tác động lên các cột từ bên phải, và $\dim V_D = n$.

Đại số Weyl $A_1(\mathbb{Q})$ tác động trung thành lên $V = \mathbb{Q}[x]$, vì theo định nghĩa, nó là một vành các toán tử. Môđun này là đơn. Nếu $f \neq 0$ có bậc $d$, thì $\partial^d f$ là một hằng số $c$ khác không, và $g c^{-1} \partial^d$ đưa $f$ tới $g$, với $g$ bất kỳ. Vậy $A_1(\mathbb{Q})$ là nguyên thủy trái. Ta tìm vành chia của môđun này trong @sec:prmt-examples.
:::

Vành $\mathbb{Z}$ giao hoán và không phải là trường, nên nó không nguyên thủy trái. Các iđêan nguyên thủy của nó là các iđêan $P$ mà $\mathbb{Z}/P$ là một trường, tức là các iđêan $p\mathbb{Z}$ với $p$ nguyên tố.

::: check chk:prmt-primitive

1. $\mathbb{Z}/4$ có phải là vành nguyên thủy trái không? Những iđêan nào của $\mathbb{Z}/12$ là nguyên thủy?
2. Cho $R = M_2(\mathbb{Q})$ và $V = \mathbb{Q}^2$. Những ánh xạ nào của $V$ tạo thành vành chia $D$?
3. Chỉ ra rằng $\operatorname{Ann}(V) \subseteq \operatorname{Ann}(v)$ với mỗi $v$, và cho một $v \in \mathbb{Q}^2$ với $\operatorname{Ann}(v) \neq \operatorname{Ann}(\mathbb{Q}^2)$ trên $M_2(\mathbb{Q})$.
:::
