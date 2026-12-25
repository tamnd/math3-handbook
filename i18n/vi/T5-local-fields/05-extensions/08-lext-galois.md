---
title: "Các mở rộng Galois"
source: content/T5-local-fields/05-extensions/08-lext-galois.md
source_hash: "2f9da500"
translator: agent
reviewed_by: ""
---

Cho $K$ và $v$ như trong mục trước, và cho $L/K$ là một mở rộng Galois hữu hạn với nhóm $G$. Khi đó $G$ tác động lên các chỗ của $L$ nằm trên $v$. Với $\sigma \in G$ và một chỗ $w$, gọi $\sigma w$ là chỗ với
$$ \lvert x \rvert_{\sigma w} = \lvert \sigma^{-1}(x) \rvert_w . $$ {#eq:lext-action}
Vậy $\lvert \sigma(x) \rvert_{\sigma w} = \lvert x \rvert_w$, và $\sigma$ thác triển thành một đẳng cấu $L_w \to L_{\sigma w}$ trên $K_v$. [[decomposition-group|Nhóm phân rã]] của $w$ là $D_w = \{\sigma \in G : \sigma w = w\}$. Đối với một iđêan nguyên tố của một trường số, đây là nhóm đã gặp trong T2 (@def:ramk-decomposition).

::: theorem thm:lext-decomposition (Nhóm Galois và các chỗ) {lean="none: Mathlib có tác động bắc cầu lên các iđêan nguyên tố nằm trên một iđêan nguyên tố, nhưng không có tác động lên các chỗ và nhóm phân rã của các bổ sung đầy đủ"}
Cho $L/K$ là một mở rộng Galois hữu hạn với nhóm $G$, và cho $v$ là một chỗ không tầm thường của $K$.

1. Nhóm $G$ hoán vị các chỗ nằm trên $v$ một cách bắc cầu.
2. Với mỗi $w \mid v$, mở rộng $L_w/K_v$ là Galois. Mỗi $\sigma \in D_w$ thác triển thành một tự đẳng cấu của $L_w$, và điều này cho một đẳng cấu $D_w \cong \operatorname{Gal}(L_w/K_v)$.
3. Nếu $v$ rời rạc thì mọi chỗ nằm trên $v$ có cùng $e$ và cùng $f$. Gọi $g$ là số các chỗ nằm trên $v$, ta có $[L : K] = gef$ và $\lvert D_w \rvert = ef$.
:::

::: proof
1. Giả sử $w$ và $w'$ nằm trong hai quỹ đạo khác nhau. Lấy $c \in K$ với $\lvert c \rvert_v > 1$. Các chỗ khác nhau nằm trên $v$ không tương đương, nên theo @thm:labs-weak-approximation có $x \in L$ gần $0$ tại mọi chỗ $\sigma w$ và gần $c$ tại mọi chỗ $\sigma w'$. Ta chọn nó đủ gần để $\lvert x \rvert_{\sigma w} < 1$ và $\lvert x \rvert_{\sigma w'} > 1$ với mọi $\sigma \in G$. Đặt $y = \prod_{\sigma \in G} \sigma(x) = N_{L/K}(x)$. Khi đó
$$ \lvert y \rvert_w = \prod_{\sigma \in G} \lvert \sigma(x) \rvert_w = \prod_{\sigma \in G} \lvert x \rvert_{\sigma^{-1}w} < 1 , $$
và tương tự $\lvert y \rvert_{w'} > 1$. Nhưng $y \in K$, nên cả hai số đều là $\lvert y \rvert_v$. Đây là một mâu thuẫn.
2. Đặt $n = [L : K]$ và gọi $g$ là số các chỗ nằm trên $v$. Theo phần 1, mọi bổ sung đầy đủ $L_w$ đều đẳng cấu với nhau trên $K_v$, nên $[L_w : K_v] = n/g$ theo @thm:lext-tensor. Nhóm $D_w$ là nhóm ổn định của một điểm trong một quỹ đạo có độ dài $g$, nên $\lvert D_w \rvert = n/g$. Một phần tử $\sigma \in D_w$ bảo toàn giá trị tuyệt đối của $L$, nên nó thác triển thành đúng một tự đẳng cấu liên tục của $L_w$, và tự đẳng cấu này là ánh xạ đồng nhất trên $K_v$. Ánh xạ $D_w \to \operatorname{Aut}(L_w/K_v)$ là đơn ánh, vì $L \subseteq L_w$. Do đó $L_w$ có ít nhất $[L_w : K_v]$ tự đẳng cấu trên $K_v$. Vậy $L_w/K_v$ là Galois, và ánh xạ này là một đẳng cấu (@thm:ftgt-galois-equiv).
3. Các đẳng cấu $L_w \to L_{\sigma w}$ trên $K_v$ bảo toàn $e$ và $f$. Phần còn lại suy ra từ phần 3 của @cor:lext-local-norm.
:::

Như vậy, với mỗi chỗ, một mở rộng Galois của các trường số cho một mở rộng Galois của các trường địa phương. Nhóm của nó là một nhóm con của nhóm toàn cục, sai khác một phép liên hợp: $D_{\sigma w} = \sigma D_w\sigma^{-1}$. Đối với các iđêan nguyên tố của các trường số, ta còn biết cấu trúc của $D_w$ từ @prop:ramk-decomposition. Trong Chương 6, ta tìm cấu trúc đó cho mọi trường địa phương.

Nhóm này cũng cho ta các nhân tử của một đa thức. Cho $L$ là trường phân rã của một đa thức tách được $h \in K[x]$. Các nhân tử bất khả quy của $h(x)$ trên $K_v$ ứng với các quỹ đạo của $D_w$ trên các nghiệm của $h(x)$, vì $D_w$ là nhóm Galois của $h(x)$ trên $K_v$.

::: example ex:lext-cubic-group (Trường phân rã của $x^3 - 10$)
Xét $L = \mathbb{Q}(\sqrt[3]{10}, \zeta)$ với $\zeta$ có cấp $3$. Nhóm $G$ là nhóm đối xứng của ba nghiệm. Từ @ex:lext-cube-root-ten, ta được các nhóm $D_w$, sai khác một phép liên hợp.

| $v$ | nhân tử của $x^3 - 10$ trên $K_v$ | $D_w$ | $e$ | $f$ | số chỗ của $L$ |
|---|---|---|---|---|---|
| $2$, $5$ | bậc $3$ | $G$, cấp $6$ | $3$ | $2$ | $1$ |
| $3$ | bậc $1$, $2$ | cấp $2$ | $2$ | $1$ | $3$ |
| $7$ | bậc $3$ | cấp $3$ | $1$ | $3$ | $2$ |
| $11$ | bậc $1$, $2$ | cấp $2$ | $1$ | $2$ | $3$ |
| $37$ | bậc $1$, $1$, $1$ | cấp $1$ | $1$ | $1$ | $6$ |
| $\infty$ | bậc $1$, $2$ | cấp $2$ | | | $3$ |

Với $p = 2$ và $p = 5$, trường $\mathbb{Q}_p$ không chứa $\zeta$, vì $p \equiv 2 \pmod 3$. Vậy bậc thặng dư bằng $2$, và bậc địa phương bằng $6$. Với $p = 7$, ta có $\zeta \in \mathbb{Q}_7$, và bậc địa phương bằng $3$.
:::

::: example ex:lext-zeta-eight (Một đa thức khả quy modulo mọi số nguyên tố)
Đa thức $x^4 + 1$ là đa thức tối tiểu trên $\mathbb{Q}$ của một căn của đơn vị $\zeta$ có cấp $8$. Trường $L = \mathbb{Q}(\zeta)$ có nhóm $G \cong (\mathbb{Z}/8)^\times$, trong đó mỗi phần tử có cấp $1$ hoặc $2$.

Cho $p$ lẻ. Khi đó $x^4 + 1$ tách được modulo $p$. Vậy đa giác có một cạnh với hệ số góc $0$, và mọi $e$ đều bằng $1$. Một tự đẳng cấu của $L_w$ trên $\mathbb{Q}_p$ mà tầm thường trên trường thặng dư thì giữ nguyên $\zeta$, vì các nghiệm của $x^4 + 1$ nằm trong các lớp khác nhau. Vậy $D_w$ đẳng cấu với một nhóm các tự đẳng cấu của một trường hữu hạn, và nó là nhóm cyclic. Do đó $D_w$ có cấp $1$ hoặc $2$, và $x^4 + 1$ có ít nhất hai nhân tử trên $\mathbb{Q}_p$. Vậy nó cũng khả quy modulo $p$. Với $p = 2$, nó là $(x + 1)^4$ modulo $2$.

Trên $\mathbb{Q}_2$, đa thức này bất khả quy: $(z + 1)^4 + 1 = z^4 + 4z^3 + 6z^2 + 4z + 2$ có một cạnh với hệ số góc $-\frac14$. Vậy $D_w = G$ tại $2$, với $e = 4$.
:::

::: check chk:lext-galois
1. Cho $L/K$ là một mở rộng Galois bậc $n$, và giả sử có đúng $n$ chỗ nằm trên $v$. $D_w$ và $L_w$ là gì?
2. Cho $L = \mathbb{Q}(\sqrt2, \sqrt3)$. Tìm $D_w$ cho các chỗ nằm trên $2$, $3$, $5$ và $23$.
3. Mở rộng $\mathbb{Q}(\sqrt[3]{10})$ của $\mathbb{Q}$ có các chỗ với $e$ khác nhau nằm trên $3$. Điều này nói gì về mở rộng đó?
:::
