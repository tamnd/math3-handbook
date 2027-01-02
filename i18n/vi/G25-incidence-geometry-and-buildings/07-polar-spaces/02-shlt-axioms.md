---
title: "Một hoặc tất cả"
source: content/G25-incidence-geometry-and-buildings/07-polar-spaces/02-shlt-axioms.md
source_hash: "06baa775"
translator: agent
reviewed_by: ""
---

Trong mục này, ta biến câu của @sec:shlt-opening thành các tiên đề. Ta làm việc trong một [[partial-linear-space|không gian tuyến tính bộ phận]] (@def:plax-partial-linear), và ta xem mỗi đường thẳng là tập các điểm của nó. Vậy mỗi đường thẳng có ít nhất hai điểm, và hai điểm khác nhau nằm trên nhiều nhất một đường thẳng.

## Điểm cộng tuyến và không gian con

Hai điểm $x$ và $y$ là cộng tuyến, và ta viết $x \sim y$, nếu $x = y$ hoặc $x$ và $y$ cùng nằm trên một đường thẳng. Với một điểm $x$, gọi $x^\perp$ là tập các điểm $y$ với $y \sim x$. Vậy $x \in x^\perp$. Với một tập điểm $X$, gọi $X^\perp$ là tập các điểm cộng tuyến với mỗi điểm của $X$. Vậy $X^\perp$ là giao của các tập $x^\perp$ với $x \in X$, và $\emptyset^\perp$ là tập mọi điểm. Với hai điểm cộng tuyến khác nhau $a$ và $b$, ta viết $ab$ cho đường thẳng đi qua hai điểm đó.

Một không gian con là một tập điểm $S$ sao cho mỗi đường thẳng có hai điểm trong $S$ đều nằm trong $S$. Tập mọi điểm là một không gian con, và một giao của các không gian con là một không gian con. Vậy với mỗi tập điểm $X$, có một không gian con nhỏ nhất chứa $X$. Ta viết $\langle X \rangle$ để chỉ không gian con này, và viết $\langle p, X \rangle$ cho $\langle \{p\} \cup X \rangle$. Tập rỗng, một điểm đơn lẻ và một đường thẳng là các không gian con.

## Các tiên đề

::: definition def:shlt-polar-space (Không gian cực theo tiên đề) {lean="none: this library has not stated it yet"}
Một **không gian cực theo tiên đề** là một không gian tuyến tính bộ phận có ít nhất một đường thẳng và thỏa ba tiên đề:

- P1: mỗi đường thẳng có ít nhất ba điểm;
- P2: nếu $p$ là một điểm và $L$ là một đường thẳng với $p \notin L$, thì $p$ cộng tuyến với đúng một điểm của $L$ hoặc cộng tuyến với mọi điểm của $L$;
- P3: không có điểm nào cộng tuyến với mọi điểm.

Tiên đề P2 là **tiên đề một hoặc tất cả**.
:::

@fig:shlt-one-or-all cho thấy hai trường hợp của P2. Nếu $p \notin L$ cộng tuyến với hai điểm của $L$, thì $p$ cộng tuyến với mọi điểm của $L$. Tiên đề không cho phép một điểm không nhìn thấy điểm nào của một đường thẳng. Vậy tháp afin của @sec:shlt-opening không phải là một không gian cực, vì các đường thẳng song song. Bổ sung xạ ảnh của tháp là một không gian cực. Trong lưới, trường hợp "tất cả" không xảy ra.

::: figure fig:shlt-one-or-all {fig=g25-shlt-one-or-all width=0.8}
Hai trường hợp của tiên đề một hoặc tất cả P2. (a) Điểm $p$ cộng tuyến với đúng một điểm $x$ của đường thẳng $L$. (b) Điểm $p$ cộng tuyến với mọi điểm của $L$, và các đường thẳng từ $p$ đến $L$ lấp đầy một mặt phẳng.
:::

Tiên đề P3 loại trừ một trường hợp tầm thường. Lấy một không gian xạ ảnh bất kỳ và gọi nó là một không gian cực trong đó mọi điểm đều cộng tuyến. Không gian này thỏa P1 và P2, nhưng không có cấu trúc nào ngoài cấu trúc của không gian xạ ảnh. P3 nói rằng mỗi điểm có một điểm mà điểm đó không nhìn thấy.

::: lemma lem:shlt-span (Phần bù trực giao là không gian con) {lean="none: this library has not stated it yet"}
Giả sử $X$ là một tập điểm của một không gian tuyến tính bộ phận thỏa P2.

1. $X^\perp$ là một không gian con.
2. Nếu hai điểm bất kỳ của $X$ cộng tuyến, thì hai điểm bất kỳ của $\langle X \rangle$ cộng tuyến.
:::

::: proof
1. Giả sử $L$ là một đường thẳng có hai điểm $a, b \in X^\perp$, và giả sử $x \in X$. Nếu $x \in L$, thì mỗi điểm của $L$ cộng tuyến với $x$. Nếu $x \notin L$, thì $x$ cộng tuyến với hai điểm $a$ và $b$ của $L$, nên theo P2, $x$ cộng tuyến với mọi điểm của $L$. Vậy $L \subseteq x^\perp$ với mỗi $x \in X$, và $L \subseteq X^\perp$.
2. Mỗi điểm của $X$ cộng tuyến với mỗi điểm của $X$, nên $X \subseteq X^\perp$. Theo phần 1, tập $X^\perp$ là một không gian con, nên $\langle X \rangle \subseteq X^\perp$. Điều này nghĩa là mỗi điểm của $X$ cộng tuyến với mỗi điểm của $\langle X \rangle$, nên $X \subseteq \langle X \rangle^\perp$. Lại theo phần 1, $\langle X \rangle \subseteq \langle X \rangle^\perp$.
:::

## Không gian con kỳ dị và hạng

::: definition def:shlt-rank (Không gian con kỳ dị, hạng) {lean="none: this library has not stated it yet"}
Một **không gian con kỳ dị** của một không gian cực theo tiên đề là một không gian con trong đó hai điểm bất kỳ cộng tuyến. **Hạng của không gian cực** là số lớn nhất $n$ sao cho có một dãy
$$ S_1 \subset S_2 \subset \dots \subset S_n $$
gồm $n$ không gian con kỳ dị khác rỗng đôi một khác nhau. Nếu không có số lớn nhất, thì hạng là vô hạn.
:::

Một điểm đơn lẻ là một không gian con kỳ dị, và một đường thẳng cũng vậy. Vậy một điểm $x$ nằm trên một đường thẳng $L$ cho dãy $\{x\} \subset L$, và hạng ít nhất là $2$. Trong chương này, hạng luôn hữu hạn. Đây là một giả thiết trong mỗi khẳng định về không gian cực theo tiên đề. @thm:shlt-singular sẽ chỉ ra rằng mỗi không gian con kỳ dị là một không gian xạ ảnh, và khi đó hạng $n$ nghĩa là các không gian con kỳ dị lớn nhất có số chiều xạ ảnh $n - 1$.

Với lưới của @ex:shlt-grid, các không gian con kỳ dị là tập rỗng, các điểm và các đường thẳng, vì hai điểm nằm trên hai hàng khác nhau và trên hai cột khác nhau thì không cộng tuyến. Vậy lưới có hạng $2$. Trong hạng $2$, trường hợp "tất cả" của P2 không bao giờ xảy ra.

::: proposition prop:shlt-rank-two (Hạng hai) {lean="none: this library has not stated it yet"}
Giả sử $\mathcal{S}$ là một không gian cực theo tiên đề có hạng $2$.

1. Nếu $p$ là một điểm và $L$ là một đường thẳng với $p \notin L$, thì $p$ cộng tuyến với đúng một điểm của $L$.
2. Mỗi điểm nằm trên ít nhất hai đường thẳng.
:::

::: proof
1. Giả sử $p$ cộng tuyến với mọi điểm của $L$. Khi đó hai điểm bất kỳ của $X = L \cup \{p\}$ cộng tuyến, và theo @lem:shlt-span, không gian con $\langle X \rangle$ là kỳ dị. Với $x \in L$, dãy $\{x\} \subset L \subset \langle X \rangle$ có ba phần tử. Điều này không thể xảy ra trong hạng $2$. Vậy theo P2, điểm $p$ cộng tuyến với đúng một điểm của $L$.
2. Giả sử $p$ là một điểm. Có một đường thẳng $L_0$. Nếu $p \notin L_0$, thì $p$ cộng tuyến với một điểm $x_0$ của $L_0$, và $p x_0$ là một đường thẳng đi qua $p$. Vậy $p$ nằm trên một đường thẳng $L$. Theo P3, có một điểm $z$ với $z \not\sim p$. Theo phần 1, điểm $z$ cộng tuyến với đúng một điểm $x$ của $L$, và $x \ne p$. Đặt $M = zx$. Khi đó $M \ne L$, vì $z \notin L$, và do đó $L \cap M = \{x\}$.

    Theo P3, có một điểm $u$ với $u \not\sim x$. Khi đó $u$ không nằm trên $L$ và không nằm trên $M$. Theo phần 1, điểm $u$ cộng tuyến với đúng một điểm $y$ của $L$ và với đúng một điểm $v$ của $M$. Nếu $y = p$, thì $pu$ là một đường thẳng đi qua $p$, và đường thẳng này không phải là $L$, vì $u \notin L$. Vậy giả sử $y \ne p$, và đặt $K = uv$. Điểm $p$ không nằm trên $K$, vì điểm duy nhất của $L$ cộng tuyến với $u$ là $y$. Theo phần 1, điểm $p$ cộng tuyến với đúng một điểm $k$ của $K$.

    Ta chứng minh rằng $k \notin L$. Nếu $k \in L$, thì $k \sim u$ cho $k = y$, nên $y \in K$ và $y \sim v$. Ta có $y \ne x$, nên $y \notin M$, và $y$ cộng tuyến với hai điểm khác nhau $x$ và $v$ của $M$. Điều này không thể xảy ra theo phần 1. Vậy $k \notin L$, và $k \ne p$ vì $p \notin K$. Đường thẳng $pk$ là một đường thẳng thứ hai đi qua $p$.
:::

Vậy một không gian cực có hạng $2$ có tính chất lưới của @sec:shlt-opening, và chính lưới có hai đường thẳng đi qua mỗi điểm. Các không gian cực có hạng $2$ là các tứ giác suy rộng, là chủ đề của chương tiếp theo. Trong lưới, số đếm của phần 2 là chính xác.

::: example ex:shlt-small (Đếm điểm trong hạng hai)
Giả sử $\mathcal{S}$ là một không gian cực hữu hạn có hạng $2$, với đúng $s + 1$ điểm trên mỗi đường thẳng và đúng $t + 1$ đường thẳng đi qua mỗi điểm. Cố định một đường thẳng $L$. Theo phần 1, mỗi điểm không nằm trên $L$ cộng tuyến với đúng một điểm $x$ của $L$, nên điểm đó nằm trên một trong $t$ đường thẳng đi qua $x$ khác $L$. Mỗi đường thẳng trong số này có $s$ điểm không nằm trên $L$. Một điểm không nằm trên $L$ không thể nằm trên hai đường thẳng trong số này, vì khi đó điểm đó sẽ cộng tuyến với hai điểm của $L$. Vậy $\mathcal{S}$ có
$$ (s + 1) + (s + 1) t s = (s + 1)(1 + s t) $$
điểm. Lưới trên $\mathbb{F}_q$ có $s = q$ và $t = 1$, và công thức cho $(q + 1)^2$. Với $s = t = 2$, công thức cho $15$. Trong @sec:shlt-forms, ta gặp một không gian cực có các số này.
:::

## Các hệ tiên đề khác

Cameron đưa ra các tiên đề của Buekenhout và Shult dưới dạng BS1 đến BS4 [@cameronpps]. Ông phát biểu, và chứng minh một phần, rằng các tiên đề này tương đương với các tiên đề cũ hơn của Tits, là các tiên đề nói về các không gian con của mọi số chiều. BS1, BS2 và BS4 của ông là P1, P3 và P2 của ta, và BS3 của ông nói rằng mỗi dãy không gian con kỳ dị là hữu hạn. Có một khác biệt. Ta giả thiết rằng hai điểm nằm trên nhiều nhất một đường thẳng, vì ta bắt đầu từ một không gian tuyến tính bộ phận. Buekenhout và Shult không giả thiết điều này. Cameron kể rằng hai ông phải chứng minh điều đó trước, và ông gọi chứng minh đó là "khó một cách đáng ngạc nhiên". Với giả thiết của ta, phần này không cần đến, và phần còn lại của lý thuyết không đổi. Phần ghi chú của chương này nói thêm về lịch sử.

::: check chk:shlt-axioms
1. Trong lưới trên $\mathbb{F}_3$, giả sử $p$ là một điểm và $L$ là một đường thẳng không chứa $p$. Bao nhiêu điểm của $L$ cộng tuyến với $p$? Bao nhiêu điểm của lưới cộng tuyến với $p$?
2. Lấy các điểm và các đường thẳng của $\mathbf{P}^3(\mathbb{F}_2)$. Những tiên đề nào trong các tiên đề P1, P2, P3 đúng?
3. Trong một không gian cực, giả sử $x \sim y$ với $x \ne y$. Tập $\{x, y\}^\perp$ có phải là một không gian con không? Tập đó có kỳ dị không?
:::
