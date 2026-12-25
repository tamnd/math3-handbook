---
title: Bất đẳng thức Jensen
source: content/P1-probability/04-expectation/07-exp-jensen.md
source_hash: "9973f4da"
translator: agent
reviewed_by: ""
---

Phương sai không âm, nên $\mathbb{E}[X^2] \ge \mathbb{E}[X]^2$ (@prop:variance-formula). Đặt $\varphi(x) = x^2$. Khi đó bất đẳng thức nói rằng $\mathbb{E}[\varphi(X)] \ge \varphi(\mathbb{E}[X])$: trung bình của các bình phương không nhỏ hơn bình phương của trung bình. Điều này cũng đúng với $|x|$, với $e^x$ và với mọi hàm lồi khác. Với một biến chỉ có hai giá trị, đó chính là định nghĩa của tính lồi: dây cung nằm phía trên đồ thị. Mục này chứng minh điều đó cho mọi biến ngẫu nhiên.

## Đường thẳng tựa

Một hàm lồi trên một khoảng mở có, tại mỗi điểm của đồ thị, một đường thẳng đi qua điểm đó và nằm phía dưới đồ thị. Với một hàm khả vi, tiếp tuyến làm được việc này (@prop:convex-second-derivative). Hàm $|x|$ không có tiếp tuyến tại 0, nhưng mỗi đường thẳng $cx$ với $-1 \le c \le 1$ đều nằm phía dưới đồ thị của nó và chạm đồ thị tại 0. Ta dùng hệ số góc của các dây cung $s(x, y) = \frac{\varphi(y) - \varphi(x)}{y - x}$, như trong @lem:mvt-three-chords.

::: lemma lem:exp-supporting-line (Đường thẳng tựa)
Cho $\varphi$ lồi trên một khoảng mở $I$ (@def:convex-function), và cho $m \in I$. Tồn tại một số $c$ sao cho
$$ \varphi(x) \ge \varphi(m) + c (x - m) \quad \text{với mọi } x \in I . $$
:::

::: proof
Cho $x < m < y$ là các điểm của $I$; chúng tồn tại vì $I$ mở. Theo @lem:mvt-three-chords, $s(x, m) \le s(x, y) \le s(m, y)$. Vậy mỗi hệ số góc $s(x, m)$ với $x < m$ đều không lớn hơn mỗi hệ số góc $s(m, y)$ với $y > m$. Tập các hệ số góc $s(x, m)$ với $x < m$ khác rỗng và bị chặn trên, nên nó có cận trên đúng $c$, và $c \le s(m, y)$ với mọi $y > m$.

Với $x < m$: $s(x, m) \le c$ có nghĩa là $\varphi(m) - \varphi(x) \le c (m - x)$, tức là $\varphi(x) \ge \varphi(m) + c(x - m)$. Với $y > m$: $s(m, y) \ge c$ có nghĩa là $\varphi(y) - \varphi(m) \ge c (y - m)$, cũng là bất đẳng thức đó tại $y$. Tại $x = m$, ta có dấu bằng.
:::

::: lean lem:exp-supporting-line
:::

## Bất đẳng thức

::: theorem thm:jensen (Bất đẳng thức Jensen)
Cho $\varphi$ lồi trên một khoảng mở $I$. Cho $X$ là một biến ngẫu nhiên khả tích nhận giá trị trong $I$, sao cho $\varphi(X)$ khả tích. Khi đó $\mathbb{E}[X] \in I$, và
$$ \varphi\big(\mathbb{E}[X]\big) \le \mathbb{E}\big[\varphi(X)\big] . $$
Với $\varphi$ lõm, bất đẳng thức đổi chiều: $\varphi(\mathbb{E}[X]) \ge \mathbb{E}[\varphi(X)]$.
:::

::: proof
Trước hết, $m = \mathbb{E}[X]$ nằm trong $I = (\alpha, \beta)$. Giả sử $\beta$ hữu hạn. Khi đó $X < \beta$, nên $m \le \beta$ theo tính đơn điệu. Nếu $m = \beta$, thì $Y = \beta - X > 0$ có $\mathbb{E}[Y] = 0$. Theo bất đẳng thức Markov, $\mathbb{P}(Y \ge \frac1n) \le n \, \mathbb{E}[Y] = 0$ với mọi $n$, và theo tính liên tục của xác suất, $\mathbb{P}(Y > 0) = 0$. Điều này mâu thuẫn với $Y > 0$. Vậy $m < \beta$, và tương tự $m > \alpha$ khi $\alpha$ hữu hạn.

Bây giờ lấy số $c$ của @lem:exp-supporting-line cho điểm $m$. Tại mỗi kết cục, $\varphi(X) \ge \varphi(m) + c(X - m)$. Cả hai vế đều khả tích, nên tính đơn điệu và tính tuyến tính (@thm:linearity-expectation) cho
$$ \mathbb{E}[\varphi(X)] \ge \varphi(m) + c \, (\mathbb{E}[X] - m) = \varphi(m) . $$
Với $\varphi$ lõm, áp dụng kết quả này cho hàm lồi $-\varphi$.
:::

::: lean thm:jensen
:::

@fig:exp-jensen minh họa chứng minh. Đường thẳng tựa tại kỳ vọng nằm phía dưới đồ thị. Kỳ vọng của $\varphi(X)$ không nhỏ hơn kỳ vọng của đường thẳng, và kỳ vọng của đường thẳng là giá trị của đường thẳng tại $\mathbb{E}[X]$, tức là $\varphi(\mathbb{E}[X])$.

::: figure fig:exp-jensen {fig=p1-jensen width=0.85}
Bất đẳng thức Jensen cho $\varphi(x) = e^x$ và $X$ có phân phối đều trên $\{0, 1, 2\}$. Trung bình của ba điểm $(x, e^x)$ (chấm rỗng) nằm phía trên đồ thị, ở độ cao $\mathbb{E}[e^X] \approx 3.70$. Đồ thị tại kỳ vọng $\mathbb{E}[X] = 1$ có độ cao $e \approx 2.72$. Đường thẳng tựa tại 1 là tiếp tuyến, và nó nằm phía dưới đồ thị.
:::

## Ví dụ

::: example ex:exp-jensen-examples (Hệ quả của bất đẳng thức Jensen)
1. $\varphi(x) = x^2$: $\mathbb{E}[X]^2 \le \mathbb{E}[X^2]$, tức là phương sai không âm.
2. $\varphi(x) = |x|$: $|\mathbb{E}[X]| \le \mathbb{E}[|X|]$, như trong @sec:exp-linearity.
3. $\varphi(x) = e^{tx}$: $e^{t \, \mathbb{E}[X]} \le \mathbb{E}[e^{tX}]$. Chương 10 dùng dạng này để có các cận dạng mũ cho đuôi.
4. $\varphi(x) = \frac1x$ trên $(0, \infty)$: với $X > 0$, $\frac{1}{\mathbb{E}[X]} \le \mathbb{E}\big[\frac1X\big]$. Điều này giải thích chiếc xe của @pit:exp-g-of-mean: thời gian trung bình cho mỗi kilômét không nhỏ hơn thời gian ứng với tốc độ trung bình.
:::

::: example ex:exp-am-gm (Ví dụ mẫu: các trung bình của những số dương)
Cho $a_1, \ldots, a_n > 0$, và cho $X$ nhận mỗi giá trị $a_k$ với xác suất $\frac1n$. Hàm $\ln$ lõm trên $(0, \infty)$, nên bất đẳng thức Jensen cho hàm lõm cho
$$ \ln\Big(\frac{a_1 + \cdots + a_n}{n}\Big) = \ln \mathbb{E}[X] \ge \mathbb{E}[\ln X] = \frac{\ln a_1 + \cdots + \ln a_n}{n} = \ln \sqrt[n]{a_1 \cdots a_n} . $$
Vì $\exp$ tăng, trung bình cộng không nhỏ hơn trung bình nhân. Với $X$ hữu hạn, đây cũng là @prop:jensen-finite, với các trọng số $t_k = \frac1n$.
:::

Một phản ví dụ: không có tính lồi, bất đẳng thức có thể sai theo cả hai chiều. Cho $\varphi(x) = x^3$ trên $\mathbb{R}$, một hàm không lồi trên $(-\infty, 0)$. Khi $X = \pm 1$ với xác suất bằng nhau, $\varphi(\mathbb{E}[X]) = 0 = \mathbb{E}[X^3]$. Khi $X$ bằng $-1$ hoặc $-3$ với xác suất bằng nhau, $\varphi(\mathbb{E}[X]) = -8$ và $\mathbb{E}[X^3] = -14$, nên bất đẳng thức sai. Khi $X$ bằng $1$ hoặc $3$, bất đẳng thức đúng.

::: pitfall pit:exp-jensen-direction (Vế nào lớn hơn?)
Rất dễ viết bất đẳng thức Jensen theo chiều ngược lại. Một cách thử nhanh: lấy $\varphi(x) = x^2$ và $X = \pm 1$. Khi đó $\varphi(\mathbb{E}[X]) = 0$ và $\mathbb{E}[\varphi(X)] = 1$. Vậy với $\varphi$ lồi, giá trị của hàm tại kỳ vọng là vế nhỏ hơn. Ngoài ra, hãy kiểm tra rằng $\varphi$ lồi trên một khoảng chứa mọi giá trị của $X$, chứ không chỉ ở gần kỳ vọng.
:::

::: check chk:exp-jensen
1. Dùng bất đẳng thức Jensen để so sánh $\mathbb{E}[\sqrt X]$ với $\sqrt{\mathbb{E}[X]}$ khi $X \ge 0$.
2. Với $X$ có phân phối đều trên $\{1, 2, 3, 4\}$, hãy tính hai vế của bất đẳng thức Jensen cho $\varphi(x) = x^2$.
3. Tìm số $c$ của @lem:exp-supporting-line cho $\varphi(x) = |x|$ tại các điểm $m = 2$ và $m = -1$. Tại $m = 0$, những số $c$ nào thỏa mãn?
:::
