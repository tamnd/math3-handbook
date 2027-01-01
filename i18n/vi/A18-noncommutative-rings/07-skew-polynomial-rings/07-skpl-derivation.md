---
title: "Đạo hàm và vành đơn"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/07-skpl-derivation.md
source_hash: "8b9e8abf"
translator: agent
reviewed_by: ""
---

Một vành toán tử vi phân $R[x; \delta]$ trên một $\mathbb{Q}$-đại số là đơn khi $R$ không có iđêan thực sự khác không nào ổn định qua $\delta$ và $\delta$ không là đạo hàm trong. Điều này cho một chứng minh thứ hai rằng các đại số Weyl là đơn.

## Hai điều kiện

Trong mục này, $R$ là một vành, $\delta$ là một đạo hàm của $R$, và $S = R[x; \delta]$, nên $x r = r x + \delta(r)$. Một iđêan $J$ của $R$ là một $\delta$-iđêan nếu $\delta(J) \subseteq J$. Vành $R$ là $\delta$-đơn nếu $R \neq 0$ và các $\delta$-iđêan duy nhất của nó là $0$ và $R$. Đạo hàm $\delta$ là đạo hàm trong nếu có $a \in R$ sao cho $\delta(r) = a r - r a$ với mọi $r \in R$. Ta giữ dấu này trong cả chương.

Phép quy nạp theo $n$ cho quy tắc Leibniz trong $S$:
$$ \begin{aligned} x^n r &= \sum_{m=0}^{n} \binom{n}{m} \delta^m(r) \, x^{n-m} \\ &= r x^n + n \, \delta(r) \, x^{n-1} + (\text{các số hạng bậc} < n - 1) . \end{aligned} $$ {#eq:skpl-leibniz}
Bước quy nạp nhân với $x$ ở bên trái, rồi dùng $x \, \delta^m(r) = \delta^m(r) x + \delta^{m+1}(r)$ và quy tắc Pascal.

Cả hai điều kiện đều cần để $S$ là đơn. Nếu $J$ là một $\delta$-iđêan với $0 \neq J \neq R$, thì tập $J[x]$ các phần tử $\sum_i j_i x^i$ với mọi $j_i \in J$ là một iđêan của $S$. Tập này đóng với phép nhân bên trái với $x$, vì $x j x^i = j x^{i+1} + \delta(j) x^i$, và đóng với phép nhân bên phải với $r \in R$, theo @eq:skpl-leibniz. Nó là iđêan thực sự và khác không. Nếu $\delta(r) = a r - r a$, thì $z = x - a$ thỏa mãn $z r = r x + \delta(r) - a r = r x - r a = r z$, và $z x = x z$ vì $x a = a x + \delta(a) = a x$. Vậy $z$ thuộc tâm, và $S z$ là một iđêan. Hệ số cao nhất của $g z$ là hệ số cao nhất của $g$, nên mọi phần tử khác không của $S z$ có bậc $\geq 1$, và $1 \notin S z$. Vậy $S z$ là một iđêan thực sự khác không.

## Định lý

::: theorem thm:skpl-derivation-simple (Vành toán tử vi phân đơn) {lean="none: Mathlib has no ring R[x; δ] with a derivation"}
Cho $R$ là một vành trong đó $n \cdot 1$ khả nghịch với mọi số nguyên $n \geq 1$, tức là một $\mathbb{Q}$-đại số. Cho $\delta$ là một đạo hàm của $R$. Nếu $R$ là $\delta$-đơn và $\delta$ không là đạo hàm trong, thì $R[x; \delta]$ là một vành đơn.
:::

::: proof
Cho $S = R[x; \delta]$. Vì $R \neq 0$, ta cũng có $S \neq 0$. Cho $I \neq 0$ là một iđêan của $S$, và cho $n$ là bậc nhỏ nhất của các phần tử khác không của $I$. Cho $L$ là tập các hệ số cao nhất của các phần tử bậc $n$ của $I$, cùng với $0$.

*$L$ là một $\delta$-iđêan.* Cho $f = \sum_{i \leq n} a_i x^i \in I$. Như trong chứng minh của @thm:skpl-hilbert, các phần tử $f + g$ và $r f$ cho thấy $L$ đóng với phép cộng và phép nhân bên trái. Vì $\sigma = 1$, phần tử $f r$ có bậc $\leq n$, và hệ số của $x^n$ trong nó là $a_n r$, theo @eq:skpl-leibniz. Vậy $L$ là một iđêan của $R$. Tiếp theo,
$$ x f - f x = \sum_{i \leq n} \bigl( a_i x + \delta(a_i) \bigr) x^i - \sum_{i \leq n} a_i x^{i+1} = \sum_{i \leq n} \delta(a_i) \, x^i \in I . $$
Hệ số của $x^n$ trong phần tử này là $\delta(a_n)$, nên $\delta(L) \subseteq L$. Vì $L \neq 0$ và $R$ là $\delta$-đơn, ta có $L = R$, và $1 \in L$. Vậy $I$ chứa một phần tử $f$ bậc $n$ có hệ số cao nhất $1$.

*Trường hợp $n = 0$.* Khi đó $f = 1 \in I$, và $I = S$.

*Trường hợp $n \geq 1$.* Viết $f = x^n + c \, x^{n-1} + f_1$ với $c \in R$, và $f_1$ bằng $0$ hoặc có bậc $< n - 1$. Với $r \in R$, phần tử $f r - r f$ thuộc $I$. Theo @eq:skpl-leibniz,
$$ f r - r f = \bigl( n \, \delta(r) + c r - r c \bigr) x^{n-1} + (\text{các số hạng bậc} < n - 1) . $$
Phần tử này có bậc $< n$, nên nó bằng $0$ theo cách chọn $n$. Do đó $n \, \delta(r) = r c - c r$ với mọi $r$. Cho $a = -n^{-1} c$, trong đó $n^{-1}$ là nghịch đảo của $n \cdot 1$, một phần tử thuộc tâm. Khi đó $a r - r a = n^{-1} (r c - c r) = \delta(r)$, nên $\delta$ là đạo hàm trong. Điều này mâu thuẫn với giả thiết, nên $n = 0$ và $I = S$.
:::

Giả thiết về các số nguyên là cần thiết. Trong đặc số $p > 0$, phần tử $x^p$ có thể thuộc tâm, và @exr:skpl-char-p cho một vành $\delta$-đơn, với $\delta$ không là đạo hàm trong, sao cho $R[x; \delta]$ không đơn.

## Một lần nữa về các đại số Weyl

::: example ex:skpl-weyl-simple (Các đại số Weyl là đơn)
Cho $k$ là một trường có đặc số $0$. Theo @eq:skpl-weyl-iterated, $A_n = R[\partial_n; \delta]$ với $R = A_{n-1}[x_n]$ và $\delta = \partial / \partial x_n$. Ta chỉ ra rằng $A_n$ là đơn, bằng quy nạp theo $n \geq 1$, bắt đầu từ $A_0 = k$.

*$R$ là $\delta$-đơn.* Ta có $R \neq 0$. Cho $J \neq 0$ là một $\delta$-iđêan, và cho $g \in J$ là một phần tử khác không có bậc nhỏ nhất $m$ theo $x_n$, với hệ số cao nhất $b \in A_{n-1}$. Nếu $m \geq 1$, thì $\delta(g) \in J$ có bậc $m - 1$ và hệ số cao nhất $m b \neq 0$, vì $m$ khả nghịch trong $k$. Điều này mâu thuẫn với cách chọn $g$, nên $m = 0$ và $g \in A_{n-1}$. Khi đó $J \cap A_{n-1}$ là một iđêan khác không của $A_{n-1}$. Vành này là đơn theo giả thiết quy nạp, nên $1 \in J$ và $J = R$.

*$\delta$ không là đạo hàm trong.* Nếu $\delta(r) = a r - r a$ với mọi $r$, thì $1 = \delta(x_n) = a x_n - x_n a = 0$, vì $x_n$ thuộc tâm của $R$. Nhưng $1 \neq 0$ trong $R$.

Vậy $A_n$ là đơn theo @thm:skpl-derivation-simple. Đây là phần 2 của @thm:weya-simple, với một chứng minh mới. Với $\sigma = 1$, bằng cùng phép quy nạp, @thm:skpl-hilbert và @prop:skpl-domain cho thấy $A_n$ là Noether trái, Noether phải và là một miền, trong mọi đặc số. Đó là các khẳng định của @thm:weya-noetherian và phần 1 của @thm:weya-simple. Vành $R = A_{n-1}[x_n]$ là Noether và là một miền theo trường hợp $\delta = 0$ của cùng các kết quả này.
:::

::: check chk:skpl-derivation

1. Tìm mọi $\delta$-iđêan của $k[x]$ với $\delta = x \, d/dx$, trong đặc số $0$.
2. Cho $R = M_2(k)$ và $\delta(r) = e r - r e$ với $e = \bigl( \begin{smallmatrix} 1 & 0 \\ 0 & 0 \end{smallmatrix} \bigr)$. Tìm một phần tử thuộc tâm bậc $1$ của $R[x; \delta]$.
:::
