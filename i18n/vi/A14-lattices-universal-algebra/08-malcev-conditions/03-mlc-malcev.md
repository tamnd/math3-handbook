---
title: "Định lý Mal'cev"
source: content/A14-lattices-universal-algebra/08-malcev-conditions/03-mlc-malcev.md
source_hash: "c97f8c45"
translator: agent
reviewed_by: ""
---

Nhắc lại từ Chương 7 rằng $x$, $y$ và $z$ là các biến khác nhau trong $X_\omega$. Ta đọc một hạng thức $p \in T(\{x, y, z\})$ như một hạng thức ba biến, theo thứ tự $x, y, z$, với phép toán hạng thức $p^A$ trên một đại số $A$. Với các hạng thức $r_1, r_2, r_3$, cho $p(r_1, r_2, r_3)$ là ảnh của $p$ qua đồng cấu $T(\{x, y, z\}) \to T(X_\omega)$ biến $x, y, z$ thành $r_1, r_2, r_3$ (@lem:hsp-term-universal). Cho $h \colon T(X_\omega) \to A$ là một đồng cấu. Khi đó hợp của hai đồng cấu này biến $x, y, z$ thành $h(r_1), h(r_2), h(r_3)$. Vậy
$$ h(p(r_1, r_2, r_3)) = p^A(h(r_1), h(r_2), h(r_3)) . $$ {#eq:mlc-substitute}

::: definition def:mlc-malcev-term (Hạng thức Mal'cev) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Một hạng thức $p \in T(\{x, y, z\})$ là một **hạng thức Mal'cev** cho một lớp $\mathcal{K}$ các đại số khi
$$ \mathcal{K} \models p(x, x, y) \approx y \qquad\text{và}\qquad \mathcal{K} \models p(x, y, y) \approx x . $$ {#eq:mlc-malcev-identities}
Một phép toán ba ngôi $f$ trên một tập $A$ là một *phép toán Mal'cev* khi $f(a, a, b) = b$ và $f(a, b, b) = a$ với mọi $a, b \in A$.
:::

Burris và Sankappanavar định nghĩa các hạng thức Mal'cev theo cách này [@burrissankappanavar1981, Chapter II, Definition 12.8, p. 81]. Theo @lem:hsp-renaming, ta đọc các đồng nhất thức trên tập biến nào cũng được. Theo @eq:mlc-substitute, $p$ là một hạng thức Mal'cev cho $\mathcal{K}$ khi và chỉ khi $p^A$ là một phép toán Mal'cev với mỗi $A \in \mathcal{K}$. Bổ đề tiếp theo đọc ra các đồng nhất thức từ một đại số tự do. Burris và Sankappanavar chứng minh trường hợp trong đó $\tau$ đồng nhất một số biến với nhau [@burrissankappanavar1981, Chapter II, Lemma 12.1, pp. 77-78].

::: lemma lem:mlc-substitution (Đồng nhất thức từ đại số tự do) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp, cho $W \subseteq X_\omega$ khác rỗng, và cho $F = F_{\mathcal{V}}(W)$. Cho $P \subseteq W \times W$, và đặt $\bar{P} = \{ (\bar{w}, \bar{w}') : (w, w') \in P \}$. Cho $\tau \colon T(W) \to T(X_\omega)$ là một đồng cấu thỏa mãn $\tau(w) = \tau(w')$ với mỗi $(w, w') \in P$. Nếu $q, q' \in T(W)$ và $(\bar{q}, \bar{q}') \in \operatorname{Cg}^F(\bar{P})$, thì $\mathcal{V} \models \tau(q) \approx \tau(q')$.
:::

::: proof
Cho $A \in \mathcal{V}$, và cho $h \colon T(X_\omega) \to A$ là một đồng cấu. Theo @thm:hsp-free-universal (2), có một đồng cấu $g \colon F \to A$ thỏa mãn $g(\bar{w}) = h(\tau(w))$ với mọi $w \in W$. Ánh xạ tự nhiên $r \mapsto \bar{r}$ là một đồng cấu $T(W) \to F$. Vậy $r \mapsto g(\bar{r})$ và $h \circ \tau$ là các đồng cấu $T(W) \to A$ trùng nhau trên $W$. Theo @lem:hsp-term-universal, chúng bằng nhau.

Với $(w, w') \in P$, ta được $g(\bar{w}) = h(\tau(w)) = h(\tau(w')) = g(\bar{w}')$. Vậy $\bar{P} \subseteq \ker g$. Hạt nhân là một tương đẳng (@def:alc-kernel), nên $\operatorname{Cg}^F(\bar{P}) \subseteq \ker g$. Do đó $h(\tau(q)) = g(\bar{q}) = g(\bar{q}') = h(\tau(q'))$. Điều này đúng với mỗi $A$ và $h$, nên $\mathcal{V} \models \tau(q) \approx \tau(q')$.
:::

Kế hoạch của chứng minh tiếp theo rất ngắn. Trong đại số tự do trên $x, y, z$, một đường đi từ $\bar{x}$ đến $\bar{z}$ có một bước trong $\operatorname{Cg}(\bar{x}, \bar{y})$ rồi một bước trong $\operatorname{Cg}(\bar{y}, \bar{z})$. Tính giao hoán cho một đường đi có các bước theo thứ tự ngược lại, qua một $\bar{p}$ nào đó. Bổ đề biến mỗi bước của đường đi mới thành một đồng nhất thức của @eq:mlc-malcev-identities. @fig:mlc-malcev-proof cho thấy hai đường đi.

::: theorem thm:mlc-malcev (Định lý Mal'cev) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Cho $\mathcal{V}$ là một đa tạp. Các điều sau tương đương:

(a) $\mathcal{V}$ có tương đẳng giao hoán;

(b) đại số tự do $F_{\mathcal{V}}(\{x, y, z\})$ có tương đẳng giao hoán;

(c) $\mathcal{V}$ có một hạng thức Mal'cev.
:::

::: proof
(a) $\Rightarrow$ (b). Theo @thm:hsp-free-universal (1), $F_{\mathcal{V}}(\{x, y, z\}) \in \mathsf{SP}(\mathcal{V}) = \mathcal{V}$.

(b) $\Rightarrow$ (c). Cho $F = F_{\mathcal{V}}(\{x, y, z\})$, $\theta = \operatorname{Cg}^F(\bar{x}, \bar{y})$ và $\varphi = \operatorname{Cg}^F(\bar{y}, \bar{z})$. Khi đó $\bar{x} \mathrel{\theta} \bar{y} \mathrel{\varphi} \bar{z}$, nên $(\bar{x}, \bar{z}) \in \theta \circ \varphi = \varphi \circ \theta$. Mỗi phần tử của $F$ là lớp của một hạng thức. Vậy có một $p \in T(\{x, y, z\})$ thỏa mãn $\bar{x} \mathrel{\varphi} \bar{p} \mathrel{\theta} \bar{z}$.

Cho $\tau_1$ biến $x, y, z$ thành $x, y, y$. Nó đồng nhất $y$ và $z$, cặp sinh ra $\varphi$. Theo @lem:mlc-substitution với $(\bar{x}, \bar{p}) \in \varphi$, ta có $\mathcal{V} \models x \approx p(x, y, y)$. Cho $\tau_2$ biến $x, y, z$ thành $x, x, y$. Nó đồng nhất $x$ và $y$, nên bổ đề với $(\bar{p}, \bar{z}) \in \theta$ cho $\mathcal{V} \models p(x, x, y) \approx y$. Vậy $p$ là một hạng thức Mal'cev cho $\mathcal{V}$.

(c) $\Rightarrow$ (a). Cho $p$ là một hạng thức Mal'cev, cho $A \in \mathcal{V}$, và viết $p$ cho $p^A$. Cho $\theta, \varphi \in \operatorname{Con} A$ và $a \mathrel{\theta} b \mathrel{\varphi} c$. Theo @prop:hsp-term-preserved (2),
$$ a = p(a, b, b) \mathrel{\varphi} p(a, b, c) \mathrel{\theta} p(b, b, c) = c . $$
Bước thứ nhất chỉ đổi đối số thứ ba, từ $b$ thành $c$. Bước thứ hai chỉ đổi đối số thứ nhất, từ $a$ thành $b$. Vậy $\theta \circ \varphi \subseteq \varphi \circ \theta$ với mọi $\theta, \varphi \in \operatorname{Con} A$. Đổi chỗ $\theta$ và $\varphi$ để được bao hàm thức kia.
:::

::: figure fig:mlc-malcev-proof {fig=a14-mlc-malcev-proof width=0.75}
Đại số tự do $F_{\mathcal{V}}(\{x, y, z\})$ trong chứng minh của @thm:mlc-malcev. Đường đi phía trên đi qua $\bar{y}$, trước hết trong $\theta = \operatorname{Cg}(\bar{x}, \bar{y})$, sau đó trong $\varphi = \operatorname{Cg}(\bar{y}, \bar{z})$. Đường đi phía dưới đi qua $\bar{p}$, trước hết trong $\varphi$, sau đó trong $\theta$. Hai nhãn bên dưới đường đi phía dưới cho đồng nhất thức mà mỗi bước của đường đi đó cho ra: $x \approx p(x, y, y)$ và $p(x, x, y) \approx y$.
:::

Đây là **định lý Mal'cev**, từ bài báo năm 1954 của ông, “On the general theory of algebraic systems” [@malcev1954]. Sách này trích dẫn định lý qua Burris và Sankappanavar [@burrissankappanavar1981, Chapter II, Theorem 12.2, pp. 78-79] và qua Freese và McKenzie [@freesemckenzie1987, Theorem 2.1, p. 15]. Burris và Sankappanavar phát biểu sự tương đương của (a) và (b) thành Định lý 12.7 của họ [@burrissankappanavar1981, Chapter II, p. 81]. Day phát biểu định lý dưới cùng dạng đó [@day1969, p. 167].

::: example ex:mlc-groups-rings (Nhóm, vành và môđun)
Theo @exr:alc-malcev-term (2), $xy^{-1}z$ là một hạng thức Mal'cev cho các nhóm và $x - y + z$ là một hạng thức Mal'cev cho các vành. Hạng thức $x - y + z$ cũng là một hạng thức Mal'cev cho các môđun trên một vành, theo cùng phép tính đó trong nhóm $(M, +)$. Vậy ba đa tạp này có tương đẳng giao hoán.

Trong vành $\mathbb{Z}$, cho $\theta_4 = \theta_{4\mathbb{Z}}$ và $\theta_6 = \theta_{6\mathbb{Z}}$, như trong @prop:alc-rings-ideals. Khi đó $0 \mathrel{\theta_4} 4 \mathrel{\theta_6} 10$. Hạng thức cho $d = 0 - 4 + 10 = 6$, và quả thật $0 \mathrel{\theta_6} 6 \mathrel{\theta_4} 10$. Vì $4\mathbb{Z} + 6\mathbb{Z} = 2\mathbb{Z}$, @exr:mlc-ideals cho $\theta_4 \circ \theta_6 = \theta_2 = \theta_6 \circ \theta_4$.
:::

Theo @ex:mlc-chain-three và @thm:mlc-malcev, đa tạp các dàn không có hạng thức Mal'cev. @exr:alc-malcev-term (3) cho một sự kiện mạnh hơn trên $\mathbf{2}$.

::: example ex:mlc-boolean (Đại số Boole)
Cho $p = (x \wedge y') \vee (x \wedge z) \vee (y' \wedge z)$. Trong mỗi đại số Boole, luật phân phối, các luật $a \wedge 1 = a$ và $a \vee 0 = a$, và các luật $a \wedge a' = 0$ và $a \vee a' = 1$ của @def:bool-algebra cho
$$ p(x, y, y) = (x \wedge (y' \vee y)) \vee (y' \wedge y) = x , \qquad p(x, x, z) = (x \wedge x') \vee ((x \vee x') \wedge z) = z . $$
Vậy $p$ là một hạng thức Mal'cev cho các đại số Boole, và chúng lập thành một đa tạp có tương đẳng giao hoán. Trên $\{0, 1\}$, các giá trị là:

| $x y z$ | $000$ | $001$ | $010$ | $011$ | $100$ | $101$ | $110$ | $111$ |
|---|---|---|---|---|---|---|---|---|
| $p$ | $0$ | $1$ | $0$ | $0$ | $1$ | $1$ | $0$ | $1$ |

Trong sáu cột có $y = z$ hoặc $x = y$, $p$ cho $x$ hoặc $z$, đúng như phải thế. Tại $010$ và $101$, các đồng nhất thức không ràng buộc $p$, và ở đó $p$ cho $x$. Vậy $p(x, y, x) \approx x$ cũng đúng, vì các đại số Boole lập thành $\mathsf{V}(\mathbf{2})$ (@exr:hsp-boolean). Chương 9 dùng đồng nhất thức thứ ba này.
:::

Một tựa nhóm của Chương 6 có một phép nhân và hai phép chia. Ở đây $x \backslash y$ là phần tử $w$ duy nhất thỏa mãn $xw = y$, và $x / y$ là phần tử $w$ duy nhất thỏa mãn $wy = x$. Trong mục này, $x / y$ là phép chia phải này, không phải một đại số thương.

::: proposition prop:mlc-quasigroup (Tựa nhóm) {lean="none: this book found no form at commit fc4f59e577f; the tie waits for Math3/A14/Ch08Malcev.lean"}
Hạng thức $p(x, y, z) = (x / (y \backslash y)) \cdot (y \backslash z)$ là một hạng thức Mal'cev cho đa tạp các tựa nhóm. Vậy đa tạp này có tương đẳng giao hoán.
:::

::: proof
Ta dùng bốn luật của các tựa nhóm trong Chương 6: $x \backslash (xy) = y$, $x(x \backslash y) = y$, $(xy)/y = x$ và $(x/y)y = x$. Luật $x (x \backslash x) = x$ cho $x / (x \backslash x) = (x(x \backslash x)) / (x \backslash x) = x$. Vậy
$$ p(x, x, z) = (x / (x \backslash x)) \cdot (x \backslash z) = x (x \backslash z) = z , \qquad p(x, z, z) = (x / (z \backslash z)) \cdot (z \backslash z) = x . $$
Các tựa nhóm lập thành một đa tạp, vì các đồng nhất thức định nghĩa chúng. Áp dụng @thm:mlc-malcev.
:::

Burris và Sankappanavar cho hạng thức này [@burrissankappanavar1981, Chapter II, Section 12, p. 79].

::: example ex:mlc-latin (Một tựa nhóm cấp 3)
Cho $x \cdot y = 2x + 2y$ trên $\mathbb{Z}/3$. Mỗi hàng và mỗi cột của bảng của phép toán này là một hoán vị, nên bảng là một hình vuông Latinh:

| $\cdot$ | $0$ | $1$ | $2$ |
|---|---|---|---|
| $0$ | $0$ | $2$ | $1$ |
| $1$ | $2$ | $1$ | $0$ |
| $2$ | $1$ | $0$ | $2$ |

Phương trình $x \cdot w = y$ có nghĩa là $w = -x - y$, nên $x \backslash y = -x - y$. Tương tự, $x / y = -x - y$. Khi đó $y \backslash y = y$, và
$$ p(x, y, z) = (-x - y) \cdot (-y - z) = -(-x - y) - (-y - z) = x + 2y + z = x - y + z . $$
Phép toán $\cdot$ không có tính kết hợp, vì $(0 \cdot 0) \cdot 1 = 2$ và $0 \cdot (0 \cdot 1) = 1$. Vậy $p$ không phải là hạng thức $xy^{-1}z$ của một nhóm với phép nhân $\cdot$. @fig:mlc-quasigroup cho thấy bảng và các giá trị của $p$.
:::

::: figure fig:mlc-quasigroup {fig=a14-mlc-quasigroup width=0.8}
Trái: hình vuông Latinh của $x \cdot y = 2x + 2y$ trên $\mathbb{Z}/3$. Phải: bảng $p$ của các giá trị $p(0, y, z)$, với các hàng $y$ và các cột $z$. Các giá trị này trùng với $x - y + z$ theo modulo $3$.
:::

::: check chk:mlc-malcev

1. Với những đa tạp nào thì hạng thức $x$ là một hạng thức Mal'cev?
2. Trong $\mathbb{Z}$, cho $a = 1$, $b = 5$ và $c = 11$, nên $a \equiv b \pmod 4$ và $b \equiv c \pmod 6$. Hãy tìm $d$ thỏa mãn $a \equiv d \pmod 6$ và $d \equiv c \pmod 4$.
:::
