---
title: "Đơn thức"
source: content/S15-polynomials-and-quadratic-equations/03-polynomial-arithmetic/01-poly-monomials.md
source_hash: "4058cb20"
translator: agent
reviewed_by: ""
---

Một luống vườn hình vuông có cạnh $3x$ mét. Diện tích của nó là $3x \cdot 3x = 9x^2$ mét vuông. Một chiếc hộp có các cạnh $x$, $2x$ và $5x$ cm có thể tích $x \cdot 2x \cdot 5x = 10x^3$ cm³. Các biểu thức như $9x^2$ và $10x^3$ là một số nhân với một lũy thừa của một chữ. Chúng là những viên gạch mà từ đó ta xây nên đa thức.

## Đơn thức và bậc của nó

::: definition def:poly-monomial (Đơn thức)
Một **đơn thức** theo chữ $x$ là một biểu thức $ax^n$, trong đó $a$ là một số và $n$ là một số tự nhiên $0, 1, 2, \ldots$. Số $a$ là *hệ số* của đơn thức.
:::

Vậy $9x^2$, $-4x^3$, $\frac{1}{2}x$ và $x^5$ là các đơn thức. Hệ số của chúng là $9$, $-4$, $\frac{1}{2}$ và $1$. Số 7 cũng là một đơn thức, vì $7 = 7x^0$ theo số mũ không của Chương 1. Ngoài ra $-x^2 = (-1)x^2$ là một đơn thức có hệ số $-1$. Một hệ số có thể là một phân số hay một căn thức, như trong $\sqrt{2}\,x^3$.

::: example ex:poly-not-monomial
Các biểu thức sau không phải là đơn thức.

(a) $\dfrac{3}{x} = 3x^{-1}$. Số mũ $-1$ không phải là một số tự nhiên.

(b) $\sqrt{x}$. Nó không phải là $x^n$ với một số tự nhiên $n$, vì $\left(\sqrt{x}\right)^2 = x$ sẽ cho $x^{2n} = x$ với mọi $x > 0$, và do đó $2n = 1$.

(c) $x^2 + x$. Đây là một tổng của hai đơn thức, không phải một đơn thức.
:::

Số mũ của một đơn thức cho ta biết nó có bao nhiêu thừa số $x$. Số này được đặt một cái tên.

::: definition def:poly-degree-monomial (Bậc của đơn thức)
Cho $a \ne 0$. **Bậc của đơn thức** $ax^n$ là số mũ $n$. Một đơn thức nhiều chữ, như $ax^my^k$, có bậc $m + k$, là tổng các số mũ của tất cả các chữ của nó. Đơn thức 0 không có bậc.
:::

Vậy $9x^2$ có bậc 2, $-4x^3$ có bậc 3, $5x$ có bậc 1, và số 7 có bậc 0. Với hai chữ, $3x^2y$ có bậc $2 + 1 = 3$, và $xy$ có bậc 2. Trong hình học, bậc cho ta biết loại đại lượng: các độ dài như $3x$ có bậc 1, các diện tích như $xy$ có bậc 2, và các thể tích như $xyz$ có bậc 3.

Vì sao 0 không có bậc? Ta có thể viết $0 = 0x^2 = 0x^7 = 0x^{100}$. Mọi dạng này đều đúng, nên không số mũ nào tốt hơn số mũ khác. Đây là lí do định nghĩa đòi hỏi $a \ne 0$.

::: example ex:poly-degree-monomial
(a) Đơn thức $-\frac{2}{3}x^4$ có hệ số $-\frac{2}{3}$ và bậc 4.

(b) Đơn thức $x^3y^2z$ có hệ số 1 và bậc $3 + 2 + 1 = 6$.

(c) Đơn thức $0.5$ có bậc 0. Đơn thức $0x^5$ là đơn thức 0, nên nó không có bậc.
:::

## Tích của hai đơn thức

Để nhân các đơn thức, ta nhân các hệ số, và ta cộng các số mũ. @fig:poly-mono-product cho thấy điều này dưới dạng một diện tích: một hình chữ nhật $2x$ nhân $3x$ chia thành 6 hình vuông $x$ nhân $x$, nên diện tích của nó là $6x^2$.

::: figure fig:poly-mono-product {fig=s15-poly-mono-product width=0.6}
Một hình chữ nhật có các cạnh $2x$ và $3x$. Nó chia thành $2 \cdot 3 = 6$ hình vuông có cạnh $x$, nên diện tích của nó là $(2x)(3x) = 6x^2$. Một hình vuông được tô màu.
:::

::: proposition prop:poly-mono-product (Tích của các đơn thức)
Với các số $a$ và $b$ và các số tự nhiên $m$ và $n$,
$$ \left(ax^m\right)\left(bx^n\right) = ab\,x^{m+n}. $$
Nếu $a \ne 0$ và $b \ne 0$, thì bậc của tích là $m + n$, tổng của các bậc.
:::

::: proof
Trong một tích các số, ta có thể đổi thứ tự các thừa số và đặt dấu ngoặc ở chỗ ta muốn. Vậy
$$ \left(ax^m\right)\left(bx^n\right) = (ab)\left(x^m x^n\right) = ab\,x^{m+n}, $$
theo quy tắc tích $x^m x^n = x^{m+n}$ của @prop:exp-product. Nếu $a \ne 0$ và $b \ne 0$ thì $ab \ne 0$, vì tích của hai số khác 0 thì khác 0. Vậy tích là một đơn thức có hệ số khác 0, và bậc của nó là $m + n$.
:::

::: example ex:poly-mono-product
(a) $\left(4x^3\right)\left(-5x^2\right) = -20x^5$.

(b) $\left(\frac{1}{2}x\right)\left(6x^4\right) = 3x^5$.

(c) $\left(3x^2y\right)\left(2xy^3\right) = 6x^3y^4$. Ta cộng riêng các số mũ của từng chữ: $2 + 1 = 3$ cho $x$ và $1 + 3 = 4$ cho $y$. Các bậc là $3$ và $4$, và tích có bậc $7 = 3 + 4$.

(d) $\left(-2x^3\right)^2 = (-2)^2\left(x^3\right)^2 = 4x^6$, theo các quy tắc lũy thừa của một tích và lũy thừa của một lũy thừa (@prop:exp-product-base và @prop:exp-power).
:::

::: pitfall pit:poly-mono-product
Một tích các đơn thức thì cộng các số mũ. Nó không nhân các số mũ, và các hệ số không đi vào số mũ.

| Sai | Đúng |
| --- | --- |
| $2x \cdot 3x = 6x$ | $2x \cdot 3x = 6x^2$ |
| $x^2 \cdot x^3 = x^6$ | $x^2 \cdot x^3 = x^5$ |
| $\left(3x^2\right)^2 = 3x^4$ | $\left(3x^2\right)^2 = 9x^4$ |
:::

## Các đơn thức đồng dạng

Hai đơn thức theo $x$ là *đồng dạng* khi chúng có cùng lũy thừa của $x$. Vậy $3x^2$ và $-7x^2$ là các đơn thức đồng dạng, nhưng $3x^2$ và $3x^3$ thì không. Ta cộng các đơn thức đồng dạng như cộng các hạng tử đồng dạng trong S11: theo tính chất phân phối,
$$ ax^n + bx^n = (a + b)x^n. $$
Chẳng hạn $3x^2 + 5x^2 = 8x^2$ và $4x^3 - 9x^3 = -5x^3$. Nếu tổng các hệ số bằng 0 thì tổng là đơn thức 0: $2x^4 - 2x^4 = 0$.

Tổng của hai đơn thức không đồng dạng không có dạng ngắn hơn. Chẳng hạn $x^2 + x^3$ không phải là $x^5$: với $x = 2$, tổng là $4 + 8 = 12$, còn $2^5 = 32$.

::: pitfall pit:poly-add-unlike
Đừng cộng các số mũ khi bạn cộng các đơn thức. Quy tắc “cộng các số mũ” là dành cho tích. Với tổng, chỉ các đơn thức đồng dạng mới gộp lại được, và số mũ giữ nguyên: $x^2 + x^2 = 2x^2$, không phải $x^4$.
:::

## Thương của hai đơn thức

Một thương của các đơn thức có thể là một đơn thức. Với $b \ne 0$ và $n \ge m$, quy tắc thương của @prop:exp-quotient cho
$$ \frac{ax^n}{bx^m} = \frac{a}{b}\,x^{n - m} \quad (x \ne 0). $$
Chẳng hạn $\frac{12x^5}{4x^2} = 3x^3$ và $\frac{-6x^4}{9x^4} = -\frac{2}{3}$.

Nếu $n < m$ thì thương không phải là một đơn thức. Chẳng hạn $\frac{2x^2}{x^5} = 2x^{-3} = \frac{2}{x^3}$, và số mũ $-3$ không phải là một số tự nhiên.

::: check chk:poly-monomials
1. Biểu thức nào trong các biểu thức sau là đơn thức: $-x^4$, $\frac{x}{5}$, $\frac{5}{x}$, $x^2 - 1$, $\sqrt{3}\,x^2$? Hãy cho biết bậc của mỗi đơn thức.
2. Tìm bậc của $7x^2y^5$ và của $-y$.
3. Tính $\left(-3x^2\right)\left(4x^5\right)$, $\left(2x^3\right)^3$ và $\frac{15x^6}{5x^2}$.
4. Rút gọn $6x^3 - 2x^3 + x^3$. Bạn có thể rút gọn $6x^3 + 2x^2$ không?
:::
