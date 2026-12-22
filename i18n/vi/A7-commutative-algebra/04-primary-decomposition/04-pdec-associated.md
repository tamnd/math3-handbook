---
title: "Iđêan nguyên tố liên kết"
source: content/A7-commutative-algebra/04-primary-decomposition/04-pdec-associated.md
source_hash: "84c12818"
translator: agent
reviewed_by: ""
---

Định lý duy nhất thứ nhất tìm các căn thông qua các iđêan $\operatorname{rad}(I : x)$. Trên một vành Noether, ta có thể bỏ phép lấy căn: các iđêan nguyên tố là linh hóa tử của từng phần tử của $A/I$. Cách nhìn này dùng được cho mọi môđun.

## Linh hóa tử của các phần tử

Với một phần tử $x$ của một $A$-môđun $M$, linh hóa tử $\operatorname{Ann}(x) = \{a \in A : ax = 0\}$ của nó là một iđêan. Đó là linh hóa tử của môđun con $Ax$, và $Ax \cong A/\operatorname{Ann}(x)$.

::: definition def:pdec-associated-prime (Iđêan nguyên tố liên kết)
Cho $M$ là một $A$-môđun. Một iđêan nguyên tố $\mathfrak{p}$ của $A$ là một **iđêan nguyên tố liên kết** của $M$ nếu $\mathfrak{p} = \operatorname{Ann}(x)$ với một $x \in M$ nào đó. Tập các iđêan nguyên tố liên kết được ký hiệu là $\operatorname{Ass} M$, hoặc $\operatorname{Ass}_A M$ khi cần gọi tên vành.
:::

::: lean def:pdec-associated-prime
:::

Vậy $\mathfrak{p} \in \operatorname{Ass} M$ đúng khi $M$ có một môđun con đẳng cấu với $A/\mathfrak{p}$. Với $M = A/I$ và $x \in A$, linh hóa tử của lớp $\bar x$ là $(I : x)$. Vậy các iđêan nguyên tố liên kết của $A/I$ là các iđêan nguyên tố trong số các iđêan $(I : x)$. Một số tác giả gọi chúng là các iđêan nguyên tố liên kết của $I$.

::: example ex:pdec-ass-z12 (Các iđêan nguyên tố liên kết của $\mathbb{Z}/12$)
Trong $M = \mathbb{Z}/12$, linh hóa tử của lớp của $x$ là $(12 : x) = (12 / \gcd(12, x))$. Nó bằng $(2)$ khi $x = 6$ và bằng $(3)$ khi $x = 4$, còn $x = 2$ và $x = 3$ cho các iđêan $(6)$ và $(4)$, không phải iđêan nguyên tố. Vậy $\operatorname{Ass} \mathbb{Z}/12 = \{(2), (3)\}$, các căn của $(12) = (4) \cap (3)$.
:::

::: example ex:pdec-ass-xy (Các iđêan nguyên tố liên kết của $k[x, y]/(x^2, xy)$)
Cho $M = k[x, y]/I$ với $I = (x^2, xy)$. Theo @ex:pdec-colon-xy, lớp của $y$ có linh hóa tử $(I : y) = (x)$, và lớp của $x$ có linh hóa tử $(I : x) = (x, y)$. Cả hai đều nguyên tố, nên chúng nằm trong $\operatorname{Ass} M$. @prop:pdec-ass-decomposition dưới đây chứng tỏ rằng không còn iđêan nào khác.
:::

## Sự tồn tại và ước của không

::: proposition prop:pdec-ass-nonempty (Iđêan nguyên tố liên kết tồn tại)
Cho $A$ là Noether và $M$ là một $A$-môđun. Mọi phần tử tối đại của tập các iđêan $\operatorname{Ann}(x)$ với $x \neq 0$ đều là nguyên tố. Vậy nếu $M \neq 0$ thì $\operatorname{Ass} M$ khác rỗng, và mọi $\operatorname{Ann}(x)$ với $x \neq 0$ đều nằm trong một iđêan nguyên tố liên kết.
:::

::: proof
Cho $\operatorname{Ann}(x)$ là tối đại trong tập đó. Nó khác $A$, vì $x \neq 0$. Cho $ab \in \operatorname{Ann}(x)$ với $b \notin \operatorname{Ann}(x)$. Khi đó $bx \neq 0$, và $\operatorname{Ann}(bx)$ chứa $\operatorname{Ann}(x)$ và $a$. Do tính tối đại, $\operatorname{Ann}(bx) = \operatorname{Ann}(x)$, nên $a \in \operatorname{Ann}(x)$. Với phần còn lại, tập đó khác rỗng khi $M \neq 0$. Vì $A$ là Noether, mọi phần tử của tập nằm trong một phần tử tối đại.
:::

::: lean prop:pdec-ass-nonempty
:::

Một phần tử $a \in A$ là một ước của không trên $M$ nếu $ax = 0$ với một $x \neq 0$ nào đó trong $M$. Khi $M = A \neq 0$, đó là $0$ và các ước của không của A4, @def:rng-zero-divisor.

::: theorem thm:pdec-zero-divisors (Ước của không và iđêan nguyên tố liên kết)
Cho $A$ là Noether và $M$ là một $A$-môđun. Tập các ước của không trên $M$ là hợp của các iđêan nguyên tố liên kết của $M$.
:::

::: proof
Mỗi phần tử của $\mathfrak{p} = \operatorname{Ann}(x) \in \operatorname{Ass} M$ triệt tiêu $x \neq 0$, nên nó là một ước của không. Ngược lại, nếu $ax = 0$ với $x \neq 0$ thì $a \in \operatorname{Ann}(x)$, và iđêan này nằm trong một iđêan nguyên tố liên kết theo @prop:pdec-ass-nonempty.
:::

::: lean thm:pdec-zero-divisors
:::

@exr:pdec-zero-divisors cho một ví dụ trong đó điều kiện dây chuyền không thỏa. Với $\mathbb{Z}/12$, các ước của không là các lớp trong $(2) \cup (3)$ (@fig:pdec-zero-divisors). Cùng với @prop:pdec-ass-decomposition dưới đây, $a$ là một ước của không modulo $I$ đúng khi $a$ nằm trong hợp của các căn của một phân tích tối tiểu.

::: figure fig:pdec-zero-divisors {fig=a7-pdec-zero-divisors width=0.6}
Mười hai lớp của $\mathbb{Z}/12$ trên một đường tròn. Các lớp trong $(2)$ là $0, 2, 4, 6, 8, 10$, và các lớp trong $(3)$ là $0, 3, 6, 9$. Gộp lại, chúng là tám ước của không trên $\mathbb{Z}/12$, kể cả $0$. Bốn lớp còn lại $1, 5, 7, 11$ là các phần tử khả nghịch.
:::

## Dãy khớp và địa phương hóa

::: proposition prop:pdec-ass-exact (Iđêan nguyên tố liên kết trong dãy khớp và địa phương hóa)
Cho $M$ là một $A$-môđun.

1. Với một dãy khớp $0 \to M' \to M \to M'' \to 0$, ta có $\operatorname{Ass} M' \subseteq \operatorname{Ass} M \subseteq \operatorname{Ass} M' \cup \operatorname{Ass} M''$.
2. Với một iđêan nguyên tố $\mathfrak{p}$, ta có $\operatorname{Ass}(A/\mathfrak{p}) = \{\mathfrak{p}\}$.
3. Cho $A$ là Noether và $S$ là một tập nhân. Khi đó $\operatorname{Ass}_{S^{-1}A} S^{-1}M$ gồm các $S^{-1}\mathfrak{p}$ với các $\mathfrak{p} \in \operatorname{Ass} M$ không giao với $S$.
:::

::: proof
Với phần 2, một phần tử $\bar x \neq 0$ của miền nguyên $A/\mathfrak{p}$ thỏa $a \bar x = 0$ đúng khi $a \in \mathfrak{p}$. Vậy mọi phần tử khác không đều có linh hóa tử $\mathfrak{p}$, còn $0$ có linh hóa tử $A$.

Với phần 1, xem $M'$ là một môđun con của $M$. Một phần tử của $M'$ có cùng linh hóa tử khi xét trong $M$, điều này cho bao hàm thứ nhất. Cho $\mathfrak{p} = \operatorname{Ann}(x)$ với $x \in M$, nên $Ax \cong A/\mathfrak{p}$. Nếu $Ax \cap M' \neq 0$ thì nó chứa một $y \neq 0$, và $\operatorname{Ann}(y) = \mathfrak{p}$ theo phần 2, nên $\mathfrak{p} \in \operatorname{Ass} M'$. Nếu $Ax \cap M' = 0$ thì $Ax$ được ánh xạ đẳng cấu lên ảnh của nó trong $M''$, nên ảnh của $x$ có linh hóa tử $\mathfrak{p}$, và $\mathfrak{p} \in \operatorname{Ass} M''$.

Với phần 3, cho $\mathfrak{p} = \operatorname{Ann}(x)$ với $\mathfrak{p} \cap S = \emptyset$. Nếu $(a/s)(x/1) = 0$ thì $tax = 0$ với một $t \in S$ nào đó, nên $ta \in \mathfrak{p}$ và $a \in \mathfrak{p}$. Vậy $\operatorname{Ann}(x/1) = S^{-1}\mathfrak{p}$, một iđêan nguyên tố theo @thm:lclz-prime-correspondence. Ngược lại, cho $\operatorname{Ann}(x/s)$ là một iđêan nguyên tố của $S^{-1}A$. Theo cùng định lý đó, nó bằng $S^{-1}\mathfrak{p}$ với một iđêan nguyên tố $\mathfrak{p}$ không giao với $S$, cụ thể là phép co của nó. Vì $A$ là Noether nên $\mathfrak{p} = (a_1, \dots, a_n)$. Từ $(a_i/1)(x/s) = 0$ ta có $t_i \in S$ với $t_i a_i x = 0$. Đặt $t = t_1 \cdots t_n$. Khi đó $\mathfrak{p} \subseteq \operatorname{Ann}(tx)$. Nếu $b tx = 0$ thì $(b/1)(x/s) = 0$, nên $b \in \mathfrak{p}$. Do đó $\operatorname{Ann}(tx) = \mathfrak{p}$, và $\mathfrak{p} \in \operatorname{Ass} M$.
:::

::: lean prop:pdec-ass-exact
:::

::: proposition prop:pdec-ass-finite (Hữu hạn iđêan nguyên tố liên kết)
Cho $A$ là Noether và $M$ là một $A$-môđun hữu hạn sinh. Khi đó $M$ có một xích môđun con $0 = M_0 \subsetneq M_1 \subsetneq \dots \subsetneq M_n = M$ với $M_i / M_{i - 1} \cong A/\mathfrak{p}_i$ cho các iđêan nguyên tố $\mathfrak{p}_i$. Với mọi xích như vậy, $\operatorname{Ass} M \subseteq \{\mathfrak{p}_1, \dots, \mathfrak{p}_n\}$. Nói riêng, $\operatorname{Ass} M$ hữu hạn.
:::

::: proof
Môđun $M$ là Noether theo A4, @prop:noeth-fg-module. Nếu $M \neq 0$, @prop:pdec-ass-nonempty cho một $x_1$ với $\operatorname{Ann}(x_1) = \mathfrak{p}_1$ nguyên tố, và ta đặt $M_1 = A x_1 \cong A/\mathfrak{p}_1$. Nếu $M_1 \neq M$, cùng bước đó trong $M/M_1$ cho $M_2 \supsetneq M_1$ với $M_2/M_1 \cong A/\mathfrak{p}_2$, và cứ thế. Xích tăng thực sự, nên nó đạt tới $M$. Với bao hàm, phần 1 của @prop:pdec-ass-exact áp dụng cho $0 \to M_{i - 1} \to M_i \to A/\mathfrak{p}_i \to 0$ cho $\operatorname{Ass} M_i \subseteq \operatorname{Ass} M_{i - 1} \cup \{\mathfrak{p}_i\}$, theo phần 2. Quy nạp theo $i$ hoàn tất chứng minh.
:::

::: lean prop:pdec-ass-finite
:::

Bao hàm có thể là thực sự. Với $M = \mathbb{Z}$, xích $0 \subsetneq 2\mathbb{Z} \subsetneq \mathbb{Z}$ có các nhân tử $\mathbb{Z}$ và $\mathbb{Z}/2$, do đó cho các iđêan nguyên tố $(0)$ và $(2)$. Nhưng $\operatorname{Ass} \mathbb{Z} = \{(0)\}$, vì mọi số nguyên khác không đều có linh hóa tử $(0)$.

## Iđêan nguyên tố liên kết và giá

::: theorem thm:pdec-ass-supp (Iđêan nguyên tố liên kết và giá)
Cho $A$ là Noether và $M$ là một $A$-môđun hữu hạn sinh. Khi đó $\operatorname{Ass} M \subseteq \operatorname{Supp} M$, và các phần tử tối tiểu của $\operatorname{Ass} M$ và của $\operatorname{Supp} M$ là như nhau. Chúng là các iđêan nguyên tố tối tiểu trên $\operatorname{Ann}(M)$.
:::

::: proof
Cho $\mathfrak{p} = \operatorname{Ann}(x)$. Không $s \notin \mathfrak{p}$ nào triệt tiêu $x$, nên $x/1 \neq 0$ trong $M_{\mathfrak{p}}$, và $\mathfrak{p} \in \operatorname{Supp} M$.

Cho $\mathfrak{p}$ là một phần tử tối tiểu của $\operatorname{Supp} M$. Khi đó $M_{\mathfrak{p}} \neq 0$, và $A_{\mathfrak{p}}$ là Noether theo @prop:nart-stability. Vậy $M_{\mathfrak{p}}$ có một iđêan nguyên tố liên kết, theo @prop:pdec-ass-nonempty. Theo phần 3 của @prop:pdec-ass-exact, iđêan đó bằng $\mathfrak{p}' A_{\mathfrak{p}}$ với một $\mathfrak{p}' \in \operatorname{Ass} M$ nào đó thỏa $\mathfrak{p}' \subseteq \mathfrak{p}$. Theo phần đầu, $\mathfrak{p}' \in \operatorname{Supp} M$, nên $\mathfrak{p}' = \mathfrak{p}$ do tính tối tiểu. Vậy các phần tử tối tiểu của $\operatorname{Supp} M$ nằm trong $\operatorname{Ass} M$. Chúng cũng tối tiểu ở đó, vì $\operatorname{Ass} M \subseteq \operatorname{Supp} M$.

Theo @thm:lclz-support, $\operatorname{Supp} M = V(\operatorname{Ann}(M))$, nên các phần tử tối tiểu của nó là các iđêan nguyên tố tối tiểu trên $\operatorname{Ann}(M)$. Theo @prop:prsp-minimal-exist, mọi phần tử của $\operatorname{Supp} M$ chứa một trong số chúng. Cho $\mathfrak{p}$ là tối tiểu trong $\operatorname{Ass} M$. Nó chứa một phần tử tối tiểu $\mathfrak{p}_0$ của $\operatorname{Supp} M$, và phần tử này nằm trong $\operatorname{Ass} M$. Vậy $\mathfrak{p} = \mathfrak{p}_0$.
:::

::: lean thm:pdec-ass-supp
:::

Với $M = A/I$, định lý nói rằng các iđêan nguyên tố tối tiểu của $I$ là các iđêan nguyên tố liên kết của $A/I$. Ngoài ra, mọi iđêan nguyên tố liên kết đều chứa một trong số chúng. Theo @eq:lclz-supp-cyclic, $\operatorname{Supp}(A/I) = V(I)$. @fig:pdec-ass-supp vẽ cả hai tập với $I = (x^2, xy)$.

::: figure fig:pdec-ass-supp {fig=a7-pdec-ass-supp width=0.85}
Bên trái, giá của $k[x, y]/(x^2, xy)$ trong $\operatorname{Spec} k[x, y]$: mọi iđêan nguyên tố chứa $(x)$, tức là điểm tổng quát của đường thẳng $x = 0$ và các điểm đóng của nó. Bên phải, hai iđêan nguyên tố liên kết của nó: điểm tổng quát $(x)$ của đường thẳng, và gốc tọa độ $(x, y)$, là điểm nhúng.
:::

## Các iđêan nguyên tố của một phân tích

::: proposition prop:pdec-ass-decomposition (Các căn là các iđêan nguyên tố liên kết)
Cho $A$ là Noether và $I = \mathfrak{q}_1 \cap \dots \cap \mathfrak{q}_r$ là một phân tích nguyên sơ tối tiểu, với $\mathfrak{p}_i = \operatorname{rad}(\mathfrak{q}_i)$. Khi đó $\operatorname{Ass}(A/I) = \{\mathfrak{p}_1, \dots, \mathfrak{p}_r\}$.
:::

::: proof
Nếu $(I : x)$ là nguyên tố thì nó bằng căn của nó, nên nó là một $\mathfrak{p}_i$ nào đó theo @thm:pdec-first-uniqueness. Ngược lại, cố định $i$ và chọn $x_i \in \bigcap_{j \neq i} \mathfrak{q}_j$ với $x_i \notin \mathfrak{q}_i$. Khi đó $(I : x_i) = (\mathfrak{q}_i : x_i)$ là $\mathfrak{p}_i$-nguyên sơ theo @lem:pdec-colon-primary. Theo @prop:nart-radical-power, nó chứa $\mathfrak{p}_i^n$ với một $n \ge 1$ nào đó, nên $\mathfrak{p}_i^n x_i \subseteq I$. Lấy $n$ nhỏ nhất như vậy, và lấy $y \in \mathfrak{p}_i^{n - 1} x_i$ với $y \notin I$, trong đó $\mathfrak{p}_i^0 = A$. Khi đó $\mathfrak{p}_i y \subseteq I$, và $y \notin \mathfrak{q}_i$, vì $y$ nằm trong mọi $\mathfrak{q}_j$ khác. Vậy $(I : y) = (\mathfrak{q}_i : y)$ là $\mathfrak{p}_i$-nguyên sơ và chứa $\mathfrak{p}_i$. Do đó $(I : y) = \mathfrak{p}_i$.
:::

::: lean prop:pdec-ass-decomposition
:::

Vậy với $I = (x^2, xy)$, ta có $\operatorname{Ass}(A/I) = \{(x), (x, y)\}$, đúng như @ex:pdec-ass-xy đã dự đoán. Trong $\mathbb{Z}/12$, mệnh đề cho lại @ex:pdec-ass-z12.

::: check chk:pdec-associated
1. Tìm $\operatorname{Ass} \mathbb{Z}/8$ và $\operatorname{Ass} (\mathbb{Z} \oplus \mathbb{Z}/6)$.
2. Những lớp nào trong $k[x, y]/(x^2, xy)$ có linh hóa tử $(x, y)$?
3. Phần tử $1 + x$ có là ước của không trong $k[x, y]/(x^2, xy)$ không?
:::
