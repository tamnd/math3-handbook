---
title: "Hai tam giác đồng dạng cùng hướng"
source: content/G24-olympiad-geometry/06-homothety-spiral/05-hmt-same-sense.md
source_hash: "b874c6f3"
translator: agent
reviewed_by: ""
---

Ta giữ cách viết điểm bằng số phức của @sec:hmt-spiral. Cho $ABC$ và $A'B'C'$ là hai tam giác. Chúng được gọi là *đồng dạng cùng hướng* khi
$$ \frac{c' - a'}{b' - a'} = \frac{c - a}{b - a} . $$ {#eq:hmt-same-sense}
Hai vế có cùng môđun, nên $\lvert A'C' \rvert / \lvert A'B' \rvert = \lvert AC \rvert / \lvert AB \rvert$. Hai vế có cùng acgumen, nên góc quay từ $A'B'$ đến $A'C'$ bằng góc quay từ $AB$ đến $AC$, theo môđun $360^\circ$. Theo @thm:smr-sas, hai tam giác đồng dạng, và góc quay tại $A$ có cùng chiều trong cả hai tam giác.

Đẳng thức @eq:hmt-same-sense đúng khi và chỉ khi có một phép biến hình $f(z) = wz + v$ với $w \ne 0$ biến $A$, $B$, $C$ lần lượt thành $A'$, $B'$, $C'$. Thật vậy, đặt $w = (b' - a')/(b - a)$ và $v = a' - wa$. Khi đó $f(A) = A'$ và $f(B) = B'$, còn $f(C) = a' + w(c - a)$. Số này là $c'$ khi và chỉ khi @eq:hmt-same-sense đúng. Với $w \ne 1$, phép biến hình $f$ là một phép đồng dạng xoắn, và với $w = 1$, nó là một phép tịnh tiến.

::: theorem thm:hmt-same-sense (Các điểm chia theo cùng một tỉ số) {lean="none: G24 không viết Lean; chứng minh là một phép tính với số phức"}
Cho $ABC$ và $A'B'C'$ là hai tam giác đồng dạng cùng hướng, và cho $f(z) = wz + v$ biến $A$, $B$, $C$ lần lượt thành $A'$, $B'$, $C'$. Với một số thực $t$, đặt $A_t = (1 - t)A + tA'$, và định nghĩa $B_t$ và $C_t$ theo cùng cách đó.

(a) Nếu $t(w - 1) \ne -1$ thì $A_tB_tC_t$ là một tam giác đồng dạng cùng hướng với $ABC$.

(b) Nếu $t(w - 1) = -1$ thì $w$ là số thực, $w \ne 1$ và $t = 1/(1 - w)$. Khi đó $f$ là phép vị tự có tỉ số $w$ và tâm $O$ với $o = v/(1 - w)$, và $A_t = B_t = C_t = O$.
:::

::: proof
Với mỗi điểm $Z$, ta có $(1 - t)z + t(wz + v) = \lambda z + tv$ với $\lambda = 1 + t(w - 1)$. Vậy phép biến hình $g(z) = \lambda z + tv$ biến $A$, $B$, $C$ lần lượt thành $A_t$, $B_t$, $C_t$. Nếu $\lambda \ne 0$ thì $(c_t - a_t)/(b_t - a_t) = (c - a)/(b - a)$, và số này không phải là số thực vì $A$, $B$, $C$ không thẳng hàng. Vậy $A_t$, $B_t$, $C_t$ không thẳng hàng (@eq:hmt-arg), và chúng tạo thành một tam giác đồng dạng cùng hướng với $ABC$. Bây giờ $\lambda = 0$ khi và chỉ khi $t(w - 1) = -1$. Vì $t$ là số thực nên điều này đòi hỏi $w$ là số thực, $w \ne 1$ và $t = 1/(1 - w)$. Khi đó $g$ biến mọi điểm thành cùng một điểm, ứng với số $tv = v/(1 - w) = o$.
:::

Với $t = \tfrac12$, ta được trung điểm của $AA'$, $BB'$, $CC'$. Chúng tạo thành một tam giác đồng dạng cùng hướng với $ABC$, trừ khi $w = -1$. Khi $w = -1$, $f$ là phép quay nửa vòng quanh $O$, và cả ba trung điểm đều là $O$.

::: check chk:hmt-same-sense
1. Cho $A = 0$, $B = 1$, $C = i$ và $f(z) = 2iz + 4$. Tìm $A'$, $B'$, $C'$ và trung điểm của $AA'$, $BB'$, $CC'$. Kiểm tra @eq:hmt-same-sense cho tam giác tạo bởi ba trung điểm.
2. Cho $f(z) = 3z + 2$. Với $t$ nào thì các điểm $A_t$, $B_t$, $C_t$ trùng nhau, và chúng trùng nhau tại đâu?
3. Vì sao phần (a) của định lý đúng với mọi $t$ khi $f$ là một phép tịnh tiến?
:::
