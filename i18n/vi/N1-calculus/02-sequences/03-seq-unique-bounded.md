---
title: Tính duy nhất và tính bị chặn
source: content/N1-calculus/02-sequences/03-seq-unique-bounded.md
source_hash: "7ade1809"
translator: agent
reviewed_by: ""
---

Ký hiệu $\lim a_n = L$ coi giới hạn là một số. Trước khi dùng nó, ta phải biết rằng một dãy không thể dần tới hai số khác nhau.

::: theorem thm:limit-unique (Giới hạn là duy nhất)
Nếu $a_n \to L$ và $a_n \to M$, thì $L = M$.
:::

::: proof
Giả sử $L \neq M$ và đặt $\varepsilon = \lvert L - M \rvert / 2 > 0$. Vì $a_n \to L$, có $N_1$ để $\lvert a_n - L \rvert < \varepsilon$ với $n \ge N_1$. Vì $a_n \to M$, có $N_2$ để $\lvert a_n - M \rvert < \varepsilon$ với $n \ge N_2$. Lấy $n = \max(N_1, N_2)$. Theo bất đẳng thức tam giác,
$$ \lvert L - M \rvert \le \lvert L - a_n \rvert + \lvert a_n - M \rvert < 2 \varepsilon = \lvert L - M \rvert , $$
điều này vô lý. Vậy $L = M$.
:::

::: lean thm:limit-unique
:::

@fig:seq-limit-unique minh họa ý tưởng này. Hai dải nửa bề rộng $\lvert L - M \rvert / 2$ không giao nhau, và một phần đuôi của dãy không thể nằm trong cả hai dải cùng lúc.

::: figure fig:seq-limit-unique {fig=n1-limit-unique width=1}
Hai giới hạn ứng viên $L = 1$ và $M = 2$ cùng các dải mở nửa bề rộng $\tfrac12$ quanh chúng; hai dải chỉ chạm nhau tại đường $1.5$, đường này không thuộc dải nào. Dãy $a_n = 1 + 1/n$ nằm trong dải quanh $L$ từ $n = 3$ trở đi, nên không phần đuôi nào của nó nằm trong dải quanh $M$.
:::

## Dãy bị chặn

::: definition def:bounded-sequence (Dãy bị chặn)
Dãy $(a_n)$ là một **dãy bị chặn** nếu có một số $M$ sao cho $\lvert a_n \rvert \le M$ với mọi $n$. Dãy bị chặn trên nếu có $B$ sao cho $a_n \le B$ với mọi $n$, và bị chặn dưới nếu có $b$ sao cho $a_n \ge b$ với mọi $n$.
:::

::: lean def:bounded-sequence
:::

Vậy $(a_n)$ bị chặn đúng khi tập giá trị của nó là một tập bị chặn theo nghĩa của @def:reals-bounded. Các dãy $1/n$ và $(-1)^n$ bị chặn, với $M = 1$. Dãy $n^2$ bị chặn dưới bởi 0 nhưng không bị chặn trên.

::: proposition prop:convergent-bounded (Dãy hội tụ thì bị chặn)
Mọi dãy hội tụ đều bị chặn.
:::

::: proof
Cho $a_n \to L$. Lấy $\varepsilon = 1$ trong định nghĩa: có $N$ để $\lvert a_n - L \rvert < 1$ với $n \ge N$. Với các $n$ đó,
$$ \lvert a_n \rvert = \lvert (a_n - L) + L \rvert \le \lvert a_n - L \rvert + \lvert L \rvert < 1 + \lvert L \rvert . $$
Chỉ còn lại hữu hạn số hạng $a_1, \dots, a_{N-1}$. Đặt
$$ M = \max \bigl( \lvert a_1 \rvert, \dots, \lvert a_{N-1} \rvert, \; 1 + \lvert L \rvert \bigr) . $$
Khi đó $\lvert a_n \rvert \le M$ với mọi $n$.
:::

::: lean prop:convergent-bounded
:::

::: example ex:seq-bound-numbers (Cận với số cụ thể)
Cho $a_n = 1 + 6(-1)^n/n$. Các số hạng của nó là $-5, 4, -1, 2.5, -0.2, 2, \dots$ và $a_n \to 1$, vì $\lvert a_n - 1 \rvert = 6/n$. Với $\varepsilon = 1$, ta cần $6/n < 1$, nên $N = 7$, và từ đó trở đi $\lvert a_n \rvert < 2$. Sáu số hạng đứng trước có giá trị tuyệt đối $5, 4, 1, 2.5, 0.2, 2$, nên chứng minh cho $M = 5$. @fig:seq-bounded-sequence vẽ dải và cận.
:::

::: figure fig:seq-bounded-sequence {fig=n1-bounded-sequence width=1}
Cận của @prop:convergent-bounded cho $a_n = 1 + 6(-1)^n/n$. Từ $N = 7$ trở đi, mọi số hạng nằm trong dải từ $L - 1 = 0$ đến $L + 1 = 2$. Sáu số hạng đứng trước được xét từng số một, và giá trị tuyệt đối lớn nhất trong số đó, là 5, cho cận $M = 5$.
:::

Mệnh đề đảo sai: $(-1)^n$ bị chặn nhưng phân kỳ (@ex:seq-alternating-diverges). Mệnh đề phản đảo thì có ích như một phép thử. Một dãy không bị chặn thì phân kỳ, nên $n^2$, $2^n$ và $(-1)^n n$ đều phân kỳ.

::: check chk:seq-unique-bounded
1. Chứng minh của @thm:limit-unique dùng điều kiện $\varepsilon > 0$ ở đâu?
2. Tìm một cận $M$ cho $a_n = (n + 10)/(2n - 1)$ theo cách làm của chứng minh, với $L = \tfrac12$.
3. Cho một dãy bị chặn, không hội tụ và có ba giá trị.
:::
