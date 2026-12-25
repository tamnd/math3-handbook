---
title: "Đại số Lie và đại số bao của chúng"
source: content/A10-homological-algebra/07-lie-hochschild/02-lieh-lie.md
source_hash: "a16088b7"
translator: agent
reviewed_by: ""
---

## Đại số Lie và môđun

Một *đại số Lie* trên $k$ là một không gian vectơ $\mathfrak{g}$ với một ánh xạ song tuyến tính $[\ ,\ ]\colon \mathfrak{g} \times \mathfrak{g} \to \mathfrak{g}$, gọi là *móc*, sao cho $[x, x] = 0$ và
$$ [[x, y], z] + [[y, z], x] + [[z, x], y] = 0 \qquad \text{với mọi } x, y, z \in \mathfrak{g} . $$ {#eq:lieh-jacobi}
Đây là *đồng nhất thức Jacobi*. Từ $[x + y, x + y] = 0$ ta có $[y, x] = -[x, y]$. Mỗi đại số kết hợp $A$ là một đại số Lie với $[a, b] = ab - ba$. Các đồng cấu giữ móc. Một *iđêan* là một không gian con $\mathfrak{a}$ với $[\mathfrak{g}, \mathfrak{a}] \subseteq \mathfrak{a}$, và khi đó $\mathfrak{g}/\mathfrak{a}$ là một đại số Lie. Một đại số Lie là *abel* khi móc của nó là $0$.

Một *$\mathfrak{g}$-môđun* là một không gian vectơ $M$ với một ánh xạ song tuyến tính $\mathfrak{g} \times M \to M$ sao cho
$$ [x, y]m = x(ym) - y(xm) . $$ {#eq:lieh-module}
Môđun là *tầm thường* khi $xm = 0$ với mọi $x$ và $m$. Ta viết $k$ cho môđun tầm thường có số chiều $1$. *Môđun phụ hợp* là $\mathfrak{g}$ với $x \cdot y = [x, y]$, và khi đó @eq:lieh-module là đồng nhất thức Jacobi. Nếu $M$ và $N$ là các môđun, thì $\operatorname{Hom}_k(M, N)$ cũng là một môđun với
$$ (xf)(m) = x f(m) - f(xm) . $$ {#eq:lieh-hom-module}

::: example ex:lieh-examples (Ba đại số Lie)
1. Đại số $\mathfrak{b}$ có cơ sở $x, y$ với $[x, y] = y$. Các ma trận $E_{11}$ và $E_{12}$ có móc này.
2. *Đại số Heisenberg* $\mathfrak{h}$ có cơ sở $x, y, z$ với $[x, y] = z$ và $[x, z] = [y, z] = 0$. Nó là đại số các ma trận $3 \times 3$ tam giác trên ngặt, với $x = E_{12}$, $y = E_{23}$ và $z = E_{13}$.
3. Đại số $\mathfrak{sl}_2$ các ma trận $2 \times 2$ có vết $0$ có cơ sở $e = E_{12}$, $h = E_{11} - E_{22}$, $f = E_{21}$, với
$$ [h, e] = 2e, \qquad [h, f] = -2f, \qquad [e, f] = h . $$ {#eq:lieh-sl2}
Cho $V(m)$ là không gian các đa thức thuần nhất bậc $m$ theo $u$ và $v$. Nó là một môđun có số chiều $m + 1$ với $e = u\,\partial_v$, $f = v\,\partial_u$ và $h = u\,\partial_u - v\,\partial_v$.
:::

## Một vành cho các môđun

Các $\mathfrak{g}$-môđun là các môđun trên một vành. *Đại số bao* của $\mathfrak{g}$ là
$$ U(\mathfrak{g}) = T(\mathfrak{g})/J , $$ {#eq:lieh-enveloping}
trong đó $T(\mathfrak{g})$ là đại số tensor (@def:talg-tensor-algebra) và $J$ là iđêan hai phía sinh bởi mọi $x \otimes y - y \otimes x - [x, y]$.

::: proposition prop:lieh-enveloping (Tính chất phổ dụng)
1. Cho $A$ là một đại số và $f\colon \mathfrak{g} \to A$ là một ánh xạ tuyến tính với $f([x, y]) = f(x)f(y) - f(y)f(x)$. Khi đó có đúng một đồng cấu đại số $U(\mathfrak{g}) \to A$ gửi lớp của $x$ đến $f(x)$.
2. Một $\mathfrak{g}$-môđun chính là một $U(\mathfrak{g})$-môđun trái, và các đồng cấu là như nhau.
:::

::: proof
1. Theo @thm:talg-universal, $f$ mở rộng thành đúng một đồng cấu $T(\mathfrak{g}) \to A$. Nó là $0$ trên các phần tử sinh của $J$, nên nó là $0$ trên $J$.
2. Theo @eq:lieh-module, một cấu trúc môđun trên không gian vectơ $M$ là một ánh xạ $f$ như trong phần 1 với $A = \operatorname{End}_k(M)$. Vì $\mathfrak{g}$ sinh ra $U(\mathfrak{g})$, một ánh xạ tuyến tính giao hoán với $\mathfrak{g}$ đúng khi nó giao hoán với $U(\mathfrak{g})$.
:::

::: lean prop:lieh-enveloping
:::

Môđun tầm thường $k$ cho *ánh xạ bổ sung* $\varepsilon\colon U(\mathfrak{g}) \to k$ với $\varepsilon(x) = 0$ với $x \in \mathfrak{g}$. Hạt nhân của nó là iđêan trái $U(\mathfrak{g})\mathfrak{g}$, vì các tích các phần tử của $\mathfrak{g}$ cùng số $1$ sinh ra không gian $U(\mathfrak{g})$.

Hệ thức $yx = xy - [x, y]$ đưa mỗi tích về đúng thứ tự, với cái giá là một tích ngắn hơn. Vậy các tích có thứ tự sinh ra cả không gian. Định lý tiếp theo nói rằng không có hệ thức nào khác.

::: theorem thm:lieh-pbw (Poincaré, Birkhoff và Witt) {lean="none: chứng minh cần định lý Poincaré Birkhoff Witt, mà Mathlib không có"}
Cho $x_1, \dots, x_n$ là một cơ sở của $\mathfrak{g}$. Khi đó các tích $x_1^{a_1}x_2^{a_2} \cdots x_n^{a_n}$ với $a_i \geq 0$ là một cơ sở của $U(\mathfrak{g})$.
:::

Ta dùng định lý này mà không chứng minh. @sec:lieh-semisimple nói chứng minh ở đâu. Nói riêng, $\mathfrak{g}$ là một không gian con của $U(\mathfrak{g})$. Với $p \geq 0$, cho $F_p$ là không gian sinh bởi mọi tích gồm không quá $p$ phần tử của $\mathfrak{g}$, và đặt $F_{-1} = 0$. Các tích có thứ tự với $\sum a_i \leq p$ là một cơ sở của $F_p$. Trong $F_p/F_{p-1}$, thứ tự của các nhân tử không quan trọng, vì $xy - yx \in F_1$. Vậy
$$ \bigoplus_{p \geq 0} F_p/F_{p-1} \cong k[x_1, \dots, x_n] $$ {#eq:lieh-graded}
như các vành phân bậc.

::: example ex:lieh-casimir (Một phần tử giao hoán với mọi phần tử)
Cho đặc số của $k$ khác $2$. Trong $U(\mathfrak{sl}_2)$, đặt
$$ c = ef + fe + \tfrac12 h^2 = 2fe + h + \tfrac12 h^2 . $$ {#eq:lieh-casimir}
Đây là *phần tử Casimir* của $\mathfrak{sl}_2$. Ánh xạ $u \mapsto [e, u]$ là một phép suy dẫn của $U(\mathfrak{sl}_2)$, nên $[e, c] = eh + he + \tfrac12(-2eh - 2he) = 0$. Tương tự, $[f, c] = -hf - fh + \tfrac12(2fh + 2hf) = 0$. Ngoài ra, $[h, ef] = 2ef - 2ef = 0$ và $[h, fe] = 0$. Vậy $c$ giao hoán với mọi phần tử của $U(\mathfrak{sl}_2)$.
:::

::: check chk:lieh-lie
1. Chứng minh đồng nhất thức Jacobi cho $[a, b] = ab - ba$ trong một đại số kết hợp.
2. Viết $yx^2 \in U(\mathfrak{b})$ trong cơ sở $x^iy^j$.
3. Chỉ ra rằng một môđun có số chiều $1$ là một ánh xạ tuyến tính $\lambda\colon \mathfrak{g} \to k$ bằng $0$ trên mọi móc. Các môđun có số chiều $1$ của $\mathfrak{b}$ là gì, và của $\mathfrak{sl}_2$ nếu $2 \neq 0$ trong $k$?
:::
