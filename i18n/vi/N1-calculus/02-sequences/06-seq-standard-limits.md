---
title: Các giới hạn cơ bản
source: content/N1-calculus/02-sequences/06-seq-standard-limits.md
source_hash: "f2962ae6"
translator: agent
reviewed_by: ""
---

Có vài giới hạn trở lại trong mọi chương sau. Mỗi chứng minh dưới đây chặn sai số bằng một dãy đơn giản dần tới 0. Công cụ là bất đẳng thức Bernoulli $(1 + h)^n \ge 1 + nh$ với $h \ge -1$, và định lý nhị thức, cả hai đều từ F1, Chương 7.

## Lũy thừa của $n$

Ta đã biết $1/n \to 0$ và $1/\sqrt{n} \to 0$ (@ex:seq-limit-proofs). Cùng lập luận đó cho $1/\sqrt[k]{n} \to 0$ với mỗi số nguyên $k \ge 1$: cho $\varepsilon$, lấy $N > 1/\varepsilon^k$. Vì $0 < 1/n^k \le 1/n$, ta cũng có $1/n^k \to 0$.

## Cấp số nhân

::: proposition prop:geometric-sequence-limit (Cấp số nhân)
Cho $r \in \mathbb{R}$.

1. Nếu $\lvert r \rvert < 1$, thì $r^n \to 0$.
2. Nếu $r = 1$, thì $r^n \to 1$.
3. Nếu $r = -1$ hoặc $\lvert r \rvert > 1$, thì $(r^n)$ phân kỳ.
:::

::: proof
1. Nếu $r = 0$ thì không có gì phải chứng minh. Nếu không, $1/\lvert r \rvert > 1$, nên $1/\lvert r \rvert = 1 + h$ với $h > 0$. Bất đẳng thức Bernoulli cho $(1 + h)^n \ge 1 + nh > nh$, do đó
$$ \lvert r^n - 0 \rvert = \frac{1}{(1 + h)^n} < \frac{1}{nh} . $$
Vế phải dần tới 0 theo @thm:limit-algebra, và định lý kẹp cho $\lvert r^n \rvert \to 0$, nên $r^n \to 0$.

2. Dãy là dãy hằng.

3. Với $r = -1$, đây là @ex:seq-alternating-diverges. Nếu $\lvert r \rvert > 1$, viết $\lvert r \rvert = 1 + h$ với $h > 0$. Khi đó $\lvert r^n \rvert \ge 1 + nh$, số này lớn hơn mọi $M$ cho trước khi $n > M/h$. Vậy $(r^n)$ không bị chặn, và nó phân kỳ theo @prop:convergent-bounded.
:::

::: lean prop:geometric-sequence-limit
:::

Cận $1/(nh)$ trong chứng minh còn rất xa giá trị thật. Với $r = 0.5$ ta có $h = 1$, và tại $n = 10$ cận bằng $0.1$ trong khi $0.5^{10} \approx 0.00098$. Một cận yếu là đủ, vì nó dần tới 0. @fig:seq-geometric-sequences cho thấy ba kiểu dáng điệu.

::: figure fig:seq-geometric-sequences {fig=n1-geometric-sequences width=1}
Các cấp số nhân $r^n$ với $n = 0$ đến 30. (a) Với $r = 0.5$, các số hạng giảm một nửa sau mỗi bước và dần tới 0. (b) Với $r = -0.8$, dấu đổi sau mỗi bước và các số hạng dần tới 0 từ cả hai phía, chậm hơn. (c) Với $r = 1.1$, các số hạng tăng lên không bị chặn; $1.1^{30} \approx 17.4$.
:::

## Căn

::: proposition prop:seq-root-of-constant (Căn của một hằng số)
Nếu $c > 0$, thì $\sqrt[n]{c} \to 1$.
:::

::: proof
Nếu $c = 1$ thì dãy là dãy hằng. Cho $c > 1$. Khi đó $\sqrt[n]{c} > 1$, nên $\sqrt[n]{c} = 1 + h_n$ với $h_n > 0$. Bất đẳng thức Bernoulli cho
$$ c = (1 + h_n)^n \ge 1 + n h_n , \qquad \text{nên} \qquad 0 < h_n \le \frac{c - 1}{n} . $$
Theo định lý kẹp, $h_n \to 0$, do đó $\sqrt[n]{c} = 1 + h_n \to 1$. Nếu $0 < c < 1$, thì $1/c > 1$ và $\sqrt[n]{c} = 1/\sqrt[n]{1/c} \to 1/1 = 1$ theo phần 4 của @thm:limit-algebra.
:::

::: lean prop:seq-root-of-constant
:::

Với $c = 1000$, cận nói rằng $\sqrt[n]{1000} \le 1 + 999/n$, một cận yếu; thực tế $\sqrt[10]{1000} \approx 1.995$ và $\sqrt[100]{1000} \approx 1.072$.

::: proposition prop:seq-nth-root-n (Căn bậc $n$ của $n$)
$\sqrt[n]{n} \to 1$.
:::

::: proof
Với $n \ge 2$ ta có $\sqrt[n]{n} > 1$, nên $\sqrt[n]{n} = 1 + h_n$ với $h_n > 0$. Bất đẳng thức Bernoulli chỉ cho $h_n \le (n - 1)/n$, và cận này không dần tới 0. Ta dùng thêm một số hạng của định lý nhị thức. Mọi số hạng của khai triển đều dương, nên
$$ n = (1 + h_n)^n \ge 1 + n h_n + \binom{n}{2} h_n^2 > \frac{n (n - 1)}{2} h_n^2 . $$
Chia cho $n(n - 1)/2$: $h_n^2 < 2/(n - 1)$, nên $0 < h_n < \sqrt{2/(n - 1)}$. Vế phải dần tới 0, giống như $1/\sqrt{n}$, nên $h_n \to 0$ theo định lý kẹp.
:::

::: lean prop:seq-nth-root-n
:::

Dãy trong @fig:seq-nth-root-n giảm chậm: $\sqrt[50]{50} \approx 1.081$ và $\sqrt[1000]{1000} \approx 1.0069$. @exr:seq-nth-root-amgm cho một chứng minh thứ hai, bằng bất đẳng thức giữa trung bình cộng và trung bình nhân.

::: figure fig:seq-nth-root-n {fig=n1-nth-root-n width=1}
Dãy $\sqrt[n]{n}$ với $n = 1$ đến 50. Dãy tăng từ 1 lên giá trị lớn nhất $\sqrt[3]{3} \approx 1.442$ tại $n = 3$, rồi giảm dần về 1. Đường cong nét đứt là cận $1 + \sqrt{2/(n - 1)}$ của chứng minh.
:::

## Lũy thừa so với hàm mũ

Một lũy thừa của $n$ tăng lên, $r^n$ với $r > 1$ cũng vậy, nhưng hàm mũ tăng nhanh hơn.

::: proposition prop:seq-power-over-exp (Lũy thừa so với hàm mũ)
Cho $k$ là một số tự nhiên và $r > 1$. Khi đó $n^k / r^n \to 0$.
:::

::: proof
Viết $r = 1 + h$ với $h > 0$. Với $n > k + 1$, định lý nhị thức cho, khi chỉ giữ lại một số hạng,
$$ r^n = (1 + h)^n \ge \binom{n}{k + 1} h^{k+1} = \frac{n (n - 1) \cdots (n - k)}{(k + 1)!} h^{k+1} . $$
Với $n \ge 2k$, mỗi thừa số trong $k + 1$ thừa số $n - j$ với $j \le k$ đều ít nhất bằng $n/2$, nên $r^n \ge (n/2)^{k+1} h^{k+1} / (k + 1)!$. Khi đó
$$ 0 < \frac{n^k}{r^n} \le \frac{2^{k+1} (k + 1)!}{h^{k+1}} \cdot \frac{1}{n} , $$
tức là một hằng số nhân với $1/n$. Định lý kẹp cho $n^k / r^n \to 0$.
:::

::: lean prop:seq-power-over-exp
:::

Các số hạng đầu có thể gây nhầm lẫn. Với $n^2 / 2^n$, các số hạng là $0.5, 1, 1.125, 1, 0.78, \dots$; tại $n = 10$ số hạng xấp xỉ $0.098$ và tại $n = 20$ xấp xỉ $0.00038$. Với $n^{10}/1.1^n$, các số hạng tăng trong một thời gian dài: số hạng lớn nhất ở gần $n = 105$, xấp xỉ $7.3 \times 10^{15}$, trước khi hàm mũ thắng.

::: check chk:seq-standard-limits
1. Tìm $\lim (2^n + 3^n)/(4^n)$ và $\lim (5^n + n)/(5^n - n)$.
2. Dùng bất đẳng thức Bernoulli để tìm một $N$ sao cho $0.9^n < 0.01$ với mọi $n \ge N$.
3. Với $n = 10$, số nào lớn hơn: $n^3$ hay $1.5^n$? Còn với $n = 30$?
:::
