---
title: Chuỗi nhị thức
source: content/N1-calculus/15-power-series/05-ps-binomial.md
source_hash: "f4d5ac81"
translator: agent
reviewed_by: ""
---

Với số tự nhiên $m$, định lý nhị thức cho $(1 + x)^m = \sum_{n=0}^m \binom{m}{n} x^n$ với
$$ \binom{m}{n} = \frac{m(m - 1) \cdots (m - n + 1)}{n!} . $$
Tử số có nghĩa với mọi số thực $m$. Với $m = -1$ thương bằng $(-1)^n$, và $\sum (-1)^n x^n = (1 + x)^{-1}$ với $|x| < 1$. Vậy công thức đúng với số mũ $-1$ dưới dạng một chuỗi vô hạn. Mục này chứng minh điều đó cho mọi số mũ hữu tỉ.

::: definition def:ps-binomial-series (Chuỗi nhị thức)
Với số thực $\alpha$ và số nguyên $n \ge 0$, hệ số nhị thức là
$$ \binom{\alpha}{n} = \frac{\alpha(\alpha - 1) \cdots (\alpha - n + 1)}{n!} , \qquad \binom{\alpha}{0} = 1 . $$
**Chuỗi nhị thức** với số mũ $\alpha$ là chuỗi lũy thừa $\sum_{n=0}^\infty \binom{\alpha}{n} x^n$.
:::

::: lean def:ps-binomial-series
:::

Với $\alpha = \frac12$, các hệ số là $1, \frac12, -\frac18, \frac{1}{16}, -\frac{5}{128}, \frac{7}{256}, \dots$, và với $\alpha = -\frac12$ chúng là $\binom{-1/2}{n} = (-1)^n \binom{2n}{n}/4^n$, tức là $1, -\frac12, \frac38, -\frac{5}{16}, \dots$. Với số tự nhiên $\alpha = m$, thừa số $m - m$ làm mọi hệ số với $n > m$ bằng 0, và chuỗi là đa thức của định lý nhị thức.

::: lemma lem:ps-binomial-radius (Bán kính của chuỗi nhị thức)
Nếu $\alpha$ không phải là số tự nhiên thì chuỗi nhị thức có bán kính hội tụ 1.
:::

::: proof
Không thừa số $\alpha - k$ nào bằng 0, nên mọi hệ số đều $\ne 0$, và
$$ \frac{\bigl|\binom{\alpha}{n+1}\bigr|}{\bigl|\binom{\alpha}{n}\bigr|} = \frac{|\alpha - n|}{n + 1} \to 1 . $$
@prop:ps-ratio-radius cho $R = 1$.
:::

::: lean lem:ps-binomial-radius
:::

Với $\alpha = p/q$ hữu tỉ, trong đó $p$ và $q \ge 1$ là các số nguyên, và với $x > -1$, ta viết $(1 + x)^{p/q}$ cho căn bậc $q$ dương của $(1 + x)^p$, như trong @sec:int-inverse.

::: theorem thm:binomial-series (Chuỗi nhị thức)
Cho $\alpha = p/q$ hữu tỉ, với $p$ và $q \ge 1$ là các số nguyên. Khi đó
$$ (1 + x)^{\alpha} = \sum_{n=0}^\infty \binom{\alpha}{n} x^n \qquad\text{với } |x| < 1 . $$ {#eq:ps-binomial}
:::

::: proof
Nếu $\alpha$ là số tự nhiên thì đây là định lý nhị thức. Trong trường hợp còn lại, gọi $B(x)$ là tổng của chuỗi trên $(-1, 1)$; tổng này tồn tại theo @lem:ps-binomial-radius.

Bước 1: $(1 + x) B'(x) = \alpha B(x)$. Theo @thm:power-series-differentiable, $B'(x) = \sum_{n \ge 0} (n + 1) \binom{\alpha}{n+1} x^n$, và $x B'(x) = \sum_{n \ge 0} n \binom{\alpha}{n} x^n$. Cộng hai chuỗi. Hệ số của $x^n$ là
$$ (n + 1) \binom{\alpha}{n+1} + n \binom{\alpha}{n} = (\alpha - n) \binom{\alpha}{n} + n \binom{\alpha}{n} = \alpha \binom{\alpha}{n} , $$
vì $(n + 1)\binom{\alpha}{n+1} = (\alpha - n)\binom{\alpha}{n}$ theo định nghĩa.

Bước 2: $B(x)^q = (1 + x)^p$. Đặt $u(x) = B(x)^q (1 + x)^{-p}$ trên $(-1, 1)$. Lũy thừa $(1 + x)^{-p}$ với số mũ nguyên có đạo hàm $-p(1 + x)^{-p-1}$, theo @thm:derivative-rules và quy tắc thương khi $-p < 0$. Theo quy tắc tích, quy tắc dây chuyền (@thm:chain-rule) và Bước 1,
$$ u'(x) = B(x)^{q-1} (1 + x)^{-p-1} \bigl( q (1 + x) B'(x) - p B(x) \bigr) = B(x)^{q-1} (1 + x)^{-p-1} (q\alpha - p) B(x) = 0 , $$
vì $q\alpha = p$. Theo @prop:zero-derivative-constant, $u$ là hằng số trên $(-1, 1)$, và $u(0) = B(0)^q = 1$. Vậy $B(x)^q = (1 + x)^p$.

Bước 3: $B(x) > 0$. Vì $(1 + x)^p > 0$, Bước 2 cho $B(x) \ne 0$ trên $(-1, 1)$. Hàm $B$ liên tục theo @thm:ps-uniform, và $B(0) = 1 > 0$. Nếu $B(x) < 0$ tại một $x$ nào đó thì @thm:intermediate-value sẽ cho một không điểm của $B$ nằm giữa 0 và $x$. Vậy $B(x) > 0$, và $B(x)$ là căn bậc $q$ dương của $(1 + x)^p$.
:::

::: lean thm:binomial-series
:::

Định lý đúng với mọi số thực $\alpha$, với $(1 + x)^\alpha$ là lũy thừa thực của Chương 16, và cùng chứng minh đó dùng được ở đó với $u(x) = B(x)(1 + x)^{-\alpha}$. @fig:ps-binomial vẽ các tổng riêng với $\alpha = \frac12$.

::: figure fig:ps-binomial {fig=n1-binomial-series width=1}
Chuỗi nhị thức cho $\sqrt{1 + x}$. Các tổng riêng bậc 1, 2, 5 và 10 tiến lại gần $\sqrt{1 + x}$ trên $(-1, 1)$, chậm ở gần $x = -1$, nơi đồ thị có tiếp tuyến thẳng đứng. Với $x > 1$ chúng lệch ra xa hàm số, mặc dù hàm số trơn ở đó.
:::

::: example ex:ps-sqrt2 (Căn bậc hai của 2)
Tại $x = 1$, chuỗi cho $\sqrt 2$ hội tụ chậm. Một điểm xuất phát tốt hơn là $2 = \frac{49}{25} \cdot \frac{50}{49}$, cho
$$ \sqrt 2 = \frac75 \sqrt{1 + \tfrac{1}{49}} = \frac75 \Bigl(1 + \frac{1}{2 \cdot 49} - \frac{1}{8 \cdot 49^2} + \frac{1}{16 \cdot 49^3} - \cdots\Bigr) . $$
Kể từ $n = 1$, các số hạng đan dấu và giảm về giá trị tuyệt đối, vì tỉ số của hai số hạng liên tiếp là $\frac{|1/2 - n|}{n + 1} \cdot \frac{1}{49} < 1$. Vậy theo @thm:alternating-series-test, sai số sau số hạng bậc $n$ không vượt quá giá trị tuyệt đối của số hạng tiếp theo nhân với $\frac75$.

| $n$ | $\frac75 S_n$ | sai số | cận |
| --- | --- | --- | --- |
| 1 | $1.414285714\dots$ | $7.2 \times 10^{-5}$ | $7.3 \times 10^{-5}$ |
| 2 | $1.414212827\dots$ | $7.3 \times 10^{-7}$ | $7.4 \times 10^{-7}$ |
| 3 | $1.414213571\dots$ | $9.4 \times 10^{-9}$ | $9.5 \times 10^{-9}$ |
| 4 | $1.414213562\dots$ | $1.3 \times 10^{-10}$ | $1.4 \times 10^{-10}$ |

Mỗi số hạng thêm được khoảng hai chữ số, vì mỗi số hạng có thêm một thừa số $\frac{1}{49}$.
:::

Bên ngoài $[-1, 1]$ chuỗi phân kỳ theo @lem:ps-binomial-radius, trừ khi $\alpha$ là số tự nhiên, mặc dù $(1 + x)^\alpha$ trơn với mọi $x > -1$. Để tìm căn của một số lớn, trước hết hãy đưa số đó về gần 1, như trong @ex:ps-sqrt2.

::: pitfall pit:ps-binomial-coefficient
Nếu $\alpha$ không phải là số tự nhiên thì $\binom{\alpha}{n}$ không phải là số tập con, và nó có thể âm. Hãy tính nó bằng quy tắc $\binom{\alpha}{n+1} = \binom{\alpha}{n} \frac{\alpha - n}{n + 1}$, không dùng giai thừa.
:::

::: check chk:ps-binomial
1. Viết bốn số hạng đầu của chuỗi nhị thức cho $(1 + x)^{1/3}$.
2. Dùng chuỗi cho $(1 + x)^{-1/2}$ để viết ba số hạng đầu của một chuỗi lũy thừa cho $1/\sqrt{1 - x^2}$.
3. Vì sao chuỗi cho $\sqrt{1 + x}$ không cho $\sqrt{10}$ tại $x = 9$? Có thể viết lại $\sqrt{10}$ như thế nào để chuỗi cho được?
:::
