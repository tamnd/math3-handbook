---
title: "Một biến không giao hoán"
source: content/A18-noncommutative-rings/07-skew-polynomial-rings/01-skpl-opening.md
source_hash: "cda9e318"
translator: agent
reviewed_by: ""
---

Một toán tử trên các đa thức không giao hoán với phép nhân với một đa thức. Ba toán tử tuân theo cùng một quy tắc, và quy tắc này định nghĩa các vành của chương.

## Ba toán tử

Cho $k$ là một trường, và cho $V = k[s]$ là tập các đa thức theo một biến $s$. Mỗi $r \in k[s]$ tác động lên $V$ bằng phép nhân, $f \mapsto r f$, và ta cũng viết toán tử này là $r$. Ta so sánh thêm ba toán tử trên $V$: $D f = f'$, $E f(s) = f(s + 1)$ và $H f(s) = f(q s)$. Ở đây $f'$ là đạo hàm hình thức, và $q \in k$ là một phần tử cố định với $q \neq 0$. Bây giờ ta cho mỗi toán tử tác động lên một tích $r f$. Quy tắc tích cho $D(r f) = r D f + r' f$. Hai toán tử còn lại cho $E(r f) = r(s + 1) \, E f$ và $H(r f) = r(q s) \, H f$.

Vậy trong vành các toán tử trên $V$, mỗi quy tắc trong ba quy tắc này có dạng
$$ x \, r = \sigma(r) \, x + \delta(r) \qquad (r \in k[s]) , $$ {#eq:skpl-opening-rule}
với $x$ là một trong các toán tử $D$, $E$, $H$. Bảng sau cho $\sigma$ và $\delta$.

| $x$ | $\sigma(r)$ | $\delta(r)$ |
| --- | --- | --- |
| $D$ | $r$ | $r'$ |
| $E$ | $r(s + 1)$ | $0$ |
| $H$ | $r(q s)$ | $0$ |

Trong mỗi trường hợp, $\sigma$ là một đồng cấu vành từ $k[s]$ vào $k[s]$, và $\delta$ thỏa quy tắc tích xoắn $\delta(r u) = \sigma(r) \delta(u) + \delta(r) u$. Trong @sec:skpl-construction, ta chỉ ra rằng một vành có quy tắc @eq:skpl-opening-rule chỉ cần hai tính chất này. @fig:skpl-opening vẽ quy tắc đó.

::: figure fig:skpl-opening {fig=a18-skpl-opening width=0.8}
Biến $x$ chuyển sang bên phải của $r$ và để lại $\sigma(r) x$ cùng một số hạng hiệu chỉnh $\delta(r)$.
:::

## Một mặt phẳng bị xoắn

Bây giờ cho $x$ là toán tử nhân với $s$, và cho $y = H$. Khi đó $y x f = H(s f) = q s \, f(q s) = q x y f$ với mọi $f$, nên $y x = q x y$. Với quy tắc này, $(x + y)^2 = x^2 + x y + y x + y^2 = x^2 + (1 + q) \, x y + y^2$. Với $q = -1$, số hạng ở giữa bằng $0$, và $(x + y)^2 = x^2 + y^2$. Với $q = 1$, ta được công thức nhị thức thông thường.

Trong @sec:skpl-quantum-plane, ta dựng vành mà trong đó $y x = q x y$ là quy tắc duy nhất, gọi là mặt phẳng lượng tử. Tâm của vành này phụ thuộc vào việc có một lũy thừa dương nào đó của $q$ bằng $1$ hay không, và công thức nhị thức của @sec:skpl-binomial cũng vậy.

::: check chk:skpl-opening

1. Tìm $\sigma$ và $\delta$ cho các toán tử $2 D$ và $E^2$.
2. Khai triển $(x + y)^2$ khi $y x = q x y + 1$.
:::
