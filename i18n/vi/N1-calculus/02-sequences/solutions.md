---
title: Lời giải
source: content/N1-calculus/02-sequences/solutions.md
source_hash: "76dc4202"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:seq-sequences
1. $-\tfrac12, \tfrac23, -\tfrac34, \tfrac45, -\tfrac56$.
2. $c_2 = 4 - 4 + 2 = 2$. Quy tắc đưa 2 về 2, nên dãy là dãy hằng: $c_3 = c_{10} = 2$.
3. Chẳng hạn $0, 1, 0, 1, \dots$ và $0, 1, 1, 1, \dots$.
:::

::: answer chk:seq-limit-definition
1. $\lvert a_n - 2 \rvert = 1/(n + 1)$, và $1/(n + 1) < 0.02$ nghĩa là $n + 1 > 50$. Vậy $N = 50$.
2. $\lvert (n - 1)/(2n) - \tfrac12 \rvert = 1/(2n)$. Cho $\varepsilon > 0$, lấy $N > 1/(2\varepsilon)$; khi đó $1/(2n) < \varepsilon$ với $n \ge N$.
3. Có một $\varepsilon > 0$ sao cho với mọi $N$ có một $n \ge N$ thỏa $\lvert a_n \rvert \ge \varepsilon$. Với $a_n = 1 + 1/n$, lấy $\varepsilon = 1$: mọi số hạng đều có $\lvert a_n \rvert > 1$.
:::

::: answer chk:seq-unique-bounded
1. Định nghĩa giới hạn chỉ nói về các $\varepsilon > 0$. Ta được phép chọn $\varepsilon = \lvert L - M \rvert / 2$ vì $L \ne M$ làm cho số này dương.
2. $\lvert a_n - \tfrac12 \rvert = 21/(2(2n - 1))$, số này nhỏ hơn 1 khi $n \ge 6$. Với $n \ge 6$, ta có $\lvert a_n \rvert < \tfrac32$. Năm số hạng đầu là $11, 4, 2.6, 2, 1.67$, nên $M = 11$ dùng được.
3. Chẳng hạn $0, 1, 2, 0, 1, 2, \dots$.
:::

::: answer chk:seq-limit-algebra
1. $\tfrac25$ và $0$.
2. $(4 + 1)/(2 + 1) = \tfrac53$. Phần 3 cho $a_n^2 \to 4$, phần 1 cho giới hạn của tử và của mẫu, và phần 4 cho giới hạn của thương, vì mẫu dần tới $3 \ne 0$.
3. $a_n = b_n = (-1)^n$. Cả hai đều phân kỳ, và $a_n b_n = 1$.
:::

::: answer chk:seq-limits-order
1. $0 \le a \le \tfrac12$, theo @prop:limit-preserves-le áp dụng hai lần.
2. $(n - 1)/(n + 1) \le a_n \le (n + 1)/(n + 1) = 1$, và cả hai cận đều dần tới 1. Vậy giới hạn bằng 1.
3. Chẳng hạn $a_n = 0$ và $b_n = 1/n$.
:::

::: answer chk:seq-standard-limits
1. $(2^n + 3^n)/4^n = (1/2)^n + (3/4)^n \to 0$. Chia cho $5^n$: $(1 + n/5^n)/(1 - n/5^n) \to 1$, theo @prop:seq-power-over-exp.
2. $0.9 = 1/(1 + h)$ với $h = 1/9$, nên $0.9^n < 1/(nh) = 9/n$. Số này nhỏ hơn $0.01$ khi $n > 900$, nên $N = 901$ dùng được. $N$ nhỏ nhất là 44.
3. Với $n = 10$: $n^3 = 1000$ và $1.5^{10} \approx 57.7$. Với $n = 30$: $n^3 = 27000$ và $1.5^{30} \approx 191751$. Lũy thừa $1.5^n$ vượt lên tại $n = 24$ và giữ vị trí đó từ đấy về sau.
:::

::: answer chk:seq-infinity
1. Với $n \ge 11$ ta có $n - 10 \ge 1$, nên $n^2 - 10n = n(n - 10) \ge n$. Cho $M$, lấy $N > \max(11, M)$.
2. $a_n = n + (-1)^n$ và $b_n = n$. Khi đó $a_n - b_n = (-1)^n$.
3. Các số hạng là $1, 0, -3, 0, 5, 0, -7, \dots$. Dãy không bị chặn, nhưng không dần tới vô cùng: nó có vô số số hạng bằng 0.
:::

## Bài tập

::: solution exr:seq-rational-limits
1. $(3 - 1/n)/(2 + 5/n^2) \to \tfrac32$.
2. $(1/n + 1/n^2)/(1 + 1/n^2) \to 0$.
3. $(2 - 1/\sqrt{n})/(1 + 3/n) \to 2$.
4. $(1/n - 2)^3/(1 + 1/n^2) \to (-2)^3 = -8$.
:::

::: solution exr:seq-epsilon-proofs
1. $\lvert a_n - 2 \rvert = 3/n$. Cho $\varepsilon$, lấy $N > 3/\varepsilon$. Với $\varepsilon = 0.01$, ta cần $n > 300$, nên $N$ nhỏ nhất là 301.
2. $\lvert a_n - 1 \rvert = 2/(n^2 + 1) < 2/n$. Cho $\varepsilon$, lấy $N > 2/\varepsilon$. Với $\varepsilon = 0.01$, ta cần $n^2 + 1 > 200$. Vì $14^2 + 1 = 197$ và $15^2 + 1 = 226$, $N$ nhỏ nhất là 15.
3. $0 < 1/(n + \sqrt{n}) < 1/n$, nên $N > 1/\varepsilon$ dùng được. Với $\varepsilon = 0.01$, ta cần $n + \sqrt{n} > 100$. Vì $90 + \sqrt{90} \approx 99.5$ và $91 + \sqrt{91} \approx 100.5$, $N$ nhỏ nhất là 91.
:::

::: solution exr:seq-negation
1. Có một $\varepsilon > 0$ sao cho với mọi $N$ có một $n \ge N$ thỏa $\lvert a_n - L \rvert \ge \varepsilon$.
2. Lấy $\varepsilon = 0.05$. Với $n \ge 20$ ta có $1/n \le 0.05$, nên $\lvert 1/n - 0.1 \rvert = 0.1 - 1/n \ge 0.05$. Cho một $N$ bất kỳ, chỉ số $n = \max(N, 20)$ không nhỏ hơn $N$ và thỏa $\lvert a_n - 0.1 \rvert \ge \varepsilon$.
3. Lấy $\varepsilon = 0.01$. Mọi số hạng đều có $\lvert 5 - 5.01 \rvert = 0.01 \ge \varepsilon$.
:::

::: solution exr:seq-standard-limits
1. $0.99^n n^5 = n^5/(100/99)^n \to 0$ theo @prop:seq-power-over-exp với $r = 100/99$.
2. $\sqrt[n]{5} \to 1$ theo @prop:seq-root-of-constant, và $\sqrt[n]{n^2} = (\sqrt[n]{n})^2 \to 1$ theo @prop:seq-nth-root-n và @thm:limit-algebra.
3. $n^3/3^n + (2/3)^n \to 0 + 0 = 0$.
4. $(1 + n/2^n)/(1 - n/2^n) \to 1$, vì $n/2^n \to 0$.
:::

::: solution exr:seq-cesaro
1. Cho $\varepsilon > 0$, và lấy $K$ sao cho $\lvert a_k - L \rvert < \varepsilon/2$ với $k > K$. Đặt $C = \lvert a_1 - L \rvert + \dots + \lvert a_K - L \rvert$. Với $n > K$,
$$ \lvert s_n - L \rvert \le \frac{1}{n} \sum_{k=1}^{K} \lvert a_k - L \rvert + \frac{1}{n} \sum_{k=K+1}^{n} \lvert a_k - L \rvert < \frac{C}{n} + \frac{n - K}{n} \cdot \frac{\varepsilon}{2} . $$
Số hạng thứ hai nhỏ hơn $\varepsilon/2$. Số hạng thứ nhất nhỏ hơn $\varepsilon/2$ khi $n > 2C/\varepsilon$. Vậy $N > \max(K, 2C/\varepsilon)$ dùng được.
2. Các tổng riêng của $(-1)^n$ là $-1, 0, -1, 0, \dots$, nên $s_n$ bằng $0$ hoặc $-1/n$. Do đó $s_n \to 0$, trong khi $(-1)^n$ phân kỳ.
:::

::: solution exr:seq-abs-limit
1. Cho $\varepsilon$, lấy $N$ ứng với $a_n \to L$. Khi đó $\big\lvert \lvert a_n \rvert - \lvert L \rvert \big\rvert \le \lvert a_n - L \rvert < \varepsilon$ với $n \ge N$.
2. $\lvert (-1)^n \rvert = 1 \to 1$, nhưng $(-1)^n$ phân kỳ.
3. $\lvert a_n - 0 \rvert = \big\lvert \lvert a_n \rvert - 0 \big\rvert$, nên hai mệnh đề nói cùng một điều.
:::

::: solution exr:seq-root-limit
Cho $a > 0$. Khi đó
$$ \lvert \sqrt{a_n} - \sqrt{a} \rvert = \frac{\lvert a_n - a \rvert}{\sqrt{a_n} + \sqrt{a}} \le \frac{\lvert a_n - a \rvert}{\sqrt{a}} . $$
Cho $\varepsilon$, lấy $N$ sao cho $\lvert a_n - a \rvert < \varepsilon \sqrt{a}$ với $n \ge N$. Cho $a = 0$. Cho $\varepsilon$, lấy $N$ sao cho $a_n < \varepsilon^2$ với $n \ge N$. Khi đó $0 \le \sqrt{a_n} < \varepsilon$.
:::

::: solution exr:seq-sqrt-difference
1. $\sqrt{n + 1} - \sqrt{n} = 1/(\sqrt{n + 1} + \sqrt{n}) < 1/(2\sqrt{n})$, và số này dần tới 0.
2. Với $n = 100$, số hạng là $\sqrt{10100} - 100 \approx 0.49876$. Tổng quát,
$$ \sqrt{n^2 + n} - n = \frac{n}{\sqrt{n^2 + n} + n} = \frac{1}{\sqrt{1 + 1/n} + 1} \to \frac{1}{2} , $$
theo @exr:seq-root-limit và @thm:limit-algebra.
3. Trong cả hai phần, mỗi số hạng của hiệu đều dần tới vô cùng, và hiệu có thể có giới hạn bất kỳ. Dạng $\infty - \infty$ là dạng vô định (@sec:seq-infinity).
:::

::: solution exr:seq-squeeze-roots
1. $3^n \le 2^n + 3^n \le 2 \cdot 3^n$, nên $3 \le \sqrt[n]{2^n + 3^n} \le 3 \sqrt[n]{2} \to 3$.
2. Với $n \ge 1$, $n^2 \le n^2 + 5 \le 6 n^2$. Vậy $1 \le \sqrt[n]{n^2 + 5} \le \sqrt[n]{6} \, (\sqrt[n]{n})^2 \to 1$.
3. $5$, $3.0752$ và $3.0000$.
:::

::: solution exr:seq-index-compute
1. $\lvert d_n - 1 \rvert = 10/n^2 < \varepsilon$ nghĩa là $n^2 > 10/\varepsilon$. Với $\varepsilon = 1/10$: $n^2 > 100$, nên $N = 11$. Với $1/100$: $n^2 > 1000$, và $31^2 = 961$, $32^2 = 1024$, nên $N = 32$. Với $1/1000$: $n^2 > 10000$, nên $N = 101$.
2. Phép thử `TestIndexExercise` trong `examples/N1/limits/index_test.go` định nghĩa $d_n$ là `wobble` và nhận được 11, 32 và 101.
3. Nó trả về 21, tức là `max` cộng 1, vì $d_{20} = 1.025$ nằm ngoài dải. Chương trình chỉ xét 20 số hạng. Mọi số hạng từ $n = 101$ trở đi đều nằm trong dải, nên kết quả này không nói gì chống lại sự hội tụ.
:::

::: solution exr:seq-even-odd
Cho $\varepsilon > 0$. Lấy $K_1$ sao cho $\lvert a_{2k} - L \rvert < \varepsilon$ với $k \ge K_1$, và $K_2$ sao cho $\lvert a_{2k+1} - L \rvert < \varepsilon$ với $k \ge K_2$. Đặt $N = \max(2K_1, 2K_2 + 1)$. Nếu $n \ge N$ chẵn thì $n = 2k$ với $k \ge K_1$; nếu $n \ge N$ lẻ thì $n = 2k + 1$ với $k \ge K_2$. Trong cả hai trường hợp, $\lvert a_n - L \rvert < \varepsilon$. Về ví dụ, lấy $(-1)^n$: các số hạng chẵn dần tới 1 và các số hạng lẻ dần tới $-1$.
:::

::: solution exr:seq-infinity-rules
1. Với $n \ge 6$ ta có $3n \le n^2/2$, nên $n^2 - 3n \ge n^2/2$, và $n + 1 \le 2n$. Khi đó $(n^2 - 3n)/(n + 1) \ge (n^2/2)/(2n) = n/4$. Cho $M$, lấy $N > \max(6, 4M)$.
2. $n^2/2^n \to 0$ và $n^2/2^n > 0$, nên $2^n/n^2 \to \infty$ theo phần 2 của @prop:seq-reciprocal-infinity.
3. Với $b_n = n$: $a_n = \sqrt{n}$ cho $a_n/b_n \to 0$, $a_n = 5n$ cho 5, và $a_n = n^2$ cho $\infty$.
:::

::: hint exr:seq-nth-root-amgm
Tích của $n$ số là $n$ và tổng của chúng là $2\sqrt{n} + n - 2$. Vậy $\sqrt[n]{n} \le 1 + (2\sqrt{n} - 2)/n < 1 + 2/\sqrt{n}$. Tại $n = 100$ cận này bằng $1.2$, trong khi $1 + \sqrt{2/99} \approx 1.142$: cận từ định lý nhị thức tốt hơn, vì $\sqrt{2} < 2$.
:::

::: hint exr:seq-golden-ratio
Các số hạng là $1, 2, \tfrac32, \tfrac53, \tfrac85, \tfrac{13}{8}$, là thương của các số Fibonacci. Với phần 3, tính $a_{n+1} - \varphi = 1/a_n - 1/\varphi = (\varphi - a_n)/(a_n \varphi)$ và dùng $a_n \varphi \ge \varphi$. Sau đó dùng quy nạp và $\lvert a_1 - \varphi \rvert < 1$, rồi kết thúc bằng @prop:geometric-sequence-limit.
:::

::: hint exr:seq-ratio-limit
Chọn $r$ với $q < r < 1$. Kể từ một $N$ nào đó, $a_{n+1} < r a_n$, nên $a_n \le a_N r^{n-N}$ với $n \ge N$. Các tỉ số của $n^5/2^n$ dần tới $\tfrac12$ và các tỉ số của $10^n/n!$ là $10/(n + 1) \to 0$, nên cả hai giới hạn đều bằng 0. Với $1/n$ và $n$, các tỉ số dần tới 1, còn các giới hạn là 0 và $\infty$.
:::

::: hint exr:seq-root-ratio
Với $0 < \varepsilon < q$, kể từ một $N$ nào đó, $(q - \varepsilon) a_n < a_{n+1} < (q + \varepsilon) a_n$. Vậy $C_1 (q - \varepsilon)^n \le a_n \le C_2 (q + \varepsilon)^n$ với các hằng số $C_1, C_2 > 0$. Lấy căn bậc $n$ và dùng $\sqrt[n]{C} \to 1$. Các tỉ số của $\binom{2n}{n}$ là $(2n + 2)(2n + 1)/(n + 1)^2 \to 4$, nên giới hạn bằng 4.
:::

::: hint exr:seq-sine-iteration
Từ $a_2 = \sin a_1$ trở đi, các số hạng nằm trong $(0, 1]$ và giảm. Chương 3 chứng minh rằng một dãy như vậy hội tụ, và giới hạn $a$ của nó thỏa $\sin a = a$, nên $a = 0$. Sau đó chứng minh $1/a_{n+1}^2 - 1/a_n^2 \to \tfrac13$, và áp dụng @exr:seq-cesaro cho các hiệu này: $1/(n a_n^2) \to \tfrac13$.
:::
