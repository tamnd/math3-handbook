---
title: "Các không gian con kỳ dị là xạ ảnh"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/04-shlt-singular.md
source_hash: "626d9c5d"
translator: agent
reviewed_by: ""
---

Trong không gian cực của một dạng, các không gian con kỳ dị là các không gian con hoàn toàn kỳ dị của không gian vectơ. Vậy mỗi không gian con kỳ dị là một không gian xạ ảnh $\mathbf{P}(U)$. Trong mục này, ta chứng minh cùng điều đó chỉ từ các tiên đề: mỗi không gian con kỳ dị của một không gian cực theo tiên đề thỏa các tiên đề V1, V2 và V3 của một [[synthetic-projective-space|không gian xạ ảnh tổng hợp]] (@def:vebl-space). Các chứng minh không dùng giả thiết hạng hữu hạn.

Giả sử $\mathcal{S}$ là một không gian cực theo tiên đề. Ta dùng đi dùng lại hai hệ quả của P2. Giả sử $p$ là một điểm và $L$ là một đường thẳng.

- Nếu $p \notin L$ và $p$ cộng tuyến với hai điểm khác nhau của $L$, thì $p$ cộng tuyến với mọi điểm của $L$. Ta viết $p \perp L$ nếu $p$ cộng tuyến với mọi điểm của $L$, kể cả khi $p \in L$.
- Tập $p^\perp$ cắt mỗi đường thẳng.

## Ba bổ đề

::: lemma lem:shlt-separate (Tách hai điểm) {lean="none: this library has not stated it yet"}
Giả sử $a \ne b$ là hai điểm cộng tuyến. Khi đó có một điểm cộng tuyến với $a$ và không cộng tuyến với $b$.
:::

::: proof
Đặt $L = ab$. Theo P3, có một điểm $z$ với $z \not\sim b$. Khi đó $z \notin L$, và theo P2, điểm $z$ cộng tuyến với đúng một điểm $c$ của $L$, trong đó $c \ne b$. Nếu $c = a$, thì $z$ là điểm mà ta cần. Vậy giả sử $c \ne a$. Đặt $M = zc$, nên $L \cap M = \{c\}$. Điểm $a$ không nằm trên $M$. Ngoài ra $c$ là điểm duy nhất của $M$ cộng tuyến với $a$, vì $a \sim z$ sẽ cho một điểm thứ hai của $L$ cộng tuyến với $z$.

Theo P3, có một điểm $u$ với $u \not\sim c$. Khi đó $u$ không nằm trên $L$ và không nằm trên $M$, và $u$ cộng tuyến với đúng một điểm $a'$ của $L$ và với đúng một điểm $m'$ của $M$. Ở đây $a' \ne c$ và $m' \ne c$. Nếu $a' = a$, thì $u \sim a$ và $u \not\sim b$, và $u$ là điểm mà ta cần. Vậy giả sử $a' \ne a$, và đặt $N = u m'$. Điểm $a$ không nằm trên $N$, vì $a \not\sim u$. Vậy $a$ cộng tuyến với đúng một điểm $n$ của $N$.

Ta chứng minh rằng $n \notin L$. Nếu $n \in L$, thì $n \sim u$ cho $n = a'$, nên $a' \sim m'$. Điểm $m'$ không nằm trên $L$, và $m'$ cộng tuyến với hai điểm $a'$ và $c$ của $L$. Vậy $m' \perp L$, và $m' \sim a$. Nhưng $c$ là điểm duy nhất của $M$ cộng tuyến với $a$, và $m' \ne c$. Vậy $n \notin L$, và tương tự, $n \ne m'$.

Bây giờ giả sử $n \sim b$. Khi đó $n \notin L$ cộng tuyến với $a$ và với $b$, nên $n \perp L$ và $n \sim c$. Điểm $c$ không nằm trên $N$, vì $c \not\sim u$. Nhưng $c$ cộng tuyến với hai điểm khác nhau $m'$ và $n$ của $N$, nên $c \sim u$. Đây là một mâu thuẫn. Vậy $n \sim a$ và $n \not\sim b$.
:::

::: lemma lem:shlt-hyperbolic (Hai điểm không cộng tuyến) {lean="none: this library has not stated it yet"}
Giả sử $x \not\sim y$ là hai điểm, và đặt $Y = x^\perp \cap y^\perp$. Nếu $Y$ chứa một đường thẳng, thì các điểm của $Y$ cùng với các đường thẳng nằm trong $Y$ tạo thành một không gian cực theo tiên đề.
:::

::: proof
Theo @lem:shlt-span, tập $Y$ là một không gian con. Vậy hai điểm của $Y$ cộng tuyến trong $\mathcal{S}$ thì cộng tuyến trong $Y$, vì đường thẳng đi qua hai điểm đó nằm trong $Y$. Điều này cho ngay không gian tuyến tính bộ phận, P1 và P2. Có một đường thẳng theo giả thiết.

Với P3, giả sử $p \in Y$. Khi đó $p \ne x$, vì $x \notin y^\perp$. Theo @lem:shlt-separate, có một điểm $w$ với $w \sim x$ và $w \not\sim p$. Đặt $K = xw$. Khi đó $y \notin K$, và $y$ cộng tuyến với đúng một điểm $q$ của $K$, vì $y \not\sim x$. Ta có $q \sim x$ và $q \sim y$, nên $q \in Y$. Điểm $p$ không nằm trên $K$, vì $p \not\sim w$. Nếu $p \sim q$, thì $p$ cộng tuyến với hai điểm $x$ và $q$ của $K$, và do đó cộng tuyến với $w$. Điều này không xảy ra, nên $q$ là một điểm của $Y$ không cộng tuyến với $p$.
:::

Trong lưới của @ex:shlt-grid, tập $Y$ có hai điểm và không có đường thẳng nào. Trong không gian cực của dạng $x_1 y_1 + x_2 y_2 + x_3 y_3$ trên $F^6$, lấy $x = e_1$ và $y = f_1$, là các vectơ đơn vị của $x_1$ và $y_1$. Khi đó $Y$ gồm các điểm kỳ dị của không gian con $\langle e_2, f_2, e_3, f_3 \rangle$, và đây là một lưới.

::: lemma lem:shlt-perp-line (Một điểm nhìn thấy một đường thẳng) {lean="none: this library has not stated it yet"}
Giả sử $N$ là một đường thẳng và $h \notin N$ là một điểm với $h \perp N$. Khi đó có một điểm $w$ với $w \perp N$ và $w \not\sim h$.
:::

::: proof
Giả sử $l \in N$. Theo P3, có một điểm $y$ với $y \not\sim l$. Khi đó $y$ cộng tuyến với đúng một điểm $m'$ của $N$, và với đúng một điểm $h'$ của đường thẳng $K = lh$. Ở đây $m' \ne l$ và $h' \ne l$. Vì $N \cap K = \{l\}$, ta có $m' \ne h'$. Điểm $m'$ không nằm trên $K$, và $m'$ cộng tuyến với hai điểm $l$ và $h$ của $K$, vì $h \perp N$. Vậy $m' \perp K$ và $m' \sim h'$.

Cả $m'$ và $h'$ đều nằm trong $Y' = l^\perp \cap y^\perp$. Tập này là một không gian con, nên tập này chứa đường thẳng $m' h'$. Theo @lem:shlt-hyperbolic, tập này là một không gian cực theo tiên đề. Theo @lem:shlt-separate, áp dụng trong $Y'$, có một điểm $w \in Y'$ với $w \sim m'$ và $w \not\sim h'$. Khi đó $w$ cộng tuyến với hai điểm $l$ và $m'$ của $N$, nên $w \perp N$. Nếu $w \sim h$, thì $w$ cộng tuyến với hai điểm $l$ và $h$ của $K$, nên $w \perp K$ và $w \sim h'$. Điều này không xảy ra, nên $w \not\sim h$.
:::

## Định lý

Mỗi không gian con kỳ dị $S$ cho một hình học điểm-đường: các điểm của $S$, cùng với các đường thẳng của $\mathcal{S}$ nằm trong $S$. Ta chứng minh rằng đây là một không gian xạ ảnh. Tiên đề khó là V2, và ta chứng minh tiên đề này bằng một mặt phẳng $\Pi$ mà ta dựng từ một điểm $X$ và một đường thẳng $N$. Kế hoạch:

1. Ta tìm điểm $X$, một điểm $y$ với $y \not\sim X$, và đường thẳng $N$ gồm các điểm cộng tuyến với $y$. Tập $\Pi$ là hợp của các đường thẳng $Xh$ với $h \in N$.
2. Ta chứng minh rằng $\Pi$ là một không gian con. Bước này dùng @lem:shlt-perp-line trong không gian cực $X^\perp \cap y^\perp$.
3. Ta chứng minh rằng mỗi đường thẳng của $\Pi$ cắt mỗi đường thẳng $Xh$, nhờ một điểm $w$ nhìn thấy đúng đường thẳng $Xh$ của $\Pi$.
4. Tương tự, hai đường thẳng bất kỳ của $\Pi$ cắt nhau, và V2 suy ra từ đó.

::: theorem thm:shlt-singular (Các không gian con kỳ dị là xạ ảnh) {lean="none: this library has not stated it yet"}
Giả sử $S$ là một không gian con kỳ dị của một không gian cực theo tiên đề $\mathcal{S}$. Các điểm của $S$ cùng với các đường thẳng của $\mathcal{S}$ nằm trong $S$ tạo thành một không gian xạ ảnh tổng hợp. Các không gian con của không gian xạ ảnh này là các không gian con của $\mathcal{S}$ nằm trong $S$.
:::

::: proof
Hai điểm khác nhau của $S$ cộng tuyến, đường thẳng đi qua hai điểm đó nằm trong $S$, và đó là đường thẳng duy nhất đi qua hai điểm đó. Đây là V1. V3 là P1. Câu cuối cùng đúng, vì các đường thẳng của $S$ là các đường thẳng của $\mathcal{S}$ nằm trong $S$.

Với V2, giả sử $A, B, C, E$ là bốn điểm đôi một khác nhau của $S$ sao cho các đường thẳng $AB$ và $CE$ cắt nhau. Như trong đoạn sau @def:vebl-space, ta có thể giả thiết rằng không có ba điểm nào trong bốn điểm này cùng nằm trên một đường thẳng. Khi đó $L = AB$ và $M = CE$ là hai đường thẳng khác nhau, và hai đường thẳng này cắt nhau tại một điểm $X$ không phải là một trong bốn điểm đó.

Bước 1. Theo P3, có một điểm $y$ với $y \not\sim X$. Điểm này cộng tuyến với đúng một điểm $l$ của $L$ và với đúng một điểm $m$ của $M$, và $l, m, X$ là ba điểm đôi một khác nhau. Đặt $Y = X^\perp \cap y^\perp$. Các điểm $l$ và $m$ nằm trong $S$, nên hai điểm này cộng tuyến, và $l, m \in Y$. Vậy $Y$ chứa đường thẳng $N = lm$, và theo @lem:shlt-hyperbolic, $Y$ là một không gian cực theo tiên đề. Điểm $X$ không nằm trong $Y$. Vậy với mỗi $h \in N$, ta có $h \sim X$ và $h \ne X$. Đặt
$$ \Pi = \{X\} \cup \bigcup_{h \in N} Xh. $$
Không gian con $S$ chứa $X$ và $N$, nên $\Pi \subseteq S$. Vậy hai điểm bất kỳ của $\Pi$ cộng tuyến. Ngoài ra $L = Xl$ và $M = Xm$ nằm trong $\Pi$.

Bước 2: $\Pi$ là một không gian con. Giả sử $P \ne P'$ là các điểm của $\Pi$, đặt $K = PP'$, và giả sử một điểm $z \in K$ không nằm trong $\Pi$. Điểm $z$ nằm trong $S$, nên $z \sim X$. Điểm $y$ cộng tuyến với đúng một điểm $h_0$ của đường thẳng $Xz$, và $h_0 \ne X$. Vậy $h_0 \in Y$. Nếu $h_0 \in N$, thì $Xz = Xh_0$ và $z \in \Pi$. Vậy $h_0 \notin N$. Nhưng $h_0 \in S$, nên $h_0 \perp N$. Theo @lem:shlt-perp-line trong không gian cực $Y$, có một điểm $w \in Y$ với $w \perp N$ và $w \not\sim h_0$. Với mỗi $h \in N$, điểm $w$ cộng tuyến với $X$ và với $h$, nên $w \perp Xh$. Vậy $w$ cộng tuyến với mỗi điểm của $\Pi$. Nói riêng, $w \perp K$, nên $w \sim z$. Bây giờ $w$ cộng tuyến với $X$ và với $z$, nên $w \perp Xz$ và $w \sim h_0$. Đây là một mâu thuẫn.

Bước 3: mỗi đường thẳng $K$ trong $\Pi$ cắt mỗi đường thẳng $Xh$ với $h \in N$. Giả sử $h_2 \ne h$ là một điểm thứ hai của $N$. Theo @lem:shlt-separate trong $Y$, có một điểm $w \in Y$ với $w \sim h$ và $w \not\sim h_2$. Khi đó $w \perp Xh$, và $h$ là điểm duy nhất của $N$ cộng tuyến với $w$. Giả sử $z \in \Pi$ với $z \sim w$ và $z \ne X$, và giả sử $z \in Xh''$ với $h'' \in N$. Khi đó $w$ cộng tuyến với $X$ và $z$, nên $w \perp Xh''$ và $w \sim h''$, và do đó $h'' = h$. Vậy các điểm của $\Pi$ cộng tuyến với $w$ là các điểm của $Xh$. Điểm $w$ không nằm trong $\Pi$, vì $w \not\sim h_2$. Vậy $w \notin K$, và theo P2, $w$ cộng tuyến với một điểm của $K$. Điểm này nằm trên $Xh$.

Bước 4: hai đường thẳng bất kỳ $K$ và $K'$ trong $\Pi$ cắt nhau. Nếu $X \in K$, thì $K = Xh$ với một $h \in N$ nào đó, và Bước 3 áp dụng được. Vậy giả sử $X \notin K$. Khi đó $X \perp K$, và theo @lem:shlt-perp-line, có một điểm $w$ với $w \perp K$ và $w \not\sim X$. Giả sử $z \in \Pi$ với $z \sim w$, và giả sử $z \notin K$. Khi đó $z \ne X$, và theo Bước 3, đường thẳng $Xz$ cắt $K$ tại một điểm $k \ne z$. Điểm $w$ cộng tuyến với $k$ và với $z$, nên $w \perp Xz$ và $w \sim X$. Điều này không xảy ra. Vậy các điểm của $\Pi$ cộng tuyến với $w$ là các điểm của $K$. Ta có $w \notin \Pi$, vì $w \not\sim X$. Vậy $w$ cộng tuyến với một điểm của $K'$, và điểm này nằm trên $K$.

Cuối cùng, $A, C \in \Pi$ và $B, E \in \Pi$. Theo Bước 2, các đường thẳng $AC$ và $BE$ nằm trong $\Pi$, và theo Bước 4, hai đường thẳng này cắt nhau. Đây là V2.
:::

Vậy mỗi không gian con kỳ dị là một không gian xạ ảnh theo nghĩa của Chương 3. Ta dùng các từ của Chương 3 cho không gian này: số chiều của một không gian con kỳ dị, các siêu phẳng của nó và các không gian con của nó. Theo câu cuối cùng của định lý, các không gian con của $S$ là các không gian con kỳ dị nằm trong $S$. Một không gian con kỳ dị có số chiều $2$ được gọi là một mặt phẳng kỳ dị.

::: check chk:shlt-singular
1. Trong chứng minh của @lem:shlt-separate, vì sao $u$ không nằm trên $L$ và không nằm trên $M$?
2. Giả sử $x \not\sim y$ trong lưới trên $\mathbb{F}_q$. Tập $x^\perp \cap y^\perp$ có bao nhiêu điểm?
3. Trong Bước 3 của chứng minh của @thm:shlt-singular, vì sao $w \perp Xh$?
:::
