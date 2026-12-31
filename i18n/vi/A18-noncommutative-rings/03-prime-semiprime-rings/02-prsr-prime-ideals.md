---
title: "Iđêan nguyên tố và vành nguyên tố"
source: content/A18-noncommutative-rings/03-prime-semiprime-rings/02-prsr-prime-ideals.md
source_hash: "a783b1b8"
translator: agent
reviewed_by: ""
---

Ta kiểm tra một iđêan nguyên tố của một vành không giao hoán bằng các iđêan, không phải bằng các phần tử. Một phép thử tương đương dùng các phần tử có thừa số ở giữa tự do.

Trong chương này, mọi vành đều có phần tử đơn vị $1$, và một iđêan là một iđêan hai phía, trừ khi ta nói “iđêan trái” hoặc “iđêan phải”. Với $a, b \in R$, ta viết $aRb$ cho tập mọi $arb$ với $r \in R$, và $RaR$ cho iđêan sinh bởi $a$, tức là tập các tổng hữu hạn $\sum x_i a y_i$. Tích $IJ$ của các iđêan được định nghĩa như trong @sec:prsr-opening; cùng định nghĩa đó cho tích $IJ$ của các iđêan trái và của các iđêan phải.

::: definition def:prsr-prime (Iđêan nguyên tố, vành nguyên tố) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $R$ là một vành. Một **iđêan nguyên tố của vành không giao hoán** $R$ là một iđêan $P \neq R$ sao cho với mọi iđêan $I$ và $J$ của $R$
$$ IJ \subseteq P \implies I \subseteq P \text{ hoặc } J \subseteq P . $$
Vành $R$ là một **vành nguyên tố** khi $0$ là một iđêan nguyên tố của $R$.
:::

Điều kiện $P \neq R$ là một phần của định nghĩa. Vì vậy vành $0$ không có iđêan nguyên tố nào, và nó không phải là vành nguyên tố.

::: proposition prop:prsr-elements (Dạng phần tử) {lean="none: Mathlib has no prime two-sided ideals of noncommutative rings"}
Cho $P \neq R$ là một iđêan của một vành $R$. Các điều sau là tương đương.

1. $P$ là nguyên tố.
2. Với mọi $a, b \in R$, nếu $aRb \subseteq P$, thì $a \in P$ hoặc $b \in P$.
3. Với mọi iđêan trái $I$ và $J$, nếu $IJ \subseteq P$, thì $I \subseteq P$ hoặc $J \subseteq P$.
4. Với mọi iđêan phải $I$ và $J$, nếu $IJ \subseteq P$, thì $I \subseteq P$ hoặc $J \subseteq P$.

Hơn nữa, $P$ là nguyên tố khi và chỉ khi $R/P$ là một vành nguyên tố.
:::

::: proof
Từ 1 suy ra 2. Cho $aRb \subseteq P$. Iđêan $(RaR)(RbR)$ gồm các tổng hữu hạn của các tích $x a y z b w$ với $x, y, z, w \in R$. Mỗi tích đó bằng $x (a (yz) b) w$, và nó thuộc $P$, vì $P$ là một iđêan. Vậy $(RaR)(RbR) \subseteq P$. Theo 1, $RaR \subseteq P$ hoặc $RbR \subseteq P$, và do đó $a \in P$ hoặc $b \in P$.

Từ 2 suy ra 3. Cho $IJ \subseteq P$ với $I \not\subseteq P$, và chọn $a \in I$ với $a \notin P$. Cho $b \in J$. Với mọi $r \in R$ ta có $rb \in J$, vì $J$ là một iđêan trái. Vậy $arb = a(rb) \in IJ \subseteq P$. Do đó $aRb \subseteq P$, và 2 cho $b \in P$. Vậy $J \subseteq P$.

Từ 2 suy ra 4 theo cùng cách đó. Lúc này $a \in I$ và $ar \in I$, vì $I$ là một iđêan phải, nên $arb = (ar)b \in IJ$.

Từ 3 suy ra 1, và từ 4 suy ra 1, vì một iđêan vừa là một iđêan trái vừa là một iđêan phải.

Với khẳng định cuối, viết $\bar x$ cho ảnh của $x$ trong $\bar R = R/P$. Khi đó $\bar a \bar R \bar b = 0$ khi và chỉ khi $aRb \subseteq P$, và $\bar a = 0$ khi và chỉ khi $a \in P$. Ngoài ra $\bar R \neq 0$, vì $P \neq R$. Vậy điều kiện 2 cho $P$ chính là điều kiện 2 cho iđêan $0$ của $\bar R$.
:::

Với một vành nguyên tố, dạng phần tử nói rằng: $R \neq 0$, và nếu $aRb = 0$, thì $a = 0$ hoặc $b = 0$.

::: proposition prop:prsr-first-examples (Những vành nguyên tố đầu tiên) {lean="none: Mathlib has no prime rings that do not commute"}
Cho $R$ là một vành.

1. Nếu $R$ là một miền, thì $R$ là vành nguyên tố.
2. Nếu $R$ là vành đơn, thì $R$ là vành nguyên tố.
3. Với $n \geq 1$, vành $M_n(R)$ là nguyên tố khi và chỉ khi $R$ là nguyên tố.
4. Nếu $R$ giao hoán, thì một iđêan $P$ là nguyên tố theo nghĩa của @def:prsr-prime khi và chỉ khi nó là nguyên tố theo nghĩa của A4, @def:rquo-prime-ideal.
:::

::: proof
1. Một miền khác $0$. Nếu $aRb = 0$, thì $ab = a \cdot 1 \cdot b = 0$, nên $a = 0$ hoặc $b = 0$.

2. Một [[simple-ring|vành đơn]] khác $0$, và các iđêan của nó là $0$ và $R$. Cho $I$ và $J$ là các iđêan khác không. Khi đó $I = J = R$ và $IJ = R \neq 0$. Vậy $IJ = 0$ buộc $I = 0$ hoặc $J = 0$.

3. Cho $R$ là nguyên tố, và cho $A, B \in M_n(R)$ khác không. Chọn các phần tử $a = A_{ij} \neq 0$ và $b = B_{kl} \neq 0$, và chọn $r \in R$ với $arb \neq 0$. Ma trận $A (r E_{jk}) B$ có phần tử $A_{ij} \, r \, B_{kl} = arb$ ở vị trí $(i, l)$, theo @eq:prsr-matrix-units. Vậy $A \, M_n(R) \, B \neq 0$, và $M_n(R)$ là nguyên tố theo @prop:prsr-elements. Ngoài ra $M_n(R) \neq 0$, vì $R \neq 0$.

Ngược lại, cho $M_n(R)$ là nguyên tố. Khi đó $M_n(R) \neq 0$, nên $R \neq 0$. Cho $a, b \in R$ với $aRb = 0$. Với mọi ma trận $X$ ta có $E_{11} X E_{11} = X_{11} E_{11}$, nên
$$ (a E_{11}) X (b E_{11}) = a X_{11} b \, E_{11} = 0 . $$
Vậy $a E_{11} = 0$ hoặc $b E_{11} = 0$, tức là $a = 0$ hoặc $b = 0$.

4. Trong một vành giao hoán, $arb = abr$. Vậy $aRb \subseteq P$ khi và chỉ khi $ab \in P$: một chiều lấy $r = 1$, và chiều kia dùng việc $P$ là một iđêan. Do đó điều kiện 2 của @prop:prsr-elements chính là điều kiện của @def:rquo-prime-ideal.
:::

Vành $M_n(D)$ trên một [[division-ring|vành chia]] $D$ là vành đơn (A6, @thm:artw-matrix-simple), nên nó là vành nguyên tố. Vành $M_2(\mathbb{Z})$ của @sec:prsr-opening là vành nguyên tố theo 1 và 3. Một vành nguyên tố không nhất thiết là một miền, và cũng không nhất thiết là vành đơn.

::: example ex:prsr-matrices-z (Các iđêan nguyên tố của một vành ma trận trên các số nguyên)
Cho $n \geq 1$. Theo A6, @prop:artw-matrix-ideals, các iđêan của $M_n(\mathbb{Z})$ là các $M_n(m\mathbb{Z})$ với $m \geq 0$. Phép rút gọn từng phần tử modulo $m$ là một đồng cấu vành từ $M_n(\mathbb{Z})$ lên $M_n(\mathbb{Z}/m)$ với hạt nhân $M_n(m\mathbb{Z})$. Vậy
$$ M_n(\mathbb{Z}) / M_n(m\mathbb{Z}) \cong M_n(\mathbb{Z}/m) . $$
Theo @prop:prsr-elements và @prop:prsr-first-examples, $M_n(m\mathbb{Z})$ là nguyên tố khi và chỉ khi $\mathbb{Z}/m$ là một vành nguyên tố. Một vành giao hoán là vành nguyên tố khi và chỉ khi nó là một miền, theo phần 4. Vậy các iđêan nguyên tố của $M_n(\mathbb{Z})$ là $0$ và các iđêan $M_n(p\mathbb{Z})$ với các số nguyên tố $p$. Chúng tương ứng với các iđêan nguyên tố của $\mathbb{Z}$.
:::

## Ma trận tam giác

Cho $T$ là vành các ma trận tam giác trên
$$ (a, b, c) = \begin{pmatrix} a & b \\ 0 & c \end{pmatrix} , \qquad a, b, c \in \mathbb{Z} . $$
Tích là $(a, b, c)(a', b', c') = (aa', ab' + bc', cc')$. Cho $N = \{(0, b, 0)\}$, và đặt $\alpha(a, b, c) = a$ và $\gamma(a, b, c) = c$. Đây là các đồng cấu vành từ $T$ lên $\mathbb{Z}$. Hạt nhân của chúng là $\ker \alpha = \{(0, b, c)\}$ và $\ker \gamma = \{(a, b, 0)\}$.

::: example ex:prsr-triangular (Các iđêan nguyên tố của vành tam giác)
Các iđêan nguyên tố của $T$ là các iđêan
$$ \alpha^{-1}(p\mathbb{Z}) = \{(a, b, c) : p \mid a\} \quad \text{và} \quad \gamma^{-1}(p\mathbb{Z}) = \{(a, b, c) : p \mid c\} , $$
trong đó $p$ là $0$ hoặc một số nguyên tố. Mỗi iđêan đó đều chứa $N$.

Trước hết, các iđêan này là nguyên tố. Vành $T/\alpha^{-1}(p\mathbb{Z})$ đẳng cấu với $\mathbb{Z}/p\mathbb{Z}$ qua $\alpha$, và $\mathbb{Z}/p\mathbb{Z}$ là một miền. Một miền là vành nguyên tố, nên iđêan đó là nguyên tố theo @prop:prsr-elements. Điều tương tự đúng với $\gamma$.

Bây giờ cho $P$ là một iđêan nguyên tố của $T$. Khi đó $N^2 = 0 \subseteq P$, nên $N \subseteq P$. Cho $e = (1, 0, 0)$ và $f = (0, 0, 1)$. Với mọi $t = (a, b, c)$ ta có $e t f = (0, b, 0) \in N \subseteq P$. Vậy $eTf \subseteq P$, và @prop:prsr-elements cho $e \in P$ hoặc $f \in P$.

Cho $f \in P$. Khi đó $P$ chứa $(0, b, c) = (0, b, 0) + c f$ với mọi $b, c$, nên $\ker \alpha \subseteq P$. Theo A4, @thm:rquo-correspondence, $P$ tương ứng với iđêan $\alpha(P)$ của $T/\ker \alpha \cong \mathbb{Z}$. Iđêan này là nguyên tố, vì $T/P \cong \mathbb{Z}/\alpha(P)$ là một vành nguyên tố. Vậy $\alpha(P) = p\mathbb{Z}$ với $p$ nguyên tố hoặc $p = 0$, và $P = \alpha^{-1}(p\mathbb{Z})$. Nếu $e \in P$, cùng lập luận đó với $\gamma$ cho $P = \gamma^{-1}(p\mathbb{Z})$.
:::

Vậy các iđêan nguyên tố của $T$ tạo thành hai bản sao của các iđêan nguyên tố của $\mathbb{Z}$, và hai bản sao này không có iđêan chung nào. Mỗi iđêan của bản sao thứ nhất chứa $(0, 0, 1)$, còn không iđêan nào của bản sao thứ hai chứa phần tử đó. @fig:prsr-triangular vẽ chúng.

::: figure fig:prsr-triangular {fig=a18-prsr-triangular width=0.9}
Các iđêan nguyên tố của vành $T$ các ma trận nguyên tam giác trên. Cây bên trái chứa các iđêan nguyên tố $\alpha^{-1}(p\mathbb{Z})$ với các số nguyên tố $p$; các ma trận của chúng có một bội của $p$ ở góc $a$. Cây bên phải chứa các iđêan nguyên tố $\gamma^{-1}(p\mathbb{Z})$, dùng góc $c$. Các iđêan nguyên tố tối tiểu $\ker \alpha$ và $\ker \gamma$ nằm ở dưới cùng, và mỗi đoạn thẳng đi lên tới một iđêan nguyên tố lớn hơn.
:::

Trên một trường $k$, cùng lập luận đó cho đúng hai iđêan nguyên tố của vành tam giác: $\{(0, b, c)\}$ và $\{(a, b, 0)\}$. Chương trình của chúng ta liệt kê mọi iđêan của các vành tam giác với hệ số trong $\mathbb{Z}/p$, khi $p = 2, 3, 5$. Mỗi vành có $5$ iđêan, và đúng $2$ trong số đó là nguyên tố, như lập luận đã nói.

::: check chk:prsr-prime-ideals

1. Vì sao vành $0$ không phải là vành nguyên tố?
2. Chỉ ra rằng $M_2(4\mathbb{Z})$ không phải là một iđêan nguyên tố của $M_2(\mathbb{Z})$, bằng hai iđêan có tích nằm trong nó.
3. Trong vành tam giác $T$ trên $\mathbb{Z}$, tìm $a, b \notin N$ sao cho $aTb \subseteq N$.
:::
