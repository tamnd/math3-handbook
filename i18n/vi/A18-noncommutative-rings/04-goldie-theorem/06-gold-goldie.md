---
title: "Định lý"
source: content/A18-noncommutative-rings/04-goldie-theorem/06-gold-goldie.md
source_hash: "04fa54a2"
translator: agent
reviewed_by: ""
---

Bây giờ hai nửa gặp nhau. Các phần tử chính quy cho điều kiện Ore, các iđêan trái cốt yếu của vành các thương chứa phần tử khả nghịch, và vì vậy vành các thương là nửa đơn.

## Phát biểu

Tập $C$ các phần tử chính quy của một vành $R$ chứa $1$ và đóng với phép nhân, như @sec:gold-opening chỉ ra. Vậy nó là một tập nhân. Nó thuận nghịch trái (left reversible) mà không tốn công gì: nếu $rs = 0$ với $s \in C$, thì $r = 0$, vì $\ell(s) = 0$, và $s' = 1$ cho $s' r = 0$.

::: theorem thm:gold-goldie (Định lý Goldie) {lean="none: Mathlib has OreLocalization and IsSemisimpleRing, but no uniform dimension and no Goldie rings"}
Cho $R \neq 0$ là một vành, và cho $C$ là tập các phần tử chính quy của nó.

1. $C$ là một tập mẫu số trái và vành các thương trái $C^{-1} R$ là nửa đơn khi và chỉ khi $R$ là nửa nguyên tố và Goldie trái.
2. Nếu các điều kiện của phần 1 thỏa, thì $C^{-1} R$ là vành đơn khi và chỉ khi $R$ là nguyên tố.
:::

Ta gọi @thm:gold-goldie là **định lý Goldie**. Khi định lý áp dụng được, ta viết $Q(R) = C^{-1} R$. Chứng minh có bốn bước, và @fig:gold-goldie cho thấy các bước phụ thuộc vào các kết quả trước như thế nào.

1. Với $a \in R$ và $c \in C$, iđêan trái $\{ s : sa \in Rc \}$ là cốt yếu, và một phần tử chính quy trong nó cho điều kiện Ore.
2. Mỗi iđêan trái cốt yếu của $Q$ chứa một phần tử khả nghịch. Nhờ các phần bù, mỗi iđêan trái của $Q$ là một hạng tử trực tiếp, nên $Q$ là nửa đơn.
3. Ngược lại, các tổng trực tiếp và các dây chuyền linh hóa tử chuyển lên được $Q$. Nếu $N^2 = 0$, thì $r(N)$ cốt yếu, nên nó sinh ra $Q$ và chứa một phần tử chính quy. Do đó $N = 0$.
4. Một iđêan khác không của $Q$ là một hạng tử trực tiếp, và tính nguyên tố buộc phần bù của nó bằng không. Với chiều ngược lại, $QA$ là một iđêan của $Q$ với mỗi iđêan $A$ của $R$.

## Chứng minh

::: proof
Trước hết là hai sự kiện về một vành các thương trái đối với $C$. Theo @def:oreq-left-fractions[3], hạt nhân của nó là tập các $r$ với $sr = 0$ cho một $s \in C$ nào đó, và tập này bằng $0$ vì $r(s) = 0$. Vậy ta xem $R$ là một vành con của $Q = C^{-1} R$.

1. Cho $L_1, \ldots, L_k$ là các iđêan trái của $R$, và cho $x_i \in Q L_i$. Theo @prop:oreq-common-denominator[1], áp dụng cho mọi hệ số cùng một lúc, có $w \in C$ và $l_i \in L_i$ với $x_i = w^{-1} l_i$ với mỗi $i$.
2. Theo @prop:oreq-ideals[1], mỗi iđêan trái $J$ của $Q$ thỏa $J = Q(J \cap R)$. Vậy $J \neq 0$ cho $J \cap R \neq 0$.

Bước 1. Cho $R$ là nửa nguyên tố và Goldie trái. Cho $a \in R$ và $c \in C$. Theo @prop:gold-left-regular, $Rc \subseteq_e R$. Vậy $E = \{ s \in R : sa \in Rc \}$ cốt yếu theo @prop:gold-essential-rules[3]. Theo @thm:gold-regular-element, $E$ chứa một phần tử chính quy $s'$. Khi đó $s' a = r' c$ với một $r' \in R$ nào đó, và đây là điều kiện Ore trái của @def:oreq-denominator-set. Cùng với tính thuận nghịch, $C$ là một tập mẫu số trái, và $Q = C^{-1} R$ tồn tại theo @thm:oreq-localization[1].

Bước 2. Cho $J$ là một iđêan trái cốt yếu của $Q$. Ta khẳng định rằng $J \cap R \subseteq_e R$. Cho $L \neq 0$ là một iđêan trái của $R$. Khi đó $QL \neq 0$, nên $J \cap QL$ chứa một $x \neq 0$ nào đó. Theo sự kiện 1, $x = w^{-1} l$ với $w \in C$ và $l \in L$. Khi đó $l = wx$ là một phần tử khác không của $J \cap L$. Theo @thm:gold-regular-element, $J \cap R$ chứa một phần tử chính quy $c$. Phần tử này khả nghịch trong $Q$, nên $J = Q$.

Bây giờ cho $I$ là một iđêan trái bất kỳ của $Q$. Theo @prop:gold-complement, có một iđêan trái $K$ của $Q$ với $I \cap K = 0$ và $I \oplus K \subseteq_e Q$. Vậy $I \oplus K = Q$. Mỗi iđêan trái của $Q$ là một hạng tử trực tiếp, và $Q$ là nửa đơn theo A6, @thm:ssm-equivalent. Nó không phải vành không, vì nó chứa $R \neq 0$.

Bước 3. Cho $C$ là một tập mẫu số trái với $Q = C^{-1} R$ nửa đơn. Theo A6, @cor:ssm-ring-finite, $Q = L'_1 \oplus \cdots \oplus L'_n$ với các iđêan trái đơn $L'_i$. Các tổng $L'_1 \oplus \cdots \oplus L'_j$ tạo thành một dãy hợp thành có độ dài $n$, nên $Q$ là Noether trái theo A6, @thm:flen-finite-length.

Cho $L_1 \oplus \cdots \oplus L_k$ là một tổng trực tiếp của các iđêan trái khác không của $R$. Ta chỉ ra rằng tổng của các $Q L_i$ là tổng trực tiếp. Cho $x_1 + \cdots + x_k = 0$ với $x_i \in Q L_i$. Theo sự kiện 1, $x_i = w^{-1} l_i$ với một $w \in C$ chung và $l_i \in L_i$. Khi đó $l_1 + \cdots + l_k = 0$, nên mọi $l_i = 0$ và mọi $x_i = 0$. Dây chuyền $0 \subset QL_1 \subset QL_1 \oplus QL_2 \subset \cdots$ tăng thực sự, nên $k \leq n$ theo A6, @thm:flen-jordan-holder[2]. Do đó $R$ không chứa tổng trực tiếp vô hạn nào, và $\operatorname{u.dim} R \leq n$. Theo @prop:gold-goldie-rings[3], $Q$ có điều kiện dây chuyền trên các linh hóa tử trái, và theo @prop:gold-goldie-rings[2], $R$ cũng vậy. Vậy $R$ là Goldie trái.

Cho $N$ là một iđêan của $R$ với $N^2 = 0$. Tập $r(N)$ là một iđêan phải, và nó là một iđêan trái vì $N(sx) \subseteq Nx$. Nó cốt yếu: cho $L \neq 0$ là một iđêan trái của $R$. Nếu $NL = 0$, thì $L \subseteq r(N)$. Nếu không, có $x \in L$ với $Nx \neq 0$, và $Nx \subseteq L \cap r(N)$, vì $N(Nx) = N^2 x = 0$.

Tiếp theo, $Q r(N)$ cốt yếu trong $Q$. Thật vậy, một iđêan trái khác không $J$ của $Q$ có $J \cap R \neq 0$ theo sự kiện 2, và $J \cap R$ có giao khác không với $r(N)$. Vì $Q$ nửa đơn, $Q = Q r(N) \oplus K$ với một iđêan trái $K$, theo A6, @thm:ssm-equivalent, và $K = 0$ vì $K \cap Q r(N) = 0$. Vậy $1 \in Q r(N)$, và theo sự kiện 1, $1 = w^{-1} x$ với $w \in C$ và $x \in r(N)$. Khi đó $w = x \in r(N)$, nên $Nw = 0$, và $N \subseteq \ell(w) = 0$.

Cuối cùng, cho $a \in R$ với $aRa = 0$. Iđêan $N = RaR$ thỏa $N^2 = R(aRa)R = 0$, nên $N = 0$ và $a = 0$. Theo @def:prsr-semiprime, $R$ là nửa nguyên tố.

Bước 4. Giả sử các điều kiện của phần 1 thỏa. Trước hết giả sử $R$ là nguyên tố, và cho $B \neq 0$ là một iđêan của $Q$. Viết $Q = B \oplus K$ với một iđêan trái $K$, theo A6, @thm:ssm-equivalent. Khi đó $BK \subseteq B \cap K = 0$, vì $B$ là một iđêan phải và $K$ là một iđêan trái. Nếu $K \neq 0$, sự kiện 2 cho các phần tử khác không $a \in B \cap R$ và $b \in K \cap R$, và $aRb \subseteq BK = 0$. Điều này trái với @prop:prsr-elements. Vậy $K = 0$ và $B = Q$, và $Q$ là vành đơn.

Bây giờ giả sử $Q$ là vành đơn. Cho $A$ là một iđêan của $R$, và cho $s \in C$. Với $x \in QA$, ta có $xs \in QAs \subseteq QA$, vì $As \subseteq A$, nên $x = (xs) s^{-1} \in QAs^{-1}$. Nhân bên phải với các lũy thừa của $s^{-1}$, ta được dây chuyền
$$ QA \subseteq Q A s^{-1} \subseteq Q A s^{-2} \subseteq \cdots $$
các iđêan trái của $Q$. Dây chuyền này dừng, nên $Q A s^{-k} = Q A s^{-k-1}$ với một $k$ nào đó, và khi nhân bên phải với $s^k$, ta được $QA = QAs^{-1}$. Ngoài ra $QAr \subseteq QA$ với $r \in R$. Mỗi phần tử của $Q$ có dạng $s^{-1} r$, nên $QA$ là một iđêan của $Q$.

Cho $a, b \in R$ với $aRb = 0$ và $a \neq 0$. Iđêan $A = RaR$ thỏa $Ab = 0$. Iđêan $QA$ của $Q$ chứa $a \neq 0$, nên $QA = Q$. Viết $1 = \sum q_i x_i$ với $x_i \in A$. Khi đó $b = \sum q_i x_i b = 0$. Vậy $R$ là nguyên tố, theo @prop:prsr-elements.
:::

::: figure fig:gold-goldie {fig=a18-gold-goldie width=0.95}
Logic của phần 1 trong @thm:gold-goldie. Hàng trên dùng @prop:gold-singular và @thm:gold-regular-element. Các Bước 1 và 2 dẫn tới một vành $Q$ nửa đơn, và Bước 3 đi ngược từ $Q$ về $R$.
:::

Áp dụng cho $R^{\mathrm{op}}$, định lý nói rằng các phần tử chính quy tạo thành một tập mẫu số phải có vành các thương phải nửa đơn khi và chỉ khi $R$ là nửa nguyên tố và Goldie phải. Ở đây ta dùng sự kiện rằng vành đối của một vành nửa đơn là nửa đơn, theo A6, @thm:artw-artin-wedderburn, vì phép chuyển vị cho $M_n(D)^{\mathrm{op}} \cong M_n(D^{\mathrm{op}})$.

## Hai ví dụ

::: example ex:gold-group-ring (Vành nhóm của một nhóm cấp 2)
Cho $R = \mathbb{Z}[C_2] = \{ a + bg : a, b \in \mathbb{Z} \}$ với $g^2 = 1$. Ánh xạ $\pi(a + bg) = (a + b, a - b)$ là một đồng cấu vành đơn ánh vào $\mathbb{Q} \times \mathbb{Q}$, và ảnh của nó là tập các cặp số nguyên cùng tính chẵn lẻ. Vành $R$ giao hoán và Noether, và $(a + bg)^2 = 0$ buộc $a^2 + b^2 = 0$, nên $R$ là nửa nguyên tố.

Một phần tử là chính quy khi và chỉ khi cả hai tọa độ của ảnh của nó khác không, vì ảnh chứa $(2, 0)$ và $(0, 2)$. Chẳng hạn $1 + 2g \mapsto (3, -1)$ là chính quy, còn $(1 + g)(1 - g) = 0$. Một cặp $(x, y) \in \mathbb{Q} \times \mathbb{Q}$ có mẫu số chung $n$ bằng $(2n)^{-1}$ nhân với $2n(x, y)$, và cặp sau nằm trong ảnh. Vậy $\mathbb{Q} \times \mathbb{Q}$ là vành các thương $Q(R)$, theo @def:oreq-left-fractions và @thm:oreq-localization. Nó nửa đơn nhưng không đơn, và thật vậy, $R$ không nguyên tố: $(1 + g) R (1 - g) = 0$.
:::

::: example ex:gold-triangular-fractions (Không có vành các thương nửa đơn)
Gọi $T$ là vành gồm các ma trận tam giác trên cỡ $2 \times 2$ với phần tử trong $\mathbb{Z}$, tức là vành của @ex:prsr-triangular. Vành này Noether, nên nó là Goldie trái, nhưng iđêan $N$ gồm các ma trận có đường chéo bằng không thỏa $N^2 = 0$. Một ma trận có đường chéo $x, z$ với $xz \neq 0$ khả nghịch trên $\mathbb{Q}$, nên nó chính quy. Cho $M$ có hàng đầu $(x, y)$. Nếu $z = 0$, thì $E_{22} M = 0$. Nếu $x = 0$ và $z \neq 0$, thì $XM = 0$ với ma trận $X$ có các hàng $(z, -y)$ và $(0, 0)$.

Vậy $C$ là tập các ma trận có $xz \neq 0$. Như trong @sec:gold-opening, vành $T_2(\mathbb{Q})$ gồm các ma trận tam giác trên với phần tử trong $\mathbb{Q}$ là $C^{-1} T$. Theo phần 1 của định lý, nó không nửa đơn, vì $T$ không nửa nguyên tố.
:::

::: check chk:gold-goldie

1. $3 + g$ có chính quy trong $\mathbb{Z}[C_2]$ không? $2 + 2g$ thì sao?
2. Viết nghịch đảo của $1 + 2g$ trong $\mathbb{Q}[C_2]$ dưới dạng $u + vg$.
3. Ở Bước 4, sự kiện $Q$ là Noether trái được dùng ở đâu?
:::
