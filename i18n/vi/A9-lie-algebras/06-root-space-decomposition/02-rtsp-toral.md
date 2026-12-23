---
title: "Đại số con xuyến"
source: content/A9-lie-algebras/06-root-space-decomposition/02-rtsp-toral.md
source_hash: "9f67a003"
translator: agent
reviewed_by: ""
---

Các ma trận đường chéo trong $\mathfrak{sl}_3$ giao hoán với nhau, và mỗi ma trận tác động lên $\mathfrak{sl}_3$ bằng một toán tử chéo hóa được. Trong một $L$ tổng quát không có ma trận nào để nhìn vào. Ta chỉ đòi hỏi tính chất thứ hai, và tính chất thứ nhất suy ra từ đó.

## Các đại số con gồm các phần tử nửa đơn

::: definition def:rtsp-toral (Đại số con xuyến)
Cho $L$ là một đại số Lie nửa đơn trên $\mathbb{C}$. Một **đại số con xuyến** của $L$ là một đại số con $T$ sao cho mọi phần tử của $T$ là một [[semisimple-element-lie|phần tử nửa đơn]] của $L$. Một đại số con xuyến tối đại là một đại số con xuyến không nằm trong đại số con xuyến nào lớn hơn.
:::

::: lean def:rtsp-toral
:::

Vậy $\operatorname{ad} x : L \to L$ chéo hóa được với mọi $x \in T$. Tên gọi đến từ các nhóm ma trận, ở đó tập các ma trận đường chéo khả nghịch được gọi là một xuyến.

::: proposition prop:rtsp-toral-abelian (Các đại số con xuyến abel) {lean="none: Mathlib has no toral subalgebras; it works with Cartan subalgebras instead"}
Cho $T$ là một đại số con xuyến của một đại số Lie nửa đơn $L$ trên $\mathbb{C}$. Khi đó $[x, y] = 0$ với mọi $x, y \in T$.
:::

::: proof
Cho $x \in T$. Toán tử $\operatorname{ad} x$ chéo hóa được trên $L$ và đưa $T$ vào $T$. Vậy hạn chế của nó lên $T$ chéo hóa được (@lem:inv-restriction-diagonalizable). Ta chỉ ra rằng mọi trị riêng của hạn chế này là $0$. Khi đó $\operatorname{ad} x$ bằng $0$ trên $T$, và đây là khẳng định.

Cho $y \in T$ khác không với $[x, y] = ay$ với một $a \in \mathbb{C}$ nào đó. Khi đó $(\operatorname{ad} y)(x) = -ay$ và $(\operatorname{ad} y)^2(x) = [y, -ay] = 0$. Toán tử $\operatorname{ad} y$ cũng chéo hóa được, vì $y \in T$. Một toán tử chéo hóa được $S$ có $\ker S^2 = \ker S$. Vậy $(\operatorname{ad} y)(x) = 0$, tức là $ay = 0$. Vì $y \neq 0$, $a = 0$.
:::

::: example ex:rtsp-toral-sl2 (Các đường thẳng trong $\mathfrak{sl}_2$)
Theo @ex:ssla-sl2-types, một phần tử $x$ của $\mathfrak{sl}_2(\mathbb{C})$ nửa đơn khi $\det x \neq 0$, và cả khi $x = 0$. Vậy đường thẳng $\mathbb{C}x$ là đại số con xuyến khi $\det x \neq 0$. Ví dụ, $\mathbb{C}h$ và $\mathbb{C}(e + f)$ là các đại số con xuyến. Đường thẳng $\mathbb{C}e$ thì không, vì $\operatorname{ad} e$ lũy linh và khác $0$.

Không có đại số con xuyến $T$ nào lớn hơn. Nó sẽ chứa hai phần tử độc lập $x$ và $y$, và chúng giao hoán. Nhưng trong $\mathfrak{sl}_2$ các phần tử giao hoán với $x \neq 0$ là các bội của $x$. Với $x = ae + bh + cf$ có $a \neq 0$ và $y = pe + qh + rf$, phương trình $[x, y] = 0$ nói rằng $2(bp - aq) = 0$, $ar - cp = 0$ và $2(cq - br) = 0$. Vậy $q = bp/a$ và $r = cp/a$, tức là $y = (p/a)x$. Các trường hợp $b \neq 0$ và $c \neq 0$ tương tự.
:::

::: pitfall pit:rtsp-toral-span (Các phần tử nửa đơn không lập thành một không gian con)
Không gian sinh bởi các phần tử nửa đơn có thể chứa những phần tử không nửa đơn. Trong $\mathfrak{sl}_2$ các phần tử $h$ và $h + 2e$ có định thức $-1$, nên cả hai nửa đơn. Hiệu của chúng là $-2e$, một phần tử ad-lũy linh. Điều kiện của @def:rtsp-toral đặt lên mọi phần tử của $T$, và chỉ kiểm tra trên một cơ sở là không đủ. Kiểm tra như vậy là đủ khi các phần tử của cơ sở giao hoán với nhau (@prop:rtsp-commuting-toral).
:::

Để kiểm tra trên các phần tử giao hoán, ta cần một cơ sở gồm các vectơ riêng chung cho nhiều hơn hai toán tử. Trường hợp hai toán tử là @thm:inv-simultaneous-diagonal.

::: lemma lem:rtsp-common-basis (Nhiều toán tử giao hoán) {lean="none: simultaneous diagonalization of a family of commuting operators in the book form; Mathlib states it differently"}
Cho $S_1, \dots, S_r$ là các toán tử chéo hóa được trên một không gian hữu hạn chiều $V$ trên $\mathbb{C}$, với $S_iS_j = S_jS_i$ với mọi $i, j$. Khi đó $V$ có một cơ sở mà các vectơ của nó là vectơ riêng của mọi $S_i$.
:::

::: proof
Ta dùng quy nạp theo $r$. Với $r = 1$ đây là định nghĩa của chéo hóa được. Với $r > 1$, cho $V = E_1 \oplus \dots \oplus E_s$ là cách tách thành các không gian riêng của $S_r$. Mỗi $E_j$ bất biến dưới $S_1, \dots, S_{r-1}$ (@prop:inv-commuting-eigenspaces), và các hạn chế của chúng lên $E_j$ chéo hóa được (@lem:inv-restriction-diagonalizable). Theo quy nạp mỗi $E_j$ có một cơ sở gồm các vectơ riêng chung của $S_1, \dots, S_{r-1}$. Chúng cũng là vectơ riêng của $S_r$, vì chúng nằm trong $E_j$. Các cơ sở của $E_1, \dots, E_s$ gộp lại thành một cơ sở của $V$.
:::

::: proposition prop:rtsp-commuting-toral (Các phần tử nửa đơn giao hoán) {lean="none: needs toral subalgebras, which Mathlib does not have"}
Cho $x_1, \dots, x_r$ là các phần tử nửa đơn của $L$ giao hoán với nhau. Khi đó không gian sinh bởi chúng là một đại số con xuyến. Nếu $T$ là một đại số con xuyến và $x \in L$ nửa đơn với $[x, T] = 0$, thì $T + \mathbb{C}x$ là một đại số con xuyến.
:::

::: proof
Không gian sinh là một đại số con, vì mọi móc trong nó bằng $0$. Các toán tử $\operatorname{ad} x_i$ chéo hóa được, và chúng giao hoán vì $[\operatorname{ad} x_i, \operatorname{ad} x_j] = \operatorname{ad}[x_i, x_j] = 0$. Trong một cơ sở gồm các vectơ riêng chung (@lem:rtsp-common-basis) mọi $\operatorname{ad}(c_1x_1 + \dots + c_rx_r)$ là đường chéo. Vậy mọi phần tử của không gian sinh nửa đơn. Với khẳng định thứ hai, ta lấy một cơ sở của $T$ cùng với $x$. Các phần tử này giao hoán theo @prop:rtsp-toral-abelian và giả thiết.
:::

## Có một đại số con xuyến khác không

Đại số con $0$ là đại số con xuyến, nên có các đại số con xuyến. Ta cần nhiều hơn.

::: lemma lem:rtsp-toral-exists (Sự tồn tại) {lean="none: needs toral subalgebras and the abstract Jordan decomposition; Mathlib has neither"}
Mọi đại số Lie nửa đơn $L$ trên $\mathbb{C}$ có một đại số con xuyến khác không. Vậy các đại số con xuyến tối đại của nó khác $0$.
:::

::: proof
Giả sử có một $x \in L$ có phần nửa đơn $x_s \neq 0$. Khi đó $\mathbb{C}x_s$ là một đại số con xuyến, và nó khác $0$.

Bây giờ giả sử $x_s = 0$ với mọi $x \in L$. Khi đó $x = x_n$, nên $\operatorname{ad} x$ lũy linh với mọi $x$. Theo @thm:nsol-engel, $L$ là một đại số Lie lũy linh. Vậy $L$ giải được (@prop:nsol-nilpotent-solvable), và $\operatorname{Rad} L = L \neq 0$. Điều này mâu thuẫn với tính nửa đơn của $L$.

Với khẳng định cuối, cho $T \neq 0$ là một đại số con xuyến. Trong các đại số con xuyến chứa $T$, một đại số con có số chiều lớn nhất là tối đại, và nó khác $0$. Một đại số con xuyến tối đại bằng $0$ sẽ nằm trong $T$ và sẽ không tối đại.
:::

::: example ex:rtsp-toral-sl3 (Hai đại số con xuyến của $\mathfrak{sl}_3$)
Đường thẳng của $z = \operatorname{diag}(1, 1, -2)$ là một đại số con xuyến. Nó không tối đại, vì nó nằm trong mặt phẳng $H$ gồm mọi ma trận đường chéo có vết $0$. Các phần tử của $\mathfrak{sl}_3$ giao hoán với $z$ là các ma trận có một khối $2 \times 2$ và một khối $1 \times 1$. Chúng lập thành một không gian có số chiều $4$ chứa $E_{12}$. Các phần tử giao hoán với cả $H$ là các ma trận đường chéo, theo @eq:rtsp-diagonal. Vậy không có gì ngoài $H$ giao hoán với $H$, và theo @prop:rtsp-toral-abelian $H$ là một đại số con xuyến tối đại.
:::

Trong cả hai ví dụ, đại số con xuyến tối đại chứa mọi phần tử giao hoán với nó. Mục 6.4 chứng minh điều này cho mọi $L$.

::: check chk:rtsp-toral
1. Đường thẳng của $E_{12} + E_{21}$ trong $\mathfrak{sl}_3(\mathbb{C})$ có là đại số con xuyến không?
2. Đường thẳng của $E_{12} + E_{33} - E_{11}$ trong $\mathfrak{sl}_3(\mathbb{C})$ có là đại số con xuyến không?
3. Cho $L = L_1 \oplus L_2$ là một tổng của hai iđêan nửa đơn, với các đại số con xuyến $T_1 \subseteq L_1$ và $T_2 \subseteq L_2$. $T_1 \oplus T_2$ có là đại số con xuyến không?
:::
