---
title: "Các căn của đơn vị"
source: content/T5-local-fields/06-unramified-ramified/08-lunr-cyclotomic.md
source_hash: "702ca6d1"
translator: agent
reviewed_by: ""
---

Các căn của đơn vị có cấp nguyên tố cùng nhau với $p$ cho các mở rộng không phân nhánh. Các căn của đơn vị có cấp là một lũy thừa của $p$ cho trường hợp ngược lại.

::: theorem thm:lunr-cyclotomic (Các căn của đơn vị có cấp là lũy thừa của $p$) {lean="none: thư viện này chỉ có một bước của chứng minh, đa thức chia đường tròn đã tịnh tiến"}
Cho $p$ là một số nguyên tố, $n \geq 1$, và cho $\zeta \in \bar{\mathbb{Q}}_p$ là một căn của đơn vị có cấp $p^n$. Đặt $L = \mathbb{Q}_p(\zeta)$.

1. Mở rộng $L/\mathbb{Q}_p$ phân nhánh hoàn toàn bậc $\varphi(p^n) = p^{n - 1}(p - 1)$.
2. Phần tử $1 - \zeta$ là một phần tử đơn trị hóa của $L$ với chuẩn $N_{L/\mathbb{Q}_p}(1 - \zeta) = p$, và $\mathcal{O}_L = \mathbb{Z}_p[\zeta]$.
3. Mở rộng $L/\mathbb{Q}_p$ là mở rộng Galois, và ánh xạ $\sigma \mapsto a$, trong đó $\sigma(\zeta) = \zeta^a$, là một đẳng cấu $\operatorname{Gal}(L/\mathbb{Q}_p) \to (\mathbb{Z}/p^n)^\times$.
:::

::: proof
Số $\zeta$ là một nghiệm của
$$ \Phi_{p^n}(x) = \frac{x^{p^n} - 1}{x^{p^{n - 1}} - 1} = \sum_{j = 0}^{p - 1} x^{jp^{n - 1}} . $$
Đặt $g(x) = \Phi_{p^n}(x + 1)$. Đa thức này có hệ số cao nhất 1 và có bậc $p^{n - 1}(p - 1)$. Modulo $p$, ta có $(x + 1)^{p^n} - 1 = x^{p^n}$ và $(x + 1)^{p^{n - 1}} - 1 = x^{p^{n - 1}}$. Do đó rút gọn của $g(x)$ là $x^{p^{n - 1}(p - 1)}$. Hệ số tự do là $g(0) = \Phi_{p^n}(1) = p$. Vậy $g(x)$ là một đa thức Eisenstein với nghiệm $\zeta - 1$. Theo @thm:lunr-eisenstein, phần 1 đúng, $\zeta - 1$ là một phần tử đơn trị hóa, và $\mathcal{O}_L = \mathbb{Z}_p[\zeta - 1] = \mathbb{Z}_p[\zeta]$.

Các phần tử liên hợp của $\zeta$ là tất cả các nghiệm của $\Phi_{p^n}(x)$, nên chuẩn của $1 - \zeta$ là $\Phi_{p^n}(1) = p$.

Trường $L$ chứa mọi lũy thừa của $\zeta$, nên $L/\mathbb{Q}_p$ là mở rộng Galois. Ánh xạ $\sigma \mapsto a$ là một đơn cấu vào một nhóm cấp $\varphi(p^n) = [L : \mathbb{Q}_p]$. Do đó nó là một đẳng cấu.
:::

Trên $\mathbb{Q}$, ta đã cần tính bất khả quy của mọi đa thức chia đường tròn (A5, @thm:cycl-irreducible). Trên $\mathbb{Q}_p$, đa thức $\Phi_m(x)$ chỉ bất khả quy với những số $m$ đặc biệt. Hệ quả sau cho biết bậc của các nhân tử của nó.

::: corollary cor:lunr-cyclotomic (Mọi căn của đơn vị) {lean="none: Mathlib không có các trường chia đường tròn p-adic với chỉ số phân nhánh và bậc thặng dư của chúng"}
Cho $m = p^nm'$ với $p \nmid m'$ và $n \geq 0$, và cho $\zeta_m \in \bar{\mathbb{Q}}_p$ là một căn của đơn vị có cấp $m$. Gọi $r$ là cấp của $p$ trong $(\mathbb{Z}/m')^\times$. Khi đó $L = \mathbb{Q}_p(\zeta_m)$ có
$$ e(L/\mathbb{Q}_p) = \varphi(p^n) , \qquad f(L/\mathbb{Q}_p) = r , \qquad \mathcal{O}_L = \mathbb{Z}_p[\zeta_m] . $$ {#eq:lunr-cyclotomic}
Trường này là trường hợp thành của trường không phân nhánh $\mathbb{Q}_p(\zeta_{m'})$ và trường phân nhánh hoàn toàn $\mathbb{Q}_p(\zeta_{p^n})$.
:::

::: proof
Trong số các lũy thừa của $\zeta_m$ có các căn của đơn vị có cấp $m'$ và $p^n$, và tích của hai căn này sinh ra cùng một nhóm với căn ban đầu. Do đó $L$ là trường hợp thành này. Trường $\mathbb{Q}_p(\zeta_{m'})$ không phân nhánh bậc $r$, và vành các số nguyên của nó là $\mathbb{Z}_p[\zeta_{m'}]$ (@cor:lunr-each-degree, @thm:lunr-unramified). Số $p$ là một phần tử đơn trị hóa của trường này. Do đó đa thức $g(x)$ của chứng minh trước là một đa thức Eisenstein trên trường này, và @thm:lunr-eisenstein cho phần còn lại.
:::

@fig:lunr-cyclotomic cho thấy hai hướng.

::: figure fig:lunr-cyclotomic {fig=t5-lunr-cyclotomic width=0.9}
Trường $\mathbb{Q}_p(\zeta_m)$ với $m = p^nm'$ là một trường hợp thành. Các bước đi lên về bên trái phân nhánh hoàn toàn, với nhóm $(\mathbb{Z}/p^n)^\times$. Các bước đi lên về bên phải không phân nhánh, với nhóm cyclic sinh bởi $p$ trong $(\mathbb{Z}/m')^\times$. Ví dụ bên dưới ứng với $p = 2$ và $m = 12$.
:::

Khi $m = 12$ và $p = 2$, ta có $\mathbb{Q}_2(\zeta_{12}) = \mathbb{Q}_2(i, \zeta_3)$ với $e = 2$ và $f = 2$.

::: example ex:lunr-cyclotomic-table (Các cấp nhỏ)
Bảng sau cho $e$ và $f$ của $\mathbb{Q}_p(\zeta_m)$ theo @eq:lunr-cyclotomic.

| $m$ | $p = 2$ | $p = 3$ | $p = 5$ | $p = 7$ |
| --- | --- | --- | --- | --- |
| $3$ | $1$, $2$ | $2$, $1$ | $1$, $2$ | $1$, $1$ |
| $5$ | $1$, $4$ | $1$, $4$ | $4$, $1$ | $1$, $4$ |
| $7$ | $1$, $3$ | $1$, $6$ | $1$, $6$ | $6$, $1$ |
| $9$ | $1$, $6$ | $6$, $1$ | $1$, $6$ | $1$, $3$ |
| $16$ | $8$, $1$ | $1$, $4$ | $1$, $4$ | $1$, $2$ |
| $20$ | $2$, $4$ | $1$, $4$ | $4$, $1$ | $1$, $4$ |
| $21$ | $1$, $6$ | $2$, $6$ | $1$, $6$ | $6$, $1$ |

Mỗi hàng ứng với một trường $\mathbb{Q}(\zeta_m)$ bậc $\varphi(m)$, và số các chỗ của trường này nằm trên $p$ là $\frac{\varphi(m)}{ef}$ (@thm:lext-tensor). Khi $m = 7$ và $p = 2$, có $\frac63 = 2$ chỗ. Chúng ứng với hai giá trị của $\eta$ trong @ex:lunr-q2-cubic. Khi $m = 20$ và $p = 5$, có $\frac84 = 2$ chỗ, vì $i \in \mathbb{Q}_5$.
:::

Trường sinh bởi các căn bậc $p$ của đơn vị là hiền, có bậc $p - 1$. Do đó theo @thm:lunr-tame, nó được sinh bởi một căn của một phần tử đơn trị hóa của $\mathbb{Q}_p$. Đó là phần tử đơn trị hóa nào?

::: proposition prop:lunr-zeta-p (Trường sinh bởi các căn bậc $p$ của đơn vị) {lean="none: Mathlib không có các trường chia đường tròn p-adic"}
Cho $\zeta$ là một căn của đơn vị có cấp $p$. Khi đó
$$ \mathbb{Q}_p(\zeta) = \mathbb{Q}_p(\sqrt[p - 1]{-p}) . $$ {#eq:lunr-zeta-p}
:::

::: proof
Đặt $\lambda = 1 - \zeta$. Công thức về chuẩn có dạng $p = \prod_{j = 1}^{p - 1}(1 - \zeta^j)$. Ở đây
$$ \frac{1 - \zeta^j}{1 - \zeta} = 1 + \zeta + \dots + \zeta^{j - 1} \equiv j \pmod \lambda . $$
Do đó $p = \lambda^{p - 1}u$ với $u \equiv (p - 1)! \equiv -1 \pmod \lambda$, theo định lý Wilson (@thm:zn-wilson). Khi đó $-u$ là một phần tử khả nghịch chính của $\mathbb{Q}_p(\zeta)$. Vì $p - 1$ nguyên tố cùng nhau với $p$, @prop:lhen-powers cho $-u = z^{p - 1}$. Vậy $-p = (\lambda z)^{p - 1}$, và $\mathbb{Q}_p(\zeta)$ chứa một nghiệm của $x^{p - 1} + p$. Đây là một đa thức Eisenstein có bậc $p - 1 = [\mathbb{Q}_p(\zeta) : \mathbb{Q}_p]$. Do đó nghiệm này sinh ra trường $\mathbb{Q}_p(\zeta)$. Các nghiệm khác sai khác nghiệm này một nhân tử là căn của đơn vị có cấp là ước của $p - 1$, và các căn này nằm trong $\mathbb{Q}_p$.
:::

::: example ex:lunr-zeta-three (Các số nguyên tố nhỏ)
Khi $p = 3$, trường này là $\mathbb{Q}_3(\sqrt{-3})$. Ngay trên $\mathbb{Q}$, điều này đã đúng. Khi $p = 5$, trường này là $\mathbb{Q}_5(\sqrt[4]{-5})$. Trên $\mathbb{Q}$, điều này sai: trường $\mathbb{Q}(\zeta_5)$ là cyclic trên $\mathbb{Q}$, nên $\mathbb{Q}(\sqrt5)$ là trường con bậc hai duy nhất của nó. Nhưng $\mathbb{Q}(\sqrt[4]{-5})$ chứa $\sqrt{-5}$. Trong $\mathbb{Q}_5$ không có mâu thuẫn, vì $\sqrt{-1} \in \mathbb{Q}_5$.
:::

Mọi mở rộng này đều là mở rộng abel. Trong T6, ta chứng minh điều ngược lại: mỗi mở rộng abel hữu hạn của $\mathbb{Q}_p$ nằm trong một trường $\mathbb{Q}_p(\zeta_m)$ nào đó. Trên $\mathbb{Q}$, đây là định lý Kronecker-Weber (@thm:cycl-kronecker-weber).

::: check chk:lunr-cyclotomic
1. Hãy tìm $e$ và $f$ của $\mathbb{Q}_3(\zeta_{45})$.
2. Trên $\mathbb{Q}_2$, đa thức $\Phi_{15}(x)$ được phân tích thành bao nhiêu nhân tử bất khả quy?
3. Hãy tính định giá của $1 - \zeta^3$ với một căn của đơn vị $\zeta$ có cấp $9$ trên $\mathbb{Q}_3$, trong đó $v(3) = 1$.
:::
