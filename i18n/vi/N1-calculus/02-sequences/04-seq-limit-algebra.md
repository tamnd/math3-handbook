---
title: Các quy tắc tính giới hạn
source: content/N1-calculus/02-sequences/04-seq-limit-algebra.md
source_hash: "e940d572"
translator: agent
reviewed_by: ""
---

Chứng minh mọi giới hạn từ định nghĩa thì chậm. Các quy tắc của mục này dựng giới hạn mới từ các giới hạn đã biết, nên $\varepsilon$ và $N$ chỉ xuất hiện một lần, trong chứng minh của các quy tắc.

::: theorem thm:limit-algebra (Các quy tắc tính giới hạn)
Cho $a_n \to a$ và $b_n \to b$, và cho $c \in \mathbb{R}$. Khi đó

1. $a_n + b_n \to a + b$;
2. $c\, a_n \to c\, a$;
3. $a_n b_n \to a b$;
4. nếu $b \neq 0$ và $b_n \neq 0$ với mọi $n$, thì $a_n / b_n \to a / b$.
:::

::: proof
1. Cho $\varepsilon > 0$. Chọn $N_1$ sao cho $\lvert a_n - a \rvert < \varepsilon/2$ với $n \ge N_1$, và $N_2$ sao cho $\lvert b_n - b \rvert < \varepsilon/2$ với $n \ge N_2$. Với $n \ge \max(N_1, N_2)$,
$$ \lvert (a_n + b_n) - (a + b) \rvert \le \lvert a_n - a \rvert + \lvert b_n - b \rvert < \varepsilon . $$

2. Nếu $c = 0$ thì dãy là dãy hằng 0. Nếu không, chọn $N$ sao cho $\lvert a_n - a \rvert < \varepsilon / \lvert c \rvert$ với $n \ge N$; khi đó $\lvert c a_n - c a \rvert = \lvert c \rvert \lvert a_n - a \rvert < \varepsilon$.

3. Viết
$$ a_n b_n - a b = a_n (b_n - b) + b (a_n - a) . $$ {#eq:seq-product-split}
Theo @prop:convergent-bounded, có $M > 0$ sao cho $\lvert a_n \rvert \le M$ với mọi $n$. Cho $\varepsilon > 0$. Chọn $N_1$ sao cho $\lvert b_n - b \rvert < \varepsilon / (2M)$ với $n \ge N_1$, và $N_2$ sao cho $\lvert a_n - a \rvert < \varepsilon / (2 \lvert b \rvert + 1)$ với $n \ge N_2$. Với $n \ge \max(N_1, N_2)$,
$$ \lvert a_n b_n - a b \rvert \le M \lvert b_n - b \rvert + \lvert b \rvert \lvert a_n - a \rvert < \frac{\varepsilon}{2} + \frac{\varepsilon}{2} = \varepsilon . $$

4. Theo phần 3, chỉ cần chứng minh $1/b_n \to 1/b$. Lấy $\varepsilon = \lvert b \rvert / 2$ trong định nghĩa: có $N_1$ để $\lvert b_n - b \rvert < \lvert b \rvert / 2$ với $n \ge N_1$, và khi đó $\lvert b_n \rvert \ge \lvert b \rvert - \lvert b - b_n \rvert > \lvert b \rvert / 2$. Với các $n$ này,
$$ \left\lvert \frac{1}{b_n} - \frac{1}{b} \right\rvert = \frac{\lvert b - b_n \rvert}{\lvert b_n \rvert \lvert b \rvert} < \frac{2}{\lvert b \rvert^2} \lvert b_n - b \rvert . $$
Cho $\varepsilon > 0$, chọn $N_2$ sao cho $\lvert b_n - b \rvert < \varepsilon \lvert b \rvert^2 / 2$ với $n \ge N_2$. Với $n \ge \max(N_1, N_2)$, vế trái nhỏ hơn $\varepsilon$.
:::

::: lean thm:limit-algebra
:::

Chứng minh phần 3 tách sai số của tích thành hai phần, mỗi phần là một thừa số bị chặn nhân với một thừa số nhỏ. @fig:seq-limit-product vẽ @eq:seq-product-split dưới dạng diện tích.

::: figure fig:seq-limit-product {fig=n1-limit-product width=0.62}
Phép tách @eq:seq-product-split dưới dạng diện tích, với $a = 2$, $b = 1.5$, $a_n = 2.3$, $b_n = 1.7$. Hiệu $a_n b_n - a b = 0.91$ bằng dải $a_n (b_n - b) = 0.46$ dọc cạnh trên cộng với dải $b (a_n - a) = 0.45$ bên phải. Khi $a_n$ gần $a$ và $b_n$ gần $b$, cả hai dải đều mỏng.
:::

Bằng quy nạp theo $k$, phần 3 cho $a_n^k \to a^k$ với mỗi $k \ge 1$. Kết hợp với phần 1 và phần 2, ta có $p(a_n) \to p(a)$ với mọi đa thức $p$, và kết hợp thêm phần 4, điều đó cũng đúng với thương của hai đa thức có mẫu khác 0 tại $a$.

::: example ex:seq-rational-limit (Thương của hai đa thức theo $n$)
Cho $a_n = (3n^2 + n)/(n^2 + 5)$. Cả tử lẫn mẫu đều không hội tụ, nên không áp dụng ngay phần 4 được. Chia cả tử và mẫu cho $n^2$:
$$ a_n = \frac{3 + 1/n}{1 + 5/n^2} . $$
Bây giờ $1/n \to 0$, nên $1/n^2 = (1/n)(1/n) \to 0$ theo phần 3. Tử dần tới 3 và mẫu dần tới $1 \neq 0$. Theo phần 4, $a_n \to 3$. Các số hạng cho thấy điều đó: $a_{10} = 310/105 \approx 2.952$ và $a_{100} = 30100/10005 \approx 3.0085$.
:::

Cách làm này dùng được cho mọi thương của hai đa thức theo $n$: chia cho lũy thừa cao nhất của $n$ ở mẫu. Giới hạn bằng thương của các hệ số cao nhất khi hai bậc bằng nhau, và bằng 0 khi tử có bậc nhỏ hơn.

::: pitfall pit:seq-algebra-needs-limits
Các quy tắc cần các giới hạn tồn tại. Hai dãy $a_n = (-1)^n$ và $b_n = -(-1)^n$ đều phân kỳ, nhưng $a_n + b_n = 0$ hội tụ; vì vậy bạn không thể suy ngược sự hội tụ của $a_n$ từ sự hội tụ của một tổng. Các quy tắc không nói gì khi một dãy không bị chặn: $n \cdot (1/n) = 1$, $n \cdot (1/n^2) \to 0$ còn $n^2 \cdot (1/n) = n$ phân kỳ, nên một “tích của $\infty$ và 0” không có giá trị xác định. Phần 4 cần $b \neq 0$: với $a_n = 1/n$ và $b_n = 1/n^2$, cả hai giới hạn đều bằng 0, và $a_n/b_n = n$ phân kỳ.
:::

::: check chk:seq-limit-algebra
1. Tìm $\lim (2n^3 - n)/(5n^3 + 4n^2 + 1)$ và $\lim (n + 7)/(n^2 - 3)$.
2. Cho $a_n \to 2$ với $a_n > 0$ với mọi $n$. Tìm giới hạn của $(a_n^2 + 1)/(a_n + 1)$, và nêu các phần của @thm:limit-algebra mà bạn dùng.
3. Tìm hai dãy $a_n$ và $b_n$ phân kỳ nhưng $a_n b_n \to 1$.
:::
