---
title: "Tổng của một chuỗi cấp số nhân vô hạn"
source: content/S20-sequences-and-series/11-infinite-geometric-series/01-igs-formula.md
source_hash: "2ae40cab"
translator: agent
reviewed_by: ""
---

Ở Chương 5, ta đã cộng $n$ số hạng đầu tiên của một cấp số nhân. Bây giờ ta cộng tất cả các số hạng, với ý nghĩa của @def:inf-sum. Số $S$ là [[sum-of-infinite-series|tổng]] của một chuỗi nếu với mọi $\varepsilon > 0$, có một $N$ sao cho $|S_n - S| < \varepsilon$ với mọi $n \ge N$, trong đó $S_n$ là các [[series-partial-sum|tổng riêng]].

::: definition def:igs-series (Chuỗi cấp số nhân vô hạn)
Một **chuỗi cấp số nhân vô hạn** là một [[infinite-series|chuỗi vô hạn]] $a + ar + ar^2 + \dots$ có các số hạng là các số hạng của một cấp số nhân với số hạng đầu $a$ và công bội $r$. Các tổng riêng của nó là $S_n = a + ar + \dots + ar^{n-1}$.
:::

Chuỗi của Zeno $\frac12 + \frac14 + \frac18 + \dots$ trong @thm:inf-halves có $a = \frac12$ và $r = \frac12$, và tổng của nó là 1. Khoảng cách $1 - S_n = \frac{1}{2^n}$ của nó giảm một nửa sau mỗi bước. Cùng ý tưởng đó dùng được với mọi công bội nằm giữa $-1$ và 1.

## Công thức

::: theorem thm:igs-sum (Tổng của một chuỗi cấp số nhân vô hạn)
Cho $|r| < 1$. Khi đó chuỗi $a + ar + ar^2 + \dots$ có tổng, và
$$ a + ar + ar^2 + \dots = \frac{a}{1 - r}. $$
:::

::: proof
Đặt $S = \frac{a}{1 - r}$. Vì $r \ne 1$, @thm:gsm-sum cho
$$ S_n = \frac{a(1 - r^n)}{1 - r} = S - \frac{a}{1 - r}\,r^n, \quad\text{nên}\quad S - S_n = \frac{a}{1 - r}\,r^n. $$
Nếu $a = 0$, thì mọi $S_n$ đều bằng 0, và $S$ cũng vậy. Cho $a \ne 0$. Các khoảng cách $b_n = \frac{ar}{1 - r}\,r^{n-1}$ tạo thành một cấp số nhân với công bội $r$. Vì $|r| < 1$, phần 2 của @thm:gsq-size cho, với mọi $\varepsilon > 0$, một $N$ sao cho $|b_n| < \varepsilon$ với mọi $n \ge N$. Vậy $|S_n - S| < \varepsilon$ với mọi $n \ge N$, và $S$ là tổng của chuỗi.
:::

Nói bằng lời: tổng bằng số hạng đầu chia cho 1 trừ công bội. Chứng minh cho nhiều hơn tổng. Nó cho khoảng cách chính xác sau $n$ số hạng:
$$ S - S_n = \frac{ar^n}{1 - r}. $$
Đây là số hạng đầu tiên bị bỏ ra, $ar^n$, chia cho $1 - r$. Nếu $0 < r < 1$ và $a > 0$, mọi khoảng cách đều dương, nên các tổng riêng leo lên tới $S$ và không bao giờ vượt qua nó. Nếu $r < 0$, dấu của khoảng cách đổi sau mỗi bước, nên các tổng riêng nhảy lên trên $S$ rồi quay xuống dưới. @fig:igs-partial cho thấy cả hai trường hợp.

::: figure fig:igs-partial {fig=s20-igs-partial width=1}
Các tổng riêng $S_1$ đến $S_8$ dưới dạng các chấm, với số hạng đầu là 1. (a) Với $r = \frac12$, chúng leo lên tới đường nét đứt tại 2. (b) Với $r = -\frac12$, chúng nhảy lên trên và xuống dưới đường nét đứt tại $\frac23$, và các bước nhảy nhỏ dần. (c) Với $r = -1$, chúng là $1, 0, 1, 0, \dots$ và không ổn định.
:::

::: example ex:igs-alternate (Các dấu thay đổi)
Với $1 - \frac12 + \frac14 - \frac18 + \dots$, ta có $a = 1$ và $r = -\frac12$. Tổng là $\frac{1}{1 + \frac12} = \frac23$. Các tổng riêng là $1$, $0.5$, $0.75$, $0.625$, $0.6875$, ..., và mỗi khoảng cách tới $\frac23$ bằng một nửa khoảng cách trước đó, với dấu ngược lại.
:::

## Bao nhiêu số hạng là đủ?

Chứng minh của @thm:gsq-size cho một $N$ mà không cần máy tính. Viết $\frac{1}{|r|} = 1 + h$. Bất đẳng thức Bernoulli (@prop:dbl-bernoulli) cho $(1 + h)^n \ge 1 + nh$, nên $|r|^n \le \frac{1}{1 + nh}$.

::: example ex:igs-how-many (Công bội 0,9)
Với $1 + 0.9 + 0.81 + \dots$, tổng là $\frac{1}{0.1} = 10$, và khoảng cách sau $n$ số hạng là $\frac{0.9^n}{0.1} = 10 \cdot 0.9^n$. Khi nào khoảng cách nhỏ hơn $0.01$? Ở đây $\frac{1}{0.9} = 1 + \frac19$, nên $h = \frac19$ và
$$ 10 \cdot 0.9^n \le \frac{10}{1 + \frac{n}{9}} = \frac{90}{9 + n}. $$
Số này nhỏ hơn $0.01$ khi $9 + n > 9000$, nên $n = 8992$ số hạng là đủ. Một máy tính cho thấy $0.9^{65} \approx 0.00106$ và $0.9^{66} \approx 0.00096$, nên 66 số hạng đã là đủ. Cận này thô, nhưng nó chứng minh rằng có một $N$.
:::

## Khi không có tổng

::: proposition prop:igs-no-sum (Không có tổng khi công bội lớn)
Cho $a \ne 0$ và $|r| \ge 1$. Khi đó chuỗi $a + ar + ar^2 + \dots$ là [[divergent-infinite-series|phân kỳ]].
:::

::: proof
Mỗi số hạng có $|ar^{n-1}| = |a| \cdot |r|^{n-1} \ge |a|$. Vậy với $\varepsilon = |a| > 0$, kể từ bất kỳ vị trí nào trở đi cũng không có số hạng nào nhỏ hơn $\varepsilon$, và các số hạng không ổn định gần 0. Theo @thm:inf-term-test, chuỗi không có tổng.
:::

Với $r = 1$, các tổng riêng $na$ lớn lên không có giới hạn. Với $r = -1$, chúng là $a, 0, a, 0, \dots$, như trong @prop:inf-jump và @fig:igs-partial (c), và chúng nhảy qua lại mãi mãi.

::: pitfall pit:igs-minus-one ($1 + 2 + 4 + 8 + \dots$ có bằng $-1$ không?)
Tom thay $a = 1$ và $r = 2$ vào công thức và được $\frac{1}{1 - 2} = -1$. Một tổng các số dương không thể là số âm. Các tổng riêng là $2^n - 1$, và chúng lớn lên không có giới hạn. Theo @prop:igs-no-sum, chuỗi không có tổng, và công thức của @thm:igs-sum không đúng với $r = 2$.
:::

Một mẹo nhanh cho ta công thức. Nếu $S = a + ar + ar^2 + \dots$, thì $S = a + r(a + ar + \dots) = a + rS$, nên $S = \frac{a}{1 - r}$. Với $r = 2$, cùng mẹo đó cho $S = 1 + 2S$ và $S = -1$. Chỗ sai nằm ở bước đầu tiên: mẹo này coi $S$ là một số, nhưng với $r = 2$ không có số nào như vậy. Vậy trước hết hãy chứng minh rằng tổng tồn tại, bằng @thm:igs-sum. Khi đó mẹo này là một cách tốt để nhớ công thức.

::: check chk:igs-formula
1. Tìm $6 + 2 + \frac23 + \dots$.
2. Tìm $5 - \frac54 + \frac{5}{16} - \dots$.
3. Chuỗi $1 - 1.1 + 1.21 - \dots$ có tổng không?
4. Với $1 + \frac13 + \frac19 + \dots$, tìm khoảng cách $S - S_n$ và $n$ đầu tiên để khoảng cách này nhỏ hơn $0.001$.
:::
