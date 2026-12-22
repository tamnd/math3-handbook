---
title: Cận điểm yên ngựa
source: content/D2-combinatorics/11-coefficient-asymptotics/04-acf-saddle-bound.md
source_hash: "43088ec2"
translator: agent
reviewed_by: ""
---

Chuỗi $e^z$ không có điểm kỳ dị nào, và các phương pháp của @sec:acf-poles không nói gì về $1/n!$. Dù vậy, một bất đẳng thức đơn giản vẫn cho các chặn tốt, với mọi chuỗi có các hệ số không âm và với mọi $n$.

::: theorem thm:acf-saddle-bound (Cận điểm yên ngựa)
Cho $a_n \ge 0$ với mọi $n$, và cho $A(r) = \sum a_k r^k$ hội tụ với $0 < r < R$. Khi đó với mỗi $n$ và mỗi $r$ thỏa mãn $0 < r < R$,
$$ a_n \le \frac{A(r)}{r^n} . $$ {#eq:acf-saddle-bound}
:::

::: proof
Mọi số hạng của $A(r)$ đều không âm, nên mỗi số hạng không vượt quá tổng: $a_n r^n \le A(r)$.
:::

::: lean thm:acf-saddle-bound
:::

Chặn đúng với mọi $r$, và chặn tốt nhất làm cực tiểu $A(r)/r^n$, hay logarit của nó $\log A(r) - n \log r$. Tại điểm cực tiểu đạo hàm bằng 0, và điều này cho phương trình
$$ a(r) = n , \qquad\text{trong đó}\quad a(r) = \frac{r A'(r)}{A(r)} . $$ {#eq:acf-saddle-equation}

::: definition def:acf-saddle-point (Điểm yên ngựa)
Cho $a_n \ge 0$, và cho $A$ có ít nhất hai hệ số khác không. [Điểm yên ngựa]{.idx} của $A(r)/r^n$ là nghiệm $r = r_n$ của @eq:acf-saddle-equation trong $(0, R)$, khi nghiệm này tồn tại. Chặn $a_n \le A(r_n)/r_n^n$ là **cận điểm yên ngựa**.
:::

::: lean def:acf-saddle-point
:::

Cái tên đến từ mặt phẳng phức, nơi $r_n$ là một điểm yên ngựa của $\lvert A(z) / z^n \rvert$: @sec:acf-saddle-point cho thấy mặt này. Nghiệm là duy nhất khi nó tồn tại. Viết $p_k = a_k r^k / A(r)$: các số này không âm và có tổng bằng 1, và $a(r) = \sum k \, p_k$ là trung bình của $k$ theo các trọng số này. Đạo hàm của nó thỏa mãn
$$ b(r) = r \, a'(r) = \sum_k k^2 p_k - \Bigl( \sum_k k \, p_k \Bigr)^2 , $$ {#eq:acf-saddle-variance}
tức là phương sai của $k$, một số dương khi có hai trong các $a_k$ khác không. Vậy $a(r)$ tăng, và phương trình $a(r) = n$ có nhiều nhất một nghiệm. Hàm $b(r)$ sẽ xuất hiện lại trong @sec:acf-saddle-point.

::: example ex:acf-factorial-bound (Giai thừa)
Với $A(r) = e^r$, chặn nói rằng $1/n! \le e^r / r^n$ với mọi $r > 0$. Ở đây $a(r) = r$, điểm yên ngựa là $r = n$, và chặn tốt nhất là $n! \ge (n/e)^n$. @fig:acf-saddle-bound cho thấy $e^r / r^5$ với giá trị cực tiểu $e^5/5^5 \approx 0.0475$ tại $r = 5$, so với $1/5! \approx 0.0083$. Chặn lớn hơn giá trị thật $5.70$ lần, và tổng quát lớn hơn khoảng $\sqrt{2\pi n}$ lần, theo công thức Stirling. Nếu không lấy cực tiểu, chặn tệ hơn nhiều: $r = 1$ cho $1/n! \le e$.
:::

::: figure fig:acf-saddle-bound {fig=d2-acf-saddle-bound width=0.9}
Chặn $e^r / r^5$ cho $1/5! = 1/120$ như một hàm của $r$, trên thang logarit. Mỗi $r > 0$ cho một chặn trên, và chặn tốt nhất nằm tại điểm yên ngựa $r = 5$, được tô màu. Đường nét đứt là giá trị thật $1/120$.
:::

Cận điểm yên ngựa không cần điểm kỳ dị, nên nó áp dụng được cho các hàm sinh mũ của những số đếm tăng nhanh.

::: proposition prop:acf-bell-bound (Một chặn cho các số Bell) {lean="none: needs the Bell series `exp(e^x - 1)`, not in Mathlib"}
Cho $r_n$ là nghiệm dương của $r e^r = n$. Khi đó
$$ B_n \le n! \, \frac{e^{e^{r_n} - 1}}{r_n^n} = n! \, \frac{e^{n/r_n - 1}}{r_n^n} . $$
Đặc biệt $B_n / n!$ có tốc độ tăng bằng 0.
:::

::: proof
Theo @eq:lbl-bell-egf, $\sum B_n r^n / n! = e^{e^r - 1}$, với các hệ số không âm. Ở đây $a(r) = r e^r$, nên điểm yên ngựa là nghiệm của $r e^r = n$, và khi đó $e^r = n/r$. @thm:acf-saddle-bound cho chặn. Vì chặn $B_n/n! \le e^{e^r - 1} r^{-n}$ đúng với mỗi $r > 0$ cố định, tốc độ tăng của $B_n / n!$ nhiều nhất là $1/r$ với mọi $r$, nên nó bằng 0.
:::

Với $n = 10$, $r_{10} \approx 1.7455$, và chặn gấp khoảng $13.5$ lần $B_{10} = 115975$. Với $n = 100$ nó gấp khoảng $52.7$ lần $B_{100}$. Tỉ số gần với $\sqrt{2\pi n (1 + r_n)}$, tăng như $\sqrt{n \log n}$, và @sec:acf-saddle-point loại bỏ nó.

## Các số phân hoạch

Hàm sinh của các phân hoạch, $P(x) = \prod_{m \ge 1} 1/(1 - x^m)$ trong @eq:ptid-euler-product, hội tụ với $0 \le r < 1$ và có các hệ số không âm. Logarit của nó là một tổng các số hạng đơn giản:
$$ \log P(r) = \sum_{m \ge 1} \log \frac{1}{1 - r^m} = \sum_{m \ge 1} \sum_{k \ge 1} \frac{r^{mk}}{k} = \sum_{k \ge 1} \frac{1}{k} \, \frac{r^k}{1 - r^k} . $$ {#eq:acf-log-partitions}
Tổng kép có các số hạng không âm, nên thứ tự lấy tổng không quan trọng.

::: proposition prop:acf-partition-bound (Một chặn trên cho các phân hoạch) {lean="none: needs the bound of `log` of the Euler product by `ζ(2)`, long"}
Với mọi $n \ge 1$,
$$ p(n) \le e^{\pi \sqrt{2n/3}} . $$
:::

::: proof
Với $0 < r < 1$ và $k \ge 1$, $1 - r^k = (1 - r)(1 + r + \dots + r^{k-1}) \ge (1 - r) \, k \, r^{k-1}$, vì mỗi số hạng trong $k$ số hạng đều ít nhất là $r^{k-1}$. Vậy $r^k / (1 - r^k) \le r / \bigl(k (1 - r)\bigr)$, và @eq:acf-log-partitions cho
$$ \log P(r) \le \frac{r}{1 - r} \sum_{k \ge 1} \frac{1}{k^2} = \frac{\pi^2}{6} \, \frac{r}{1 - r} , $$
theo tổng Euler $\sum 1/k^2 = \pi^2/6$. Đặt $r = e^{-t}$ với $t > 0$. Khi đó $r/(1 - r) = 1/(e^t - 1) \le 1/t$, nên $\log P(e^{-t}) \le \pi^2 / (6t)$. Theo @thm:acf-saddle-bound,
$$ \log p(n) \le \log P(e^{-t}) + n t \le \frac{\pi^2}{6t} + n t . $$
Vế phải nhỏ nhất tại $t = \pi / \sqrt{6n}$, nơi cả hai số hạng bằng $\pi \sqrt{n/6}$, và tổng của chúng là $2\pi\sqrt{n/6} = \pi \sqrt{2n/3}$.
:::

Chứng minh không dùng điểm yên ngựa chính xác của $P(r)/r^n$, mà dùng điểm yên ngựa của chặn đơn giản hơn $e^{\pi^2/(6t) + nt}$. Với $n = 100$ chặn là $e^{25.65} \approx 1.4 \cdot 10^{11}$, so với $p(100) = 190{,}569{,}292$. Số mũ là đúng: @sec:acf-partitions chỉ ra rằng $\log p(n) \sim \pi \sqrt{2n/3}$, nên chặn chỉ mất một thừa số tăng chậm hơn mọi $e^{\varepsilon \sqrt n}$.

::: check chk:acf-saddle-bound
1. Tìm cận điểm yên ngựa cho hệ số của $x^n$ trong $(1 + x)^{2n}$, và so sánh nó với $\binom{2n}{n}$ khi $n = 5$.
2. Với $A(r) = 1/(1 - r)$, $a(r)$ và điểm yên ngựa là gì? Chặn cho kết quả gì?
3. Tìm $r_n$ cho các số Bell với $n = 3$ tới hai chữ số, và chặn cho $B_3 = 5$.
:::
