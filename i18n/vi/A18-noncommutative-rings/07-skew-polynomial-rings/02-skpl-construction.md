---
title: "Vành R[x; σ, δ]"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/02-skpl-construction.md
source_hash: "cd3e2d0f"
translator: agent
reviewed_by: ""
---

Một vành các đa thức có hệ số bên trái với quy tắc $x r = \sigma(r) x + \delta(r)$ tồn tại khi và chỉ khi $\sigma$ là một tự đồng cấu vành và $\delta$ là một đạo hàm xoắn. Ta dựng vành này từ các toán tử.

## Quy tắc buộc những gì

Cho $S$ là một vành chứa vành $R$ và một phần tử $x$, sao cho $1, x, x^2, \dots$ là một cơ sở của $S$ như một $R$-môđun trái. Cho $\sigma, \delta : R \to R$ là các ánh xạ sao cho $x r = \sigma(r) x + \delta(r)$ với mọi $r \in R$. Với $r, u \in R$, ta tính $x (r u)$ theo hai cách:
$$ \begin{aligned} \sigma(r u) \, x + \delta(r u) &= (x r) u = \sigma(r) x u + \delta(r) u \\ &= \sigma(r) \sigma(u) \, x + \sigma(r) \delta(u) + \delta(r) u . \end{aligned} $$
Vì $1$ và $x$ độc lập trên $R$, ta có $\sigma(r u) = \sigma(r) \sigma(u)$ và $\delta(r u) = \sigma(r) \delta(u) + \delta(r) u$. Theo cùng cách đó, $x (r + u) = x r + x u$ làm cho $\sigma$ và $\delta$ cộng tính, và $x \cdot 1 = x$ cho $\sigma(1) = 1$ và $\delta(1) = 0$.

::: definition def:skpl-skew-derivation (Đạo hàm xoắn) {lean="none: Mathlib has Derivation for the untwisted product rule only"}
Cho $R$ là một vành và $\sigma : R \to R$ là một tự đồng cấu vành. Một **đạo hàm xoắn** của $R$, hay một $\sigma$-đạo hàm, là một ánh xạ cộng tính $\delta : R \to R$ sao cho
$$ \delta(r u) = \sigma(r) \, \delta(u) + \delta(r) \, u \qquad (r, u \in R) . $$ {#eq:skpl-twisted-leibniz}
Với $\sigma = 1$, ánh xạ đồng nhất của $R$, một $\sigma$-đạo hàm là một đạo hàm.
:::

Mọi $\sigma$-đạo hàm đều có $\delta(1) = 0$, vì $\delta(1) = \delta(1 \cdot 1) = \sigma(1) \delta(1) + \delta(1) = 2 \delta(1)$ (@exr:skpl-delta-one). Ánh xạ $\delta = 0$ là một $\sigma$-đạo hàm với mọi $\sigma$. Với $a \in R$, ánh xạ $r \mapsto a r - \sigma(r) a$ là một $\sigma$-đạo hàm (@exr:skpl-inner-change).

::: definition def:skpl-skew-polynomial-ring (Vành đa thức xoắn) {lean="none: Mathlib's SkewPolynomial has an endomorphism and no derivation"}
Cho $R$ là một vành, $\sigma$ là một tự đồng cấu vành của $R$ và $\delta$ là một $\sigma$-đạo hàm. Một **vành đa thức xoắn** $R[x; \sigma, \delta]$ là một vành $S$ chứa $R$ như một vành con, cùng với một phần tử $x \in S$, sao cho

1. $1, x, x^2, \dots$ là một cơ sở của $S$ như một $R$-môđun trái, và
2. $x r = \sigma(r) x + \delta(r)$ với mọi $r \in R$.

Ta viết $R[x; \sigma]$ khi $\delta = 0$, và $R[x; \delta]$ khi $\sigma = 1$.
:::

Vậy mỗi phần tử của $S$ có dạng $f = \sum_i r_i x^i$, với các $r_i \in R$ duy nhất và chỉ có hữu hạn $r_i \neq 0$. Các hệ số đứng bên trái. Chương 2 viết biến của $K[t; \sigma]$ là $t$. Ở đây biến là $x$, còn $t$ là biến của các đa thức thông thường trong chứng minh tiếp theo. Tích @eq:oreq-skew-product của Chương 2 là trường hợp $\delta = 0$.

## Sự tồn tại và tính chất phổ dụng

::: proposition prop:skpl-existence (Sự tồn tại và tính chất phổ dụng) {lean="none: Mathlib has no ring R[x; σ, δ] with a skew derivation"}
Cho $R$ là một vành, $\sigma$ là một tự đồng cấu vành của $R$ và $\delta$ là một $\sigma$-đạo hàm.

1. Có một vành đa thức xoắn $S = R[x; \sigma, \delta]$.
2. Cho $T$ là một vành, $\varphi : R \to T$ là một đồng cấu vành và $y \in T$ là một phần tử sao cho $y \varphi(r) = \varphi(\sigma(r)) y + \varphi(\delta(r))$ với mọi $r \in R$. Khi đó có đúng một đồng cấu vành $\psi : S \to T$ sao cho $\psi(r) = \varphi(r)$ với $r \in R$ và $\psi(x) = y$.
3. Cho $S'$ cùng với phần tử $x'$ là một vành đa thức xoắn thứ hai đối với $R$, $\sigma$ và $\delta$. Khi đó có một đẳng cấu vành $S \to S'$ là ánh xạ đồng nhất trên $R$ và biến $x$ thành $x'$.
:::

::: proof
*Phần 1.* Cho $M = R[t]$, vành các đa thức thông thường trên $R$. Ta chỉ dùng việc $M$ là một nhóm abel với cơ sở $t^i$ trên $R$. Cho $E$ là vành các ánh xạ cộng tính $M \to M$, với phép hợp thành làm phép nhân. Với $r \in R$, cho $L_r \in E$ là phép nhân bên trái, $L_r \bigl( \sum_i r_i t^i \bigr) = \sum_i r r_i t^i$. Cho $X \in E$ là ánh xạ
$$ X \Bigl( \sum_i r_i t^i \Bigr) = \sum_i \bigl( \sigma(r_i) \, t^{i+1} + \delta(r_i) \, t^i \bigr) , $$
ánh xạ này cộng tính vì $\sigma$ và $\delta$ cộng tính. Ánh xạ $r \mapsto L_r$ là một đồng cấu vành từ $R$ vào $E$, và nó là đơn ánh, vì $L_r(1) = r$.

Ta chỉ ra rằng $X L_r = L_{\sigma(r)} X + L_{\delta(r)}$. Cả hai vế đều cộng tính, nên ta kiểm tra chúng trên $u t^i$ với $u \in R$. Theo @eq:skpl-twisted-leibniz,
$$ \begin{aligned} X L_r (u t^i) &= \sigma(r u) t^{i+1} + \delta(r u) t^i \\ &= \sigma(r) \sigma(u) t^{i+1} + \sigma(r) \delta(u) t^i + \delta(r) u t^i , \end{aligned} $$
và đây là $L_{\sigma(r)} X (u t^i) + L_{\delta(r)} (u t^i)$.

Cho $S \subseteq E$ là tập các tổng hữu hạn $\sum_i L_{r_i} X^i$. Tập này đóng với phép cộng, và nó chứa $L_r$ và $X$. Nó đóng với phép nhân bên trái với $L_r$, vì $L_r L_{r_i} = L_{r r_i}$. Nó đóng với phép nhân bên trái với $X$, vì
$$ X L_{r_i} X^i = L_{\sigma(r_i)} X^{i+1} + L_{\delta(r_i)} X^i . $$
Tập các $e \in E$ với $e S \subseteq S$ là một vành con của $E$, và tập này chứa mọi $L_r$ và $X$. Mỗi phần tử của $S$ là một tổng các tích của những phần tử này, nên $S S \subseteq S$. Vậy $S$ là một vành con của $E$ với $1 = L_1 \in S$.

Bây giờ ta chỉ ra rằng các $X^i$ là một cơ sở trên $R$. Vì $\sigma(1) = 1$ và $\delta(1) = 0$, ta được $X(t^i) = \sigma(1) t^{i+1} + \delta(1) t^i = t^{i+1}$. Vậy theo quy nạp, $X^i(1) = t^i$, và
$$ \Bigl( \sum_i L_{r_i} X^i \Bigr) (1) = \sum_i r_i t^i . $$
Nếu $\sum_i L_{r_i} X^i = 0$, thì mọi $r_i = 0$. Ta đồng nhất $r$ với $L_r$ và đặt $x = X$. Khi đó $S$ là một vành đa thức xoắn $R[x; \sigma, \delta]$.

*Phần 2.* Một đồng cấu $\psi$ có các giá trị này phải biến $\sum_i r_i x^i$ thành $\sum_i \varphi(r_i) y^i$. Vậy có nhiều nhất một đồng cấu như vậy, và ta định nghĩa $\psi$ bằng công thức này. Ánh xạ $\psi$ cộng tính, $\psi(1) = 1$, $\psi(r) = \varphi(r)$ và $\psi(x) = y$. Với $g = \sum_i g_i x^i \in S$ và $r \in R$, ta có $\psi(r g) = \sum_i \varphi(r) \varphi(g_i) y^i = \varphi(r) \psi(g)$. Ta cũng có
$$ \psi(x g) = \sum_i \Bigl( \varphi(\sigma(g_i)) \, y^{i+1} + \varphi(\delta(g_i)) \, y^i \Bigr) = \sum_i y \, \varphi(g_i) \, y^i = y \, \psi(g) , $$
theo điều kiện trên $y$ với $r = g_i$. Cho $F$ là tập các $f \in S$ sao cho $\psi(f g) = \psi(f) \psi(g)$ với mọi $g \in S$. Tập $F$ chứa $1$ và đóng với phép cộng. Nếu $f \in F$, thì $\psi(x f g) = y \psi(f g) = y \psi(f) \psi(g) = \psi(x f) \psi(g)$, nên $x f \in F$. Theo cùng cách đó, $r f \in F$. Mỗi $r x^i = r \, x \cdots x \cdot 1$ được dựng từ $1$ bằng các phép nhân bên trái, nên $F = S$, và $\psi$ là một đồng cấu vành.

*Phần 3.* Áp dụng phần 2 với $T = S'$, với $\varphi$ là phép nhúng và với $y = x'$, ta được một đồng cấu $\psi : S \to S'$ sao cho $\psi(\sum_i r_i x^i) = \sum_i r_i x'^i$. Đồng cấu này biến cơ sở $x^i$ thành cơ sở $x'^i$, nên nó là song ánh.
:::

Chứng minh chỉ dùng $\sigma(1) = 1$ và $\delta(1) = 0$ để được $X(t^i) = t^{i+1}$ và do đó được cơ sở. Nếu $R$ được sinh bởi một tập $G$ như một vành, thì điều kiện trên $y$ trong phần 2 chỉ cần được kiểm tra với $r \in G$. Thật vậy, tập các $r$ thỏa điều kiện này chứa $1$ và đóng với phép lấy tổng, phần tử đối và tích. Với tích, $y \varphi(r u) = \bigl( \varphi(\sigma(r)) y + \varphi(\delta(r)) \bigr) \varphi(u)$, và điều kiện với $u$ cùng với @eq:skpl-twisted-leibniz cho $\varphi(\sigma(r u)) y + \varphi(\delta(r u))$.

## Các ví dụ đầu tiên

::: example ex:skpl-weyl (Đại số Weyl)
Cho $k$ là một trường và cho $\delta = d/dx$ trên $R = k[x]$, một đạo hàm. Trong $S = k[x][\partial; d/dx]$, ta có $\partial x = x \partial + 1$, hệ thức của $A_1(k)$ trong @def:weya-weyl-algebra. Vậy có một đồng cấu $A_1(k) \to S$ biến $x$ và $\partial$ thành $x$ và $\partial$. Đồng cấu này biến cơ sở $x^a \partial^b$ của @prop:weya-basis thành cơ sở $x^a \partial^b$ của $S$ trên $k$. Vậy $A_1(k) \cong k[x][\partial; d/dx]$.

Theo cùng cách đó, với $n \geq 1$, cho $R = A_{n-1}(k)[x_n]$, vành các đa thức theo một biến $x_n$ giao hoán với $A_{n-1}(k)$. Cho $\delta = \partial / \partial x_n$ là đạo hàm với $\delta(A_{n-1}(k)) = 0$ và $\delta(x_n) = 1$. Khi đó các hệ thức của @def:weya-weyl-algebra đúng trong $R[\partial_n; \delta]$, và cơ sở được biến thành cơ sở, nên
$$ A_n(k) \cong A_{n-1}(k)[x_n][\partial_n; \partial / \partial x_n] . $$ {#eq:skpl-weyl-iterated}
:::

::: example ex:skpl-shift (Đại số dịch chuyển)
Cho $\sigma$ là tự đẳng cấu của $k[y]$ với $\sigma(y) = y + 1$, tức là $\sigma(f)(y) = f(y + 1)$. Trong $k[y][x; \sigma]$, ta có $x y = (y + 1) x$, quy tắc của toán tử dịch chuyển $E$ trong @sec:skpl-opening. Theo quy nạp, $x^n f(y) = f(y + n) \, x^n$.
:::

::: check chk:skpl-construction

1. Cho $\delta$ là một $\sigma$-đạo hàm và $c \in R$ là một phần tử thuộc tâm với $\sigma(c) = c$. Ánh xạ $c \delta$ có phải là một $\sigma$-đạo hàm không?
2. Trong $R[x; \sigma, \delta]$, hãy viết $x^2 r$ dưới dạng $a x^2 + b x + c$ với $a, b, c \in R$.
:::
