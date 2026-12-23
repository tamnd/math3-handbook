---
title: "Các bất đẳng thức Young, Hölder và Minkowski"
source: content/N6-measure/08-lp-spaces/02-lsp-holder.md
source_hash: "7f0c3d83"
translator: agent
reviewed_by: ""
---

Hai số mũ $p, q \in [1, \infty]$ với $\frac1p + \frac1q = 1$, trong đó $\frac1\infty = 0$, là các **số mũ liên hợp**. Vậy $1$ và $\infty$ liên hợp, $2$ liên hợp với chính nó, còn $3$ và $\frac32$ liên hợp. Với $1 < p < \infty$ số mũ liên hợp là $q = \frac{p}{p - 1}$, và $(p - 1)(q - 1) = 1$.

## Bất đẳng thức Young cho tích

@fig:lsp-young vẽ đường cong $y = x^{p - 1}$ với $p = 3$. Vì $(p - 1)(q - 1) = 1$, cùng đường cong đó là $x = y^{q - 1}$.

::: figure fig:lsp-young {fig=n6-lsp-young width=0.85}
Đường cong $y = x^{p - 1}$ với $p = 3$, với $a = 1.2$. Diện tích dưới đường cong trên $[0, a]$ là $\frac{a^p}{p}$ (xanh lam), và diện tích bên trái đường cong đến độ cao $b$ là $\frac{b^q}{q}$ (cam). Cùng nhau chúng phủ hình chữ nhật $[0, a] \times [0, b]$. Trái: $b = 1 < a^{p - 1}$. Phải: $b = 2 > a^{p - 1}$. Phần nằm ngoài hình chữ nhật là phần chênh lệch trong @eq:lsp-young-ab.
:::

::: proposition prop:lsp-young-ab (Bất đẳng thức Young cho tích)
Cho $1 < p < \infty$, cho $q$ là số mũ liên hợp của nó, và cho $a, b \ge 0$. Khi đó
$$ ab \le \frac{a^p}{p} + \frac{b^q}{q} , $$ {#eq:lsp-young-ab}
với dấu bằng xảy ra đúng khi $b = a^{p - 1}$.
:::

::: proof
Các diện tích là $\int_0^a x^{p - 1} \, dx = \frac{a^p}{p}$ và $\int_0^b y^{q - 1} \, dy = \frac{b^q}{q}$. Mỗi điểm $(x, y)$ của hình chữ nhật $[0, a] \times [0, b]$ hoặc có $y \le x^{p - 1}$, nên nằm dưới đường cong, hoặc có $y > x^{p - 1}$, nghĩa là $x < y^{q - 1}$, nên nằm bên trái đường cong. Do đó $ab \le \frac{a^p}{p} + \frac{b^q}{q}$. Hai miền chỉ gặp nhau trên đường cong, vốn có diện tích $0$, nên hiệu của hai vế là diện tích các phần của hai miền nằm ngoài hình chữ nhật. Nếu $b = a^{p - 1}$, đường cong đi qua góc $(a, b)$. Khi đó miền dưới đường cong nằm dưới độ cao $b$, và miền bên trái đường cong nằm bên trái $x = a$, nên hiệu bằng $0$. Nếu $b < a^{p - 1}$, thì $b^{q - 1} < a$, và miền dưới đường cong chứa các điểm với $b^{q - 1} < x < a$ và $b < y < x^{p - 1}$. Tập này có diện tích dương và nằm phía trên hình chữ nhật. Nếu $b > a^{p - 1}$, miền bên trái đường cong theo cùng cách chứa một tập có diện tích dương nằm bên phải hình chữ nhật. Trong cả hai trường hợp bất đẳng thức là ngặt.
:::

## Bất đẳng thức Hölder

Chẳng hạn, cho $f(x) = x$ và $g(x) = x^2$ trên $[0, 1]$. Khi đó $\int f g = \frac14$, còn $\lVert f \rVert_2 \lVert g \rVert_2 = (\frac13 \cdot \frac15)^{1/2} \approx 0.258$. Định lý nói rằng số thứ nhất không bao giờ vượt quá số thứ hai.

::: theorem thm:lsp-holder (Bất đẳng thức Hölder)
Cho $p$ và $q$ là các số mũ liên hợp, và cho $f$ và $g$ là các hàm. Khi đó
$$ \lVert f g \rVert_1 \le \lVert f \rVert_p \, \lVert g \rVert_q . $$ {#eq:lsp-holder}
Với $1 < p < \infty$ và $0 < \lVert f \rVert_p, \lVert g \rVert_q < \infty$, dấu bằng xảy ra đúng khi $|f|^p / \lVert f \rVert_p^p = |g|^q / \lVert g \rVert_q^q$ hầu khắp nơi.
:::

::: proof
Với $p = 1$, $|f g| \le |f| \, \lVert g \rVert_\infty$ hầu khắp nơi; lấy tích phân. Trường hợp $p = \infty$ cũng vậy. Cho $1 < p < \infty$. Nếu $\lVert f \rVert_p = 0$, thì $f = 0$ hầu khắp nơi, và cả hai vế bằng $0$. Điều tương tự đúng với $g$. Nếu một chuẩn bằng $\infty$ và chuẩn kia khác $0$, không có gì phải chứng minh. Ngược lại đặt $F = |f| / \lVert f \rVert_p$ và $G = |g| / \lVert g \rVert_q$, sao cho $\int F^p = \int G^q = 1$. Theo @eq:lsp-young-ab tại mỗi điểm,
$$ \int F G \, d\mu \le \frac1p \int F^p \, d\mu + \frac1q \int G^q \, d\mu = 1 , $$
và suy ra @eq:lsp-holder. Dấu bằng xảy ra đúng khi hàm $\frac{F^p}{p} + \frac{G^q}{q} - F G \ge 0$ có tích phân $0$, nên nó bằng $0$ hầu khắp nơi. Theo @prop:lsp-young-ab điều này nghĩa là $G = F^{p - 1}$, tức là $G^q = F^p$, hầu khắp nơi.
:::

Đây là **bất đẳng thức Hölder**. Với $p = q = 2$ nó là bất đẳng thức Cauchy-Schwarz $\int |f g| \le \lVert f \rVert_2 \lVert g \rVert_2$. Trong ví dụ trên, $g / f = x$ không là hằng số, nên bất đẳng thức là ngặt.

## Bất đẳng thức Minkowski

::: theorem thm:lsp-minkowski (Bất đẳng thức Minkowski)
Cho $1 \le p \le \infty$ và $f, g \in L^p(\mu)$. Khi đó $\lVert f + g \rVert_p \le \lVert f \rVert_p + \lVert g \rVert_p$.
:::

::: proof
Với $p = 1$, lấy tích phân $|f + g| \le |f| + |g|$. Với $p = \infty$, đây là cận của @sec:lsp-norms. Cho $1 < p < \infty$. Theo @eq:lsp-sum-bound, $\lVert f + g \rVert_p < \infty$. Vì $(p - 1) q = p$, bất đẳng thức Hölder cho
$$ \int |f| \, |f + g|^{p - 1} \le \lVert f \rVert_p \Big( \int |f + g|^p \Big)^{1/q} = \lVert f \rVert_p \, \lVert f + g \rVert_p^{p - 1} , $$
và điều tương tự với $g$ thay cho $f$. Cộng hai bất đẳng thức và dùng $|f + g|^p \le (|f| + |g|) \, |f + g|^{p - 1}$:
$$ \lVert f + g \rVert_p^p \le \big( \lVert f \rVert_p + \lVert g \rVert_p \big) \lVert f + g \rVert_p^{p - 1} . $$
Nếu $\lVert f + g \rVert_p > 0$, chia cho $\lVert f + g \rVert_p^{p - 1}$.
:::

Đây là **bất đẳng thức Minkowski**, bất đẳng thức tam giác của $\lVert \cdot \rVert_p$. Vậy $L^p(\mu)$ là một không gian định chuẩn với $1 \le p \le \infty$, với khoảng cách $\lVert f - g \rVert_p$. Với $p = 1$, dấu bằng xảy ra mỗi khi $f g \ge 0$. Đó là lý do hình cầu đơn vị của $p = 1$ trong @fig:lsp-unit-balls có các cạnh phẳng.

## Bất đẳng thức Jensen

Trên một không gian xác suất tích phân là một giá trị trung bình, và một hàm lồi của một giá trị trung bình không vượt quá giá trị trung bình của hàm lồi. Với $\varphi(t) = t^2$ điều này nói rằng $(\int f)^2 \le \int f^2$.

::: proposition prop:lsp-jensen (Bất đẳng thức Jensen)
Cho $\mu(X) = 1$, cho $\varphi$ lồi trên một khoảng mở $I$, và cho $f$ khả tích với giá trị trong $I$. Khi đó $\int f \, d\mu \in I$, và
$$ \varphi\Big( \int f \, d\mu \Big) \le \int \varphi \circ f \, d\mu , $$ {#eq:lsp-jensen}
trong đó vế phải có thể bằng $\infty$.
:::

::: proof
Cho $t_0 = \int f$. Nếu $I$ có một đầu mút trái $\alpha$, thì $f - \alpha > 0$, nên $\int (f - \alpha) > 0$ theo @prop:lint-zero-ae, và $t_0 > \alpha$. Điều tương tự đúng tại một đầu mút phải, nên $t_0 \in I$. Theo @lem:mvt-three-chords, mỗi hệ số góc của một dây cung của $\varphi$ bên trái $t_0$ không vượt quá mỗi hệ số góc của một dây cung bên phải. Vậy có một số $c$ nằm giữa chúng với
$$ \varphi(t) \ge \varphi(t_0) + c \, (t - t_0) \qquad (t \in I) . $$
Các cận này trên các hệ số góc cũng làm cho $\varphi$ liên tục, nên $\varphi \circ f$ đo được. Nó nằm trên hàm khả tích $\varphi(t_0) + c (f - t_0)$, nên tích phân của nó được xác định, và lấy tích phân cho $\int \varphi \circ f \ge \varphi(t_0) + c (t_0 - t_0) = \varphi(t_0)$.
:::

Đây là **bất đẳng thức Jensen**. P1 phát biểu nó cho các kỳ vọng (@thm:jensen), và @sec:lsp-link-p1 so sánh hai phát biểu.

## Các bao hàm

Trên $(0, 1)$ hàm $x^{-a}$ với $a > 0$ thuộc $L^p$ đúng khi $a p < 1$, vì $\int_0^1 x^{-ap} \, dx$ hữu hạn đúng khi đó. Trên $(1, \infty)$ nó thuộc $L^p$ đúng khi $a p > 1$. Gần $0$ một lũy thừa lớn làm một đỉnh nhọn tệ hơn. Gần $\infty$ nó làm một cái đuôi tốt hơn. @fig:lsp-inclusions vẽ hai trường hợp.

::: figure fig:lsp-inclusions {fig=n6-lsp-inclusions width=0.95}
Trái: $x^{-1/2}$ trên $(0, 1]$ (xanh lam) có diện tích $2$, nhưng bình phương của nó $x^{-1}$ (cam) có diện tích vô hạn, nên $x^{-1/2}$ thuộc $L^1(0, 1)$ và không thuộc $L^2(0, 1)$. Phải: $x^{-1}$ trên $[1, \infty)$ (xanh lam) có diện tích vô hạn, nhưng bình phương của nó $x^{-2}$ (cam) có diện tích $1$, nên $x^{-1}$ thuộc $L^2(1, \infty)$ và không thuộc $L^1(1, \infty)$.
:::

Không có không gian nào trong hai không gian $L^1(\mathbb{R})$ và $L^2(\mathbb{R})$ chứa không gian kia. Một độ đo hữu hạn không có đuôi, và độ đo đếm không có đỉnh nhọn, nên trong hai trường hợp này có một bao hàm đúng.

::: proposition prop:lsp-inclusions (Các bao hàm)
Cho $1 \le p < r \le \infty$.

1. Nếu $\mu(X) < \infty$, thì $\lVert f \rVert_p \le \mu(X)^{1/p - 1/r} \lVert f \rVert_r$, nên $L^r(\mu) \subseteq L^p(\mu)$.
2. Với độ đo đếm trên $\mathbb{N}$, $\lVert x \rVert_r \le \lVert x \rVert_p$, nên $\ell^p \subseteq \ell^r$.
:::

::: proof
1. Với $r = \infty$, $\int |f|^p \le \lVert f \rVert_\infty^p \, \mu(X)$. Với $r < \infty$, áp dụng bất đẳng thức Hölder cho $|f|^p \cdot 1$ với số mũ $\frac{r}{p}$ và số mũ liên hợp của nó $\frac{r}{r - p}$:
$$ \int |f|^p \le \Big( \int |f|^r \Big)^{p/r} \mu(X)^{1 - p/r} . $$
Lấy lũy thừa $\frac1p$ của cả hai vế.
2. Cả hai vế thay đổi cùng tỉ lệ với $x$, nên cho $\lVert x \rVert_p = 1$. Khi đó mỗi $|x_k| \le 1$, nên $|x_k|^r \le |x_k|^p$ và $\sum_k |x_k|^r \le 1$. Với $r = \infty$, mỗi $|x_k| \le \lVert x \rVert_p$.
:::

Trên một không gian xác suất phần 1 nói rằng $\lVert f \rVert_p$ tăng theo $p$, như với hàm $f$ của @fig:lsp-opening.

::: check chk:lsp-holder
1. Tìm các số mũ liên hợp của $4$ và của $\frac54$.
2. Kiểm tra @eq:lsp-young-ab với $p = 2$, $a = 3$ và $b = 1$. Khi nào nó là một đẳng thức với $a = 3$?
3. Với những $p$ nào thì $x^{-1/3}$ thuộc $L^p(0, 1)$?
:::
