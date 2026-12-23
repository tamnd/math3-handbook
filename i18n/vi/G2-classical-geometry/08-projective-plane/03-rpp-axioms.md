---
title: Tiên đề và mặt phẳng hữu hạn
source: content/G2-classical-geometry/08-projective-plane/03-rpp-axioms.md
source_hash: "27188ae0"
translator: agent
reviewed_by: ""
---

Mặt phẳng $\mathbf{P}^2(F)$ có ba tính chất chỉ dùng điểm, đường thẳng và quan hệ liên thuộc. Ta lấy chúng làm tiên đề, như Chương 1 đã làm với các hình học liên thuộc.

::: definition def:rpp-projective-plane (Mặt phẳng xạ ảnh)
Một **mặt phẳng xạ ảnh** là một tập điểm và một tập đường thẳng, với một quan hệ “điểm $P$ nằm trên đường thẳng $\ell$”, sao cho:

- P1: hai điểm phân biệt bất kỳ nằm trên đúng một đường thẳng;
- P2: hai đường thẳng phân biệt bất kỳ gặp nhau tại đúng một điểm;
- P3: có bốn điểm, không có ba điểm nào nằm trên một đường thẳng.

Một **mặt phẳng xạ ảnh hữu hạn** là một mặt phẳng xạ ảnh có hữu hạn điểm.
:::

::: lean def:rpp-projective-plane
:::

Một mặt phẳng xạ ảnh là một hình học liên thuộc theo nghĩa của @def:hax-incidence-geometry, vì @thm:rpp-counts dưới đây cho thấy mỗi đường thẳng có ít nhất ba điểm. Theo P2, nó không có đường song song. Mặt phẳng $\mathbf{P}^2(F)$ thỏa P1 và P2 theo @thm:rpp-join-meet. Với P3, lấy $[1 : 0 : 0]$, $[0 : 1 : 0]$, $[0 : 0 : 1]$ và $[1 : 1 : 1]$: ba điểm bất kỳ trong số đó có định thức $\pm 1$, nên theo @thm:rpp-collinear-det không có ba điểm nào thẳng hàng.

## Cấp và các phép đếm

::: theorem thm:rpp-counts (Các phép đếm trong một mặt phẳng xạ ảnh)
Trong một mặt phẳng xạ ảnh, mọi đường thẳng có cùng số điểm. Nếu số này hữu hạn, viết nó là $n + 1$. Khi đó $n \ge 2$, và:

1. mỗi điểm nằm trên $n + 1$ đường thẳng;
2. có $n^2 + n + 1$ điểm;
3. có $n^2 + n + 1$ đường thẳng.
:::

::: proof
Cho $A$, $B$, $C$, $D$ là bốn điểm của P3. Trước hết, đường thẳng $AB$ có một điểm thứ ba. Các đường thẳng $AB$ và $CD$ gặp nhau tại một điểm $E$ theo P2. Nếu $E = A$, thì $A$ nằm trên $CD$, và $A$, $C$, $D$ thẳng hàng, điều này sai. Tương tự, $E \ne B$.

Tiếp theo, cho $\ell \ne m$ là hai đường thẳng. Ta tìm một điểm $X$ không nằm trên đường nào trong hai đường. Nếu một trong các điểm $A$, $B$, $C$, $D$ không nằm trên đường nào, ta lấy điểm đó. Nếu không, mỗi điểm trong bốn điểm nằm trên $\ell$ hoặc trên $m$. Mỗi đường thẳng trong hai đường chứa nhiều nhất hai điểm trong số đó, nên mỗi đường chứa đúng hai điểm và không điểm nào nằm trên cả hai. Giả sử $\ell = AB$ và $m = CD$. Cho $X$ là điểm chung của $AC$ và $BD$. Nếu $X$ nằm trên $AB$, thì nó là $A$, điểm chung của $AB$ và $AC$, và khi đó $A$ nằm trên $BD$. Điều này sai, và tương tự $X$ không nằm trên $CD$.

Với một điểm $P$ trên $\ell$, đường thẳng $XP$ gặp $m$ tại một điểm $P'$. Cùng quy tắc đó từ $m$ sang $\ell$ đảo ngược $P \mapsto P'$, nên ánh xạ này là một song ánh từ $\ell$ lên $m$. Vậy mọi đường thẳng có cùng số điểm $n + 1$, và $n + 1 \ge 3$ theo bước đầu tiên.

(1) Cho $P$ là một điểm. Một trong các đường thẳng $AB$, $AC$, $BC$ không đi qua $P$: nếu cả ba đều chứa $P$, thì $AB$ và $AC$ có chung $A$ và $P$, nên $P = A$, và tương tự $P = B$. Cho $\ell$ là một đường thẳng như vậy. Mỗi đường thẳng qua $P$ gặp $\ell$ tại một điểm, và mỗi điểm $Q$ của $\ell$ cho đường thẳng $PQ$. Vậy các đường thẳng qua $P$ tương ứng với $n + 1$ điểm của $\ell$.

(2) Mỗi điểm khác $P$ nằm trên đúng một trong $n + 1$ đường thẳng qua $P$, và mỗi đường thẳng đó chứa $n$ điểm khác $P$. Vậy có $1 + (n + 1)n = n^2 + n + 1$ điểm.

(3) Đếm các cặp gồm một điểm và một đường thẳng qua nó. Với $L$ đường thẳng, ta được $L(n + 1) = (n^2 + n + 1)(n + 1)$.
:::

::: lean thm:rpp-counts
:::

::: definition def:rpp-order (Cấp của một mặt phẳng xạ ảnh)
**Cấp của mặt phẳng xạ ảnh** có hữu hạn điểm là số $n$ của @thm:rpp-counts, nhỏ hơn số điểm trên một đường thẳng một đơn vị.
:::

::: lean def:rpp-order
:::

Với một trường $\mathbb{F}_q$ có $q$ phần tử, một đường thẳng của $\mathbf{P}^2(\mathbb{F}_q)$ là một không gian con có số chiều $2$. Nó có $q^2 - 1$ vectơ khác không, và mỗi điểm có $q - 1$ vectơ trong số đó, nên đường thẳng có $q + 1$ điểm. Vậy $\mathbf{P}^2(\mathbb{F}_q)$ có cấp $q$ và có $q^2 + q + 1$ điểm.

::: proposition prop:rpp-fano (Mặt phẳng Fano) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
Mặt phẳng $\mathbf{P}^2(\mathbb{F}_2)$ có bảy điểm và bảy đường thẳng. Các đường thẳng của nó là các bộ ba $\{ u, v, u + v \}$ gồm các vectơ khác không của $\mathbb{F}_2^3$, và nó đẳng cấu với **mặt phẳng Fano** của @fig:hax-fano. Mỗi mặt phẳng xạ ảnh cấp $2$ đều đẳng cấu với nó.
:::

::: proof
Trên $\mathbb{F}_2$, vô hướng khác không duy nhất là $1$, nên các điểm là bảy vectơ khác không. Đường thẳng qua $u$ và $v$ là không gian con $\{ 0, u, v, u + v \}$, nên các điểm của nó là $u$, $v$ và $u + v$. @fig:rpp-fano đặt bảy vectơ lên mặt phẳng Fano của Chương 1 sao cho mỗi đường thẳng trong bảy đường thẳng của nó là một bộ ba như vậy. Khẳng định cuối cùng là @exr:rpp-order-two.
:::

::: figure fig:rpp-fano {fig=g2-rpp-fano width=0.45}
Mặt phẳng Fano như $\mathbf{P}^2(\mathbb{F}_2)$. Mỗi điểm là một vectơ khác không của $\mathbb{F}_2^3$, viết thành ba chữ số nhị phân. Ba điểm thẳng hàng khi và chỉ khi tổng các vectơ của chúng bằng $0$: đường tròn chứa $011$, $101$ và $110$.
:::

Những số nào là cấp của các mặt phẳng xạ ảnh? Mỗi lũy thừa của số nguyên tố $q$ là một cấp như vậy, nhờ $\mathbf{P}^2(\mathbb{F}_q)$. Richard Bruck và Herbert Ryser chứng minh một điều kiện vào năm 1949 [@bruck1949]. Cho $n$ chia cho $4$ dư $1$ hoặc $2$. Nếu có một mặt phẳng cấp $n$ thì $n$ là tổng của hai bình phương. Vậy không có mặt phẳng cấp $6$. Cấp $10$ vượt qua phép kiểm tra này, và một cuộc tìm kiếm dài bằng máy tính do Clement Lam công bố năm 1991 cho thấy không có mặt phẳng cấp $10$ [@lam1991]. Chưa ai biết có mặt phẳng cấp $12$ hay không.

## Từ afin sang xạ ảnh và ngược lại

Mặt phẳng mở rộng của @def:rpp-point-at-infinity nối hai loại mặt phẳng.

::: theorem thm:rpp-affine-completion (Mặt phẳng afin và mặt phẳng xạ ảnh) {lean="none: chứng minh dài và được để lại cho một lượt sau"}
1. Với mỗi mặt phẳng afin $A$, mặt phẳng mở rộng $\bar{A}$ là một mặt phẳng xạ ảnh. Nếu $A$ có cấp $n$, thì $\bar{A}$ có cấp $n$.
2. Cho $\ell$ là một đường thẳng của một mặt phẳng xạ ảnh $\Pi$. Các điểm không nằm trên $\ell$, cùng với các đường thẳng $m \ne \ell$ thu hẹp về các điểm này, tạo thành một mặt phẳng afin, và mặt phẳng mở rộng của nó đẳng cấu với $\Pi$.
:::

::: proof
(1) Ta kiểm tra P1. Hai điểm $P$, $Q$ của $A$ nằm trên đường thẳng $\overline{PQ}$. Mỗi đường thẳng khác của $\bar{A}$ qua chúng sẽ là $\bar{m}$ với $P$ và $Q$ nằm trên $m$, nên $m = PQ$. Một điểm $P$ của $A$ và một lớp đường song song $c$ nằm trên $\bar{m}$, trong đó $m$ là đường thẳng của $c$ qua $P$. Có đúng một đường thẳng như vậy, theo tiên đề song song. Hai điểm ở vô cực chỉ nằm trên đường thẳng ở vô cực, vì mỗi $\bar{m}$ có một điểm ở vô cực.

Với P2, cho $\bar{\ell} \ne \bar{m}$. Nếu $\ell \parallel m$, chúng chỉ gặp nhau tại lớp của chúng. Nếu không, chúng gặp nhau tại một điểm của $A$, và các lớp của chúng khác nhau. Đường thẳng $\bar{\ell}$ chỉ gặp đường thẳng ở vô cực tại lớp của $\ell$. Với P3, cho $X$, $Y$, $Z$ là ba điểm không thẳng hàng của $A$. Đường song song với $XY$ qua $Z$ và đường song song với $XZ$ qua $Y$ gặp nhau tại một điểm $W$, vì các đường thẳng song song với $XY$ và với $XZ$ không thể song song với nhau. Một phép kiểm tra ngắn cho thấy $W$ không nằm trên đường nào trong các đường thẳng $XY$, $XZ$, $YZ$. Nếu $A$ có cấp $n$, mỗi đường thẳng có $n$ điểm và nhận thêm một điểm, nên $\bar{A}$ có cấp $n$. Phần 2 là @exr:rpp-affine-minus-line.
:::

Các mặt phẳng afin hữu hạn và các mặt phẳng xạ ảnh hữu hạn đi theo cặp: có một mặt phẳng xạ ảnh cấp $n$ khi và chỉ khi có một mặt phẳng afin cấp $n$.

::: example ex:rpp-moulton-plane (Mặt phẳng Moulton)
Các điểm của mặt phẳng Moulton là các điểm của $\mathbb{R}^2$. Các đường thẳng của nó là các đường thẳng đứng và các đường thẳng thông thường có hệ số góc $m \ge 0$. Một đường thẳng có hệ số góc âm bị bẻ gãy tại nơi nó cắt trục $x$: với $m < 0$ và mỗi $a$, tập các điểm với $y = m(x - a)$ khi $y \ge 0$ và $y = (m/2)(x - a)$ khi $y \le 0$ là một đường thẳng. Năm 1902, Forest Ray Moulton chứng minh rằng đây là một mặt phẳng afin [@moulton1902]. Mặt phẳng mở rộng của nó là một mặt phẳng xạ ảnh, và @thm:rpp-moulton cho thấy nó không phải là $\mathbf{P}^2(F)$ với bất kỳ trường $F$ nào.
:::

::: check chk:rpp-axioms
1. Một đường thẳng của $\mathbf{P}^2(\mathbb{F}_5)$ có bao nhiêu điểm, và mặt phẳng có bao nhiêu điểm?
2. Trong @fig:rpp-fano, đường thẳng nào chứa các điểm $100$ và $011$, và điểm thứ ba của nó là gì?
3. Một mặt phẳng afin có $25$ điểm. Mặt phẳng mở rộng của nó có bao nhiêu điểm và bao nhiêu đường thẳng?
:::
