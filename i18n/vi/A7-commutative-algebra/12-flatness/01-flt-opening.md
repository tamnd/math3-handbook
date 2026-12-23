---
title: "Những họ không nhảy"
source: content/A7-commutative-algebra/12-flatness/01-flt-opening.md
source_hash: "47d6cd3b"
translator: agent
reviewed_by: ""
---

Trong suốt chương này các vành là giao hoán có $1$, và $k$ là một trường. Ta cho phép cả vành không. Một $A$-môđun $M$ là phẳng khi mỗi đồng cấu đơn ánh $N' \to N$ giữa các $A$-môđun cho một đồng cấu đơn ánh $N' \otimes_A M \to N \otimes_A M$ (A6, @def:injf-flat). Vì tích tensor là khớp phải, khi đó $- \otimes_A M$ biến mọi dãy khớp thành dãy khớp.

::: definition def:flt-flat-hom (Đồng cấu vành phẳng)
Một đồng cấu vành $\varphi : A \to B$ là một **đồng cấu vành phẳng** khi $B$, với $ab = \varphi(a)b$, là một $A$-môđun phẳng. Ta cũng nói rằng $B$ phẳng trên $A$.
:::

::: lean def:flt-flat-hom
:::

Các địa phương hóa $A \to S^{-1}A$ là phẳng (A6, @prop:injf-localization-exact). Đồng cấu $A \to A[x_1, \dots, x_n]$ cũng vậy, vì các đơn thức tạo thành một cơ sở và các môđun tự do là phẳng (A6, @prop:injf-projective-flat).

## Một họ phẳng

Cho $A = k[t]$ và $B = k[x, y, t]/(xy - t)$. Thớ trên điểm $(t - c)$, với $c \in k$, là vành $B \otimes_A A/(t - c) = k[x, y]/(xy - c)$ của đường cong $xy = c$. Trong $B$ ta có thể viết $t$ thành $xy$, nên $B = k[x, y]$, và $k[t]$ được ánh xạ vào đó bởi $t \mapsto xy$. Mọi đơn thức $x^a y^b$ đều là $t^b x^{a - b}$ hoặc $t^a y^{b - a}$ theo đúng một cách, trường hợp đầu khi $a \ge b$ và trường hợp sau khi $a < b$. Vậy
$$ B = \bigoplus_{i \ge 0} k[t]\, x^i \oplus \bigoplus_{j \ge 1} k[t]\, y^j , $$ {#eq:flt-xy-basis}
một $k[t]$-môđun tự do. Do đó $k[t] \to B$ phẳng, với mọi trường $k$ có đặc số bất kỳ. Các phần tử $x^i$ và $y^j$ cùng một lúc cho một cơ sở của mọi thớ. Với $c = 0$ đó là cơ sở thông thường của $k[x, y]/(xy)$.

## Một họ nhảy

Phép nổ mặt phẳng có một bản đồ với đồng cấu vành
$$ \varphi : A = k[x, y] \to B = k[x, u], \qquad x \mapsto x, \quad y \mapsto xu . $$ {#eq:flt-blow-up}
Trên một điểm $(a, b)$ với $a \ne 0$, vành thớ là $B/(x - a, xu - b) \cong k$, một điểm. Trên gốc tọa độ, nó là $B/(x) = k[u]$, một đường thẳng (@fig:kpit-fibre).

Đồng cấu này không phẳng. Trong $A$, dãy
$$ 0 \longrightarrow A \xrightarrow{\ h \mapsto (yh, -xh)\ } A^2 \xrightarrow{\ (f, g) \mapsto xf + yg\ } A $$ {#eq:flt-koszul}
là khớp: nếu $xf = -yg$ thì $y$ chia hết $f$ theo tính phân tích duy nhất. Nếu $B$ phẳng thì cùng dãy ấy trên $B$, với $y$ thay bằng $xu$, sẽ khớp. Nhưng $(u, -1)$ thỏa mãn $x \cdot u + xu \cdot (-1) = 0$, và nó không phải là bội của $(xu, -x)$. Các ảnh $x$ và $xu$ của $x$ và $y$ thỏa mãn trong $B$ một hệ thức không đến từ $A$. @sec:flt-equational biến phép thử này thành một định lý, và @sec:flt-going-down cho một chứng minh thứ hai bằng chiều.

@fig:flt-map cho thấy các khái niệm của chương liên hệ với nhau như thế nào.

::: figure fig:flt-map {fig=a7-flt-map width=0.95}
Các phép kéo theo mà chương này chứng minh. Hàng trên: với một môđun có trình bày hữu hạn, xạ ảnh, tự do địa phương và phẳng là như nhau. Hàng dưới: một đồng cấu vành phẳng trung thành là phẳng, và một đồng cấu phẳng có tính đi xuống. Với các vành địa phương Noether, tính đi xuống cho công thức chiều. Một đồng cấu địa phương phẳng là phẳng trung thành.
:::

::: check chk:flt-opening
1. Đồng cấu $\mathbb{Z} \to \mathbb{Z}/n$ có phẳng khi $n \ge 2$ không? Còn khi $n = 1$ thì sao?
2. Viết $x^2y^5 + 3x^4y$ theo cơ sở của @eq:flt-xy-basis.
3. Tìm vành thớ của @eq:flt-blow-up trên điểm $(0, 1)$.
:::
