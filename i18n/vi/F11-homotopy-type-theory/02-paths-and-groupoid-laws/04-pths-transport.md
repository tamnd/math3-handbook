---
title: "Phép vận chuyển và các đường nằm trên một đường"
source: content/F11-homotopy-type-theory/02-paths-and-groupoid-laws/04-pths-transport.md
source_hash: "d0174e54"
translator: agent
reviewed_by: ""
---

Một họ $P : A \to \mathcal{U}$ là một không gian nằm trên $A$, với thớ $P(x)$ ở phía trên mỗi điểm $x$. [[transport-along-path|Phép vận chuyển]] đưa một phần tử của một thớ dọc theo một đường ở đáy tới một thớ khác (@def:idty-transport). Ta viết $p_*(u)$ thay cho $\mathrm{transport}^P(p, u)$ khi đã rõ $P$ là họ nào. Quy tắc là $(\mathrm{refl}_x)_*(u) \equiv u$, và mọi luật dưới đây đều suy ra từ quy tắc này bằng quy nạp đường.

## Các luật của phép vận chuyển

::: proposition prop:pths-transport-laws (Các luật của phép vận chuyển) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P, Q : A \to \mathcal{U}$, $p : x = y$, $q : y = z$ và $u : P(x)$.

1. Dọc theo một hợp thành:
$$\mathrm{transport}^P(p \bullet q, u) = \mathrm{transport}^P(q, \mathrm{transport}^P(p, u)).$$
2. Đi rồi về: với $v : P(y)$,
$$\begin{aligned} \mathrm{transport}^P(p^{-1}, \mathrm{transport}^P(p, u)) &= u, \\ \mathrm{transport}^P(p, \mathrm{transport}^P(p^{-1}, v)) &= v. \end{aligned}$$
3. Trong một họ hợp thành: với $f : B \to A$, $e : b = b'$ trong $B$ và $w : P(f(b))$,
$$\mathrm{transport}^{P \circ f}(e, w) = \mathrm{transport}^{P}(\mathrm{ap}_f(e), w).$$
4. Qua một họ các ánh xạ: với $g : \prod_{x : A} \bigl(P(x) \to Q(x)\bigr)$,
$$\mathrm{transport}^Q(p, g(x, u)) = g(y, \mathrm{transport}^P(p, u)).$$
:::

::: proof
Phần 1 và phần 2 có trong @prop:idty-transport. Ở phần 1, ta dùng quy nạp đường có gốc theo $q$. Khi $q \equiv \mathrm{refl}_y$, cả hai vế đều rút gọn về $p_*(u)$, vì $p \bullet \mathrm{refl} \equiv p$, nên $\mathrm{refl}$ chứng minh phần này. Ở các phần 2, 3 và 4, ta dùng quy nạp đường theo $p$ hoặc theo $e$. Với đường thứ hai của phần 2, ta chứng minh phát biểu cho mọi $v : P(y)$, vì $y$ thay đổi. Tại $\mathrm{refl}$, cả hai vế rút gọn về cùng một hạng thức: về $u$ và $v$ ở phần 2, vì $\mathrm{refl}^{-1} \equiv \mathrm{refl}$. Chúng rút gọn về $w$ ở phần 3, vì $\mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl}$, và về $g(x, u)$ ở phần 4. Vậy $\mathrm{refl}$ chứng minh từng phần.
:::

Theo phần 2, ánh xạ $p_* : P(x) \to P(y)$ có nghịch đảo hai phía $(p^{-1})_*$. Vậy nó là một tương đương: dữ liệu của @def:idty-equivalence là $(p^{-1})_*$, vừa làm nghịch đảo trái vừa làm nghịch đảo phải, cùng hai đường của phần 2.

::: example ex:pths-vectors (Các vectơ dọc theo một đường giữa các độ dài)
Cố định một kiểu $B$. Định nghĩa $\mathrm{Vec} : \mathbb{N} \to \mathcal{U}$ bằng đệ quy: $\mathrm{Vec}(0) := \mathbf{1}$ và $\mathrm{Vec}(\mathrm{succ}(n)) := B \times \mathrm{Vec}(n)$. Định nghĩa $\mathrm{add}(m, n)$ bằng đệ quy theo $n$: $\mathrm{add}(m, 0) := m$ và $\mathrm{add}(m, \mathrm{succ}(n)) := \mathrm{succ}(\mathrm{add}(m, n))$. Khi đó $\mathrm{add}(m, 0) \equiv m$, nhưng $\mathrm{add}(0, n)$ bị kẹt khi $n$ là một biến.

Quy nạp theo $n$ cho các đường $z(n) : \mathrm{add}(0, n) = n$, với $z(0) := \mathrm{refl}_0$ và $z(\mathrm{succ}(n)) := \mathrm{ap}_{\mathrm{succ}}(z(n))$. Vậy một vectơ $v : \mathrm{Vec}(\mathrm{add}(0, n))$ cho $z(n)_*(v) : \mathrm{Vec}(n)$. Khi $n$ là một biến, hai kiểu này không bằng nhau theo phán đoán. Vì vậy bản thân $v$ không phải là một phần tử của $\mathrm{Vec}(n)$, và ta phải vận chuyển nó.

Với mỗi số hạng số, phép vận chuyển tính được. Khi $n \equiv 2$, ta có $\mathrm{add}(0, 2) \equiv 2$ và $z(2) \equiv \mathrm{ap}_{\mathrm{succ}}(\mathrm{ap}_{\mathrm{succ}}(\mathrm{refl}_0)) \equiv \mathrm{refl}_2$. Vậy $z(2)_*(v) \equiv v$. Với $\mathrm{succ}(n)$, phần 3 cho $z(\mathrm{succ}(n))_*(v) = \mathrm{transport}^{\mathrm{Vec} \circ \mathrm{succ}}(z(n), v)$, tức là một phép vận chuyển dọc theo $z(n)$, một đường ngắn hơn.
:::

## Các đường nằm trên một đường

::: definition def:pths-over (Đường nằm trên một đường) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $P : A \to \mathcal{U}$, $p : x = y$, $u : P(x)$ và $v : P(y)$. Kiểu của **các đường nằm trên một đường** $p$ từ $u$ tới $v$ là
$$u =^P_p v := \bigl(\mathrm{transport}^P(p, u) = v\bigr).$$
:::

Trên $\mathrm{refl}_x$, ta được $u =^P_{\mathrm{refl}} v \equiv (u = v)$, một đường thông thường trong thớ. Với $f : \prod_{x : A} P(x)$, đường $\mathrm{apd}_f(p)$ của @def:pths-apd là một phần tử của $f(x) =^P_p f(y)$. Vậy một hàm phụ thuộc chuyển một đường ở đáy thành một đường nằm trên nó. @exr:pths-over-concat hợp thành một đường nằm trên $p$ với một đường nằm trên $q$ để được một đường nằm trên $p \bullet q$. @fig:pths-over vẽ một đường nằm trên một đường.

::: figure fig:pths-over {fig=f11-pths-over width=0.7}
Một đường nằm trên một đường. Đáy $A$ được vẽ ở dưới cùng, với một đường $p$ từ $x$ tới $y$. Các thớ $P(x)$ và $P(y)$ đứng ở phía trên $x$ và $y$. Phép vận chuyển đưa $u$ tới $p_*(u)$ trong $P(y)$. Một đường nằm trên $p$ từ $u$ tới $v$ là một đường từ $p_*(u)$ tới $v$ trong $P(y)$, được vẽ thành một đường cong từ $u$ tới $v$.
:::

## Phép vận chuyển trong các họ đường

Nhiều chứng minh cần vận chuyển một đường. Thớ của $z \mapsto f(z) = g(z)$ trên $z$ là một kiểu các đường, và phép vận chuyển ở đây là một phép liên hợp.

::: theorem thm:pths-transport-paths (Phép vận chuyển trong các họ đường) {lean="none: Lean's Eq is a Prop with proof irrelevance, so this structure of paths has no content there"}
Cho $f, g : A \to B$ và $p : x = y$ trong $A$.

1. Với $u : f(x) = g(x)$,
$$\mathrm{transport}^{z \mapsto f(z) = g(z)}(p, u) = \bigl(\mathrm{ap}_f(p)^{-1} \bullet u\bigr) \bullet \mathrm{ap}_g(p).$$
2. Với $a : A$ và $q : a = x$, $\mathrm{transport}^{z \mapsto a = z}(p, q) \equiv q \bullet p$.
3. Với $a : A$ và $q : x = a$, $\mathrm{transport}^{z \mapsto z = a}(p, q) = p^{-1} \bullet q$.
4. Với $q : x = x$, $\mathrm{transport}^{z \mapsto z = z}(p, q) = (p^{-1} \bullet q) \bullet p$.
:::

::: proof

1. Theo quy nạp đường có gốc theo $p$, ta có thể lấy $p \equiv \mathrm{refl}_x$. Vế trái là $u$. Ở vế phải, $\mathrm{ap}_f(\mathrm{refl}) \equiv \mathrm{refl}$, $\mathrm{refl}^{-1} \equiv \mathrm{refl}$ và $\mathrm{ap}_g(\mathrm{refl}) \equiv \mathrm{refl}$. Vậy vế phải là $(\mathrm{refl} \bullet u) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet u$. Đường $\mathrm{lu}_u^{-1} : u = \mathrm{refl} \bullet u$ chứng minh mục tiêu.
2. Phép vận chuyển trong $z \mapsto a = z$ được định nghĩa bằng quy nạp đường có gốc theo $p$, với động cơ $z \mapsto a = z$ và giá trị $q$ tại $\mathrm{refl}_x$ (@def:idty-transport). Phép nối $q \bullet p$ được định nghĩa bằng quy nạp đường có gốc theo $p$ với cùng động cơ đó và cùng giá trị đó tại $\mathrm{refl}_x$ (@def:pths-concatenation). Vậy hai vế là cùng một hạng thức.
3. Theo quy nạp đường có gốc theo $p$, vế trái là $q$ và vế phải là $\mathrm{refl} \bullet q$. Đường $\mathrm{lu}_q^{-1}$ chứng minh mục tiêu.
4. Theo quy nạp đường có gốc theo $p$, vế trái là $q$ và vế phải là $(\mathrm{refl} \bullet q) \bullet \mathrm{refl} \equiv \mathrm{refl} \bullet q$. Một lần nữa, $\mathrm{lu}_q^{-1}$ chứng minh mục tiêu.
:::

Ở phần 1, khi $p$ là một biến, hai cách đặt dấu ngoặc khác nhau một $\mathrm{assoc}$, và cả hai đều rút gọn về $\mathrm{refl} \bullet u$ tại $\mathrm{refl}$. Phần 2 là phần duy nhất đúng theo định nghĩa, và vì lý do này các chương sau thường chọn họ $z \mapsto a = z$. @exr:pths-transport-fixed-end xét họ $z \mapsto f(z) = b$, trong đó có phần 3.

Phần 4 nói rằng phép vận chuyển một vòng là phép liên hợp, như trong @fig:pths-conjugation. Trong nhóm cơ bản của G5, chính phép liên hợp này là phép đổi điểm gốc (@thm:fgrp-basepoint).

::: figure fig:pths-conjugation {fig=f11-pths-conjugation width=0.7}
Phép vận chuyển một vòng. Một vòng $q$ tại $x$ và một đường $p$ từ $x$ tới $y$. Vòng $(p^{-1} \bullet q) \bullet p$ tại $y$ đi ngược dọc theo $p$ về $x$, đi quanh $q$, rồi đi xuôi dọc theo $p$ tới $y$.
:::

::: check chk:pths-transport

1. Cho $q : a = x$ và $p : x = y$. Tính $\mathrm{transport}^{z \mapsto a = z}(p, q)$ khi $p \equiv \mathrm{refl}_x$, và nói bạn dùng quy tắc nào.
2. Kiểu $u =^P_p v$ là gì khi $P$ là họ hằng với giá trị $B$?
3. Cho $q : x = x$ là một vòng và $p := q$. Phần 4 của @thm:pths-transport-paths cho kết quả gì khi vận chuyển $q$ dọc theo chính nó?
:::
